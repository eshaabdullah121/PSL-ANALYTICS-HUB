@echo off
echo ========================================
echo PSL Analytics Dashboard - Flask Backend
echo ========================================
echo.

cd /d "%~dp0"

REM Check if venv exists
if exist "venv\Scripts\activate.bat" (
    echo Activating Python virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found, using global Python...
)

echo.
echo Installing Python dependencies...
pip install -r requirements.txt -q

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Starting Flask backend...
echo Backend will run on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

if errorlevel 1 (
    echo.
    echo ERROR: Flask backend failed to start
    pause
    exit /b 1
)

pause
