#!/usr/bin/env bash

set -e

echo "========================================================"
echo "       Starting SignalFusion (Zero-Docker Mode)        "
echo "========================================================"
echo ""

# 1. Check Python
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "[ERROR] Python 3 is not installed!"
    exit 1
fi
PYTHON_CMD=$(command -v python3 || command -v python)

# 2. Check Node
if ! command -v npm &> /dev/null; then
    echo "[ERROR] Node.js / npm is not installed!"
    exit 1
fi

# 3. Setup Virtualenv
echo "[*] Checking Backend virtual environment..."
if [ ! -d "backend/venv" ]; then
    echo "[*] Creating virtualenv..."
    $PYTHON_CMD -m venv backend/venv
    source backend/venv/bin/activate
    echo "[*] Installing backend requirements..."
    pip install -r backend/requirements.txt
else
    source backend/venv/bin/activate
fi

# 4. Setup Frontend
echo "[*] Checking Frontend dependencies..."
if [ ! -d "frontend/node_modules" ]; then
    echo "[*] Installing frontend dependencies..."
    (cd frontend && npm install)
fi

export SIGNALFUSION_API_TOKEN="${SIGNALFUSION_API_TOKEN:-$($PYTHON_CMD -c 'import secrets; print(secrets.token_urlsafe(32))')}"
export WAZUH_WEBHOOK_TOKEN="${WAZUH_WEBHOOK_TOKEN:-$($PYTHON_CMD -c 'import secrets; print(secrets.token_urlsafe(32))')}"

cleanup() {
    echo ""
    echo "[*] Stopping SignalFusion services..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null || true
    exit 0
}
trap cleanup SIGINT SIGTERM

echo ""
echo "[*] Starting Backend (http://localhost:8000)..."
(cd backend && python main.py) &
BACKEND_PID=$!

echo "[*] Starting Frontend (http://localhost:5173)..."
(cd frontend && npm run dev) &
FRONTEND_PID=$!

echo ""
echo "========================================================"
echo "  SignalFusion is running!"
echo "  Dashboard: http://localhost:5173"
echo "  API Docs:  http://localhost:8000/docs"
echo "  API token: $SIGNALFUSION_API_TOKEN"
echo "  Wazuh webhook token: $WAZUH_WEBHOOK_TOKEN"
echo "========================================================"
echo "Press Ctrl+C to stop all servers."
echo ""

wait
