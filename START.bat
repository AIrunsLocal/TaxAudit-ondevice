@echo off
title On-Device AI Demo - Surface Copilot+ PC
color 0A

echo.
echo ============================================
echo   DEMO - On-Device AI
echo   Surface Copilot+ PC with NPU
echo ============================================
echo.

:: Change to script directory
cd /d "%~dp0"

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.10+
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Check if first run
if not exist ".setup_done" (
    echo First time setup - Installing dependencies...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo. > .setup_done
    echo Setup complete!
    echo.
)

echo Starting On-Device AI Demo...
echo.
echo Opening browser to http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

:: Start browser after delay
start "" cmd /c "timeout /t 2 >nul && start http://localhost:5000"

:: Run Flask app
python app.py

pause
