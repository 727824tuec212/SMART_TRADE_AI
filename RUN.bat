@echo off
cls
echo ========================================
echo SmartTrade AI - Starting Backend
echo ========================================
echo.

echo Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    pause
    exit
)

echo.
echo Installing dependencies...
python -m pip install -q fastapi uvicorn requests

echo.
echo Starting backend server...
echo Backend will run on: http://127.0.0.1:8000
echo.
echo After server starts, open index.html in your browser
echo Press Ctrl+C to stop the server
echo.
echo ========================================
echo.

python app.py

pause
