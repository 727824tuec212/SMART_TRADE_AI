@echo off
echo ========================================
echo SmartTrade AI - Starting Application
echo ========================================
echo.
echo Installing dependencies...
python -m pip install -q fastapi uvicorn requests 2>nul

echo.
echo Starting backend server...
start /B python -m uvicorn api:app --reload

echo Waiting for server to start...
timeout /t 3 /nobreak >nul

echo.
echo Opening web interface...
start index.html

echo.
echo ========================================
echo SmartTrade AI is now running!
echo ========================================
echo.
echo Backend: http://localhost:8000
echo Frontend: Opened in your browser
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

pause
