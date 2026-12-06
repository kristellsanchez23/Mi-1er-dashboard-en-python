import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Dashboard Comercial — Tienda Tecnológica",
    layout="wide",
)

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = ["#159A9C", "#EF795F", "#E7B65C"]

# 1. Cargar datos desde la raíz y preparar fechas
data = pd.read_csv("data_ventas_detalle.csv")
data["fecha"] = pd.to_datetime(data["fecha"])
if "mes" not in data.columns:
    data["mes"] = data["fecha"].dt.strftime("%Y-%m")

st.title("Dashboard Comercial — Tienda de Accesorios Tecnológicos")
st.caption("Seguimiento de ventas por vendedor, periodo y producto (enero a abril de 2026)")

# 2. Controles en la barra lateral
st.sidebar.header("Filtros globales")

vendedores_disponibles = sorted(data["vendedor"].unique().tolist())
vendedores_sel = st.sidebar.multiselect(
    "Vendedores",
    options=vendedores_disponibles,
    default=vendedores_disponibles,
)

productos_disponibles = sorted(data["producto"].unique().tolist())
productos_sel = st.sidebar.multiselect(
    "Productos",
    options=productos_disponibles,
    default=productos_disponibles,
)

fecha_min = data["fecha"].min().date()
fecha_max = data["fecha"].max().date()
rango_fechas = st.sidebar.date_input(
    "Periodo",
    value=(fecha_min, fecha_max),
    min_value=fecha_min,
    max_value=fecha_max,
)

if isinstance(rango_fechas, tuple) and len(rango_fechas) == 2:
    fecha_inicio, fecha_fin = rango_fechas
else:
    fecha_inicio, fecha_fin = fecha_min, fecha_max

# Aplicar filtros sobre toda la base
seleccion = data[
    data["vendedor"].isin(vendedores_sel)
    & data["producto"].isin(productos_sel)
    & data["fecha"].dt.date.between(fecha_inicio, fecha_fin)
].copy()

if seleccion.empty:
    st.warning("No hay operaciones para los filtros seleccionados. Ajusta los vendedores, productos o fechas.")
    st.stop()

# 3. Indicadores generales (calculados desde 'seleccion')
ventas_filtradas = seleccion["ventas"].sum()
unidades_filtradas = seleccion["unidades"].sum()
operaciones_filtradas = len(seleccion)
ticket_filtrado = seleccion["ventas"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Ventas totales", f"S/ {ventas_filtradas:,.0f}")
col2.metric("Unidades vendidas", f"{unidades_filtradas:,}")
col3.metric("Operaciones", f"{operaciones_filtradas:,}")
col4.metric("Ticket promedio", f"S/ {ticket_filtrado:,.2f}")

st.divider()

# 4. Zona central: Evolución mensual y ranking de vendedores
col_izq, col_der = st.columns(2)

with col_izq:
    por_mes = (
        seleccion.groupby(["mes", "vendedor"], as_index=False)["ventas"]
        .sum()
        .sort_values(["mes", "vendedor"])
    )
    fig_lineas = px.line(
        por_mes,
        x="mes",
        y="ventas",
        color="vendedor",
        markers=True,
        title="Evolución mensual por vendedor",
        labels={"mes": "Mes", "ventas": "Ventas (S/)", "vendedor": "Vendedor"},
    )
    st.plotly_chart(fig_lineas, use_container_width=True)

with col_der:
    por_vendedor = (
        seleccion.groupby("vendedor", as_index=False)["ventas"]
        .sum()
        .sort_values("ventas", ascending=False)
    )
    por_vendedor["porcentaje"] = (por_vendedor["ventas"] / ventas_filtradas * 100).round(1)
    por_vendedor["etiqueta"] = por_vendedor.apply(
        lambda fila: f"S/ {fila['ventas']:,.0f} ({fila['porcentaje']}%)", axis=1
    )

    fig_ranking = px.bar(
        por_vendedor,
        x="ventas",
        y="vendedor",
        orientation="h",
        text="etiqueta",
        title="Ranking de ventas por vendedor",
        labels={"ventas": "Ventas (S/)", "vendedor": "Vendedor"},
    )
    fig_ranking.update_traces(textposition="outside", cliponaxis=False)
    fig_ranking.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_ranking, use_container_width=True)

# 5. Composición: Dona por producto y mezcla vendedor-producto
col_comp1, col_comp2 = st.columns(2)

with col_comp1:
    por_producto = (
        seleccion.groupby("producto", as_index=False)["ventas"]
        .sum()
        .sort_values("ventas", ascending=False)
    )
    por_producto["participacion_%"] = (por_producto["ventas"] / ventas_filtradas * 100).round(1)

    fig_dona = px.pie(
        por_producto,
        names="producto",
        values="ventas",
        hole=0.5,
        title="Participación en las ventas por producto (S/)",
        labels={"producto": "Producto", "ventas": "Ventas (S/)"},
    )
    st.plotly_chart(fig_dona, use_container_width=True)

with col_comp2:
    modo_barras = st.radio(
        "Modo de barras por vendedor y producto",
        options=["stack", "group"],
        format_func=lambda x: "Apiladas (stack)" if x == "stack" else "Agrupadas (group)",
        horizontal=True,
    )
    mezcla = seleccion.groupby(["vendedor", "producto"], as_index=False)["ventas"].sum()
    fig_mezcla = px.bar(
        mezcla,
        x="vendedor",
        y="ventas",
        color="producto",
        barmode=modo_barras,
        title="Composición de ventas por vendedor y producto",
        labels={"vendedor": "Vendedor", "ventas": "Ventas (S/)", "producto": "Producto"},
    )
    st.plotly_chart(fig_mezcla, use_container_width=True)

# 6. Ampliación opcional: Mapa de calor
with st.expander("Ver mapa de calor (vendedor vs. producto)"):
    mezcla_calor = seleccion.groupby(["vendedor", "producto"], as_index=False)["ventas"].sum()
    matriz = mezcla_calor.pivot(index="vendedor", columns="producto", values="ventas").fillna(0)
    fig_calor = px.imshow(
        matriz,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Teal",
        title="Ventas por vendedor y producto (S/)",
        labels={"x": "Producto", "y": "Vendedor", "color": "Ventas (S/)"},
    )
    st.plotly_chart(fig_calor, use_container_width=True)

# 7. Detalle de operaciones filtradas
st.subheader("Detalle de operaciones")
detalle_mostrar = seleccion.sort_values("fecha").assign(
    fecha=lambda df_sub: df_sub["fecha"].dt.strftime("%Y-%m-%d")
)
st.dataframe(detalle_mostrar, use_container_width=True, hide_index=True)