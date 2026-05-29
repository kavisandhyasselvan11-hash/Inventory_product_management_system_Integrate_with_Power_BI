# Launch the Product Management System Streamlit dashboard on localhost:8501.

$PYTHON_EXE = "C:\Users\sandh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

Write-Host ""
Write-Host "Product Management System - Dashboard" -ForegroundColor Cyan
Write-Host "Opening at: http://localhost:8501" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Yellow
Write-Host ""

if (-not (Test-Path $PYTHON_EXE)) {
    Write-Host "Python was not found at $PYTHON_EXE" -ForegroundColor Red
    exit 1
}

Set-Location $PSScriptRoot
& $PYTHON_EXE -m streamlit run app.py --server.port 8501
