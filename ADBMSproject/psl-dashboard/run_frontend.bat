@echo off
echo ========================================
echo PSL Analytics Dashboard - React Frontend
echo ========================================
echo.

cd /d "%~dp0"

REM Check if node_modules exists
if not exist "node_modules" (
    echo node_modules not found, running npm install...
    npm install
    
    if errorlevel 1 (
        echo.
        echo ERROR: npm install failed
        echo Make sure Node.js is installed from https://nodejs.org
        pause
        exit /b 1
    )
)

echo.
echo Starting React development server...
echo Frontend will run on http://localhost:5173
echo Press Ctrl+C to stop the server
echo.

npm run dev

if errorlevel 1 (
    echo.
    echo ERROR: React frontend failed to start
    pause
    exit /b 1
)

pause
