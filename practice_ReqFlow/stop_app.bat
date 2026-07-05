@echo off
for /f "tokens=2" %%a in ('tasklist /fi "imagename eq python.exe" /fo csv ^| findstr /i "streamlit"') do (
    taskkill /f /pid %%a >nul 2>&1
)
for /f "tokens=2" %%a in ('tasklist /fi "imagename eq cmd.exe" /fo csv ^| findstr /i "ReqFlow"') do (
    taskkill /f /pid %%a >nul 2>&1
)
echo Aplicacion detenida.
pause
