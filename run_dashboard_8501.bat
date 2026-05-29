@echo off
set PYTHON_EXE=C:\Users\sandh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe

echo.
echo Product Management System - Dashboard
echo Opening at: http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.

if not exist "%PYTHON_EXE%" (
    echo Python was not found at %PYTHON_EXE%
    pause
    exit /b 1
)

cd /d "%~dp0"
"%PYTHON_EXE%" -m streamlit run app.py --server.port 8501
