[readme_del_proyecto.md](https://github.com/user-attachments/files/36262607/readme_del_proyecto.md)
# Dashboard Comercial — Tienda de Accesorios Tecnológicos

Dashboard interactivo desarrollado en **Python** con **Streamlit**, **Pandas** y **Plotly Express** para analizar las operaciones de venta de una tienda de accesorios tecnológicos (mouse, teclados y monitores) entre enero y abril de 2026.

El proyecto parte de registros individuales de ventas (`data_ventas_detalle.csv`) y construye indicadores clave y visualizaciones interactivas con filtros globales.

## Funcionalidades principales

- **Filtros globales dinámicos:** Selección múltiple por vendedor, producto y rango de fechas en la barra lateral.
- **Indicadores clave (KPIs):** Ventas totales (S/), unidades vendidas, total de operaciones y ticket promedio calculados sobre los datos filtrados.
- **Evolución mensual por vendedor:** Gráfico de líneas para comparar el desempeño de cada vendedor a lo largo de los meses.
- **Ranking de vendedores:** Gráfico de barras horizontales ordenado de mayor a menor con importe y participación porcentual.
- **Composición de ventas:**
  - Gráfico de dona con la participación porcentual por producto.
  - Gráfico de barras por vendedor y producto con selector entre vista apilada (`stack`) y agrupada (`group`).
  - Mapa de calor desplegable para visualizar la concentración de ventas por vendedor y producto.
- **Tabla de detalle:** Listado de operaciones individuales filtradas.

## Estructura del proyecto

```text
├── app.py                     # Aplicación principal de Streamlit
├── data_ventas_detalle.csv    # Dataset de operaciones de venta
├── requirements.txt           # Dependencias del proyecto
└── README.md                  # Documentación del repositorio
```

## Requisitos e instalación

1. Clona este repositorio en tu equipo:
   ```bash
   git clone <URL-DE-TU-REPOSITORIO>
   cd <NOMBRE-DE-LA-CARPETA>
   ```

2. (Opcional) Crea y activa un entorno virtual:
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En macOS/Linux:
   source .venv/bin/activate
   ```

3. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

Con las dependencias instaladas y el archivo `data_ventas_detalle.csv` en la raíz del proyecto, inicia la aplicación con:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador (por defecto en `http://localhost:8501`).

## Tecnologías utilizadas

- [Python](https://www.python.org/)
- [Pandas](https://pandas.pydata.org/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Streamlit](https://streamlit.io/)
