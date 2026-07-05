@echo off
setlocal
cd /d "%~dp0"
set "PYTHON_EXE=%~dp0.venv\Scripts\python.exe"

if not exist "%PYTHON_EXE%" (
    echo No se encontro el entorno virtual .venv.
    echo Crea uno con: py -3 -m venv .venv
    pause
    exit /b 1
)

if not exist requirements.txt (
    echo No se encontro requirements.txt. Instala las dependencias manualmente.
    echo pip install streamlit pytest
    pause
    exit /b 1
)

"%PYTHON_EXE%" -m pip install -r requirements.txt
start "ReqFlow" cmd /k ""%PYTHON_EXE%" -m streamlit run main.py"
