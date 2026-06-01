@echo off
echo ========================================
echo PSL Analytics Dashboard - React Setup
echo ========================================
echo.

cd /d "%~dp0"

echo Installing base dependencies...
npm install

if errorlevel 1 (
    echo.
    echo ERROR: npm install failed
    echo Make sure Node.js is installed from https://nodejs.org
    pause
    exit /b 1
)

echo.
echo Installing Recharts for charts...
npm install recharts

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install recharts
    pause
    exit /b 1
)

echo.
echo Installing Tailwind CSS and dependencies...
npm install -D tailwindcss postcss autoprefixer

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install Tailwind CSS
    pause
    exit /b 1
)

echo.
echo Initializing Tailwind CSS...
npx tailwindcss init -p

if errorlevel 1 (
    echo.
    echo ERROR: Failed to initialize Tailwind CSS
    pause
    exit /b 1
)

echo.
echo Configuring tailwind.config.js...
(
echo /** @type {import('tailwindcss').Config} */
echo export default {
echo   content: [
echo     "./index.html",
echo     "./src/**/*.{js,jsx}",
echo   ],
echo   theme: {
echo     extend: {},
echo   },
echo   plugins: [],
echo }
) > tailwind.config.js

echo.
echo Creating src/index.css with Tailwind directives...
if not exist "src" mkdir src
(
echo @tailwind base;
echo @tailwind components;
echo @tailwind utilities;
) > src/index.css

echo.
echo Creating src/main.jsx...
(
echo import React from 'react'
echo import ReactDOM from 'react-dom/client'
echo import './index.css'
echo import App from './App.jsx'
echo.
echo ReactDOM.createRoot(document.getElementById('root')).render(
echo   ^<React.StrictMode^>
echo     ^<App /^>
echo   ^</React.StrictMode^>,
echo )
) > src/main.jsx

echo.
echo Creating .env file with API URL...
(
echo VITE_API_URL=http://localhost:5000
) > .env

echo.
echo ========================================
echo ✅ React setup complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run 'run_frontend.bat' to start the React development server
echo 2. Open http://localhost:5173 in your browser
echo.
pause
