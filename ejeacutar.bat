@echo off
cd /d "%~dp0"
"C:\venvs\dash\Scripts\python.exe" -m streamlit run app.py
pause