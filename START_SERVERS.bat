@echo off
echo ========================================
echo Starting ApexPriceAI Application
echo ========================================
echo.

echo [1/2] Starting Backend Server (Port 8000)...
start "Backend Server" cmd /k "cd /d %~dp0backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Server (Port 5500)...
start "Frontend Server" cmd /k "cd /d %~dp0frontend && python -m http.server 5500"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo Both servers are starting!
echo ========================================
echo.
echo Backend API: http://127.0.0.1:8000
echo Frontend UI: http://127.0.0.1:5500
echo.
echo Open your browser and navigate to:
echo http://127.0.0.1:5500
echo.
echo Press any key to exit this window...
pause >nul
