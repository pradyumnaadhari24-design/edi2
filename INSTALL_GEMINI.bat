@echo off
echo ============================================================
echo  GEMINI API SETUP - DEPENDENCY INSTALLER
echo ============================================================
echo.

echo Checking if in correct directory...
if not exist "backend\requirements.txt" (
    echo ERROR: backend\requirements.txt not found!
    echo Please run this script from the GRANDFINAL directory.
    echo.
    pause
    exit /b 1
)

echo Found backend directory. Installing dependencies...
echo.

cd backend

echo Installing Python packages...
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to install dependencies!
    echo Please make sure Python and pip are installed correctly.
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  INSTALLATION COMPLETE!
echo ============================================================
echo.
echo Next steps:
echo 1. Get your Gemini API key from: https://makersuite.google.com/app/apikey
echo 2. Open backend\.env and add your API key
echo 3. Run: uvicorn main:app --reload
echo.
echo To test the integration, run: python test_gemini_integration.py
echo.
pause
