@echo off
setlocal enabledelayedexpansion

echo ========================================================
echo        Starting SignalFusion (Zero-Docker Mode)        
echo ========================================================
echo.

:: 1. Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org.
    pause
    exit /b 1
)

:: 2. Check Node
npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js / npm is not installed or not in PATH!
    echo Please install Node.js 18+ from nodejs.org.
    pause
    exit /b 1
)

:: 3. Setup Backend Virtualenv
echo [*] Checking Backend virtual environment...
if not exist "backend\venv" (
    echo [*] Creating virtualenv in backend\venv...
    python -m venv backend\venv
    call backend\venv\Scripts\activate.bat
    echo [*] Installing backend dependencies...
    pip install -r backend\requirements.txt
) else (
    call backend\venv\Scripts\activate.bat
)

:: 4. Setup Frontend Dependencies
echo [*] Checking Frontend dependencies...
if not exist "frontend\node_modules" (
    echo [*] Installing frontend npm packages...
    cd frontend && npm install && cd ..
)

if not defined SIGNALFUSION_API_TOKEN (
    for /f %%T in ('python -c "import secrets; print(secrets.token_urlsafe(32))"') do set "SIGNALFUSION_API_TOKEN=%%T"
)
if not defined WAZUH_WEBHOOK_TOKEN (
    for /f %%T in ('python -c "import secrets; print(secrets.token_urlsafe(32))"') do set "WAZUH_WEBHOOK_TOKEN=%%T"
)

echo.
echo [*] Starting Backend Server (FastAPI on http://localhost:8000)...
start "SignalFusion - Backend" cmd /k "cd backend && call venv\Scripts\activate.bat && python main.py"

echo [*] Starting Frontend Server (Vite on http://localhost:5173)...
start "SignalFusion - Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================================
echo   SignalFusion is now running!
echo   Frontend: http://localhost:5173
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo   API token: !SIGNALFUSION_API_TOKEN!
echo   Wazuh webhook token: !WAZUH_WEBHOOK_TOKEN!
echo ========================================================
echo.
echo Opening dashboard in your browser in 3 seconds...
timeout /t 3 >nul
start http://localhost:5173

echo Press any key to stop all SignalFusion windows...
pause >nul
taskkill /fi "WINDOWTITLE eq SignalFusion - Backend*" /f /t >nul 2>&1
taskkill /fi "WINDOWTITLE eq SignalFusion - Frontend*" /f /t >nul 2>&1
echo Done.
