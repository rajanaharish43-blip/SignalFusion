<div align="center">
  <h1>🛡️ SignalFusion</h1>
  <p><strong>Intelligent Alert Fusion for Modern Security Operations Centers (SOCs)</strong></p>
  <p><i>Built for the Smart India Hackathon (SIH)</i></p>
</div>

---

## 🛑 The Problem
Security Operations Centers (SOCs) are drowning in alerts. A single attacker attempting to compromise a server can generate hundreds of separate, noisy alerts across firewalls, endpoint agents, and cloud authenticators. Security analysts waste valuable time manually piecing together these disjointed alerts to understand the attack.

## 💡 The Solution
**SignalFusion** automatically correlates and fuses related security alerts into meaningful, high-fidelity security incidents. By reducing alert overload, SignalFusion helps analysts investigate faster and focus on the actual attack story, rather than individual events.

### 🌟 Key Features
- **Explainable Fusion Engine:** Automatically groups alerts based on shared entities (IP, User, Target, Time Proximity) and provides clear reasoning for *why* they were fused.
- **Real-Time Wazuh Integration:** Natively ingests live telemetry from Wazuh via Webhooks.
- **MITRE ATT&CK Mapping:** Automatically maps raw alert events to actionable MITRE tactics and techniques.
- **Live SOC Dashboard:** A React-powered dashboard utilizing WebSockets for zero-refresh, real-time incident tracking.
- **Incident Prioritization:** Evaluates attack progression to automatically escalate incidents to `CRITICAL` or `HIGH` severity.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[Wazuh SIEM / Synthetic Alerts] -->|Webhook| B(SignalFusion Collector)
    B --> C{Alert Normalizer}
    C --> D[Fusion Engine]
    D -->|Correlates IP, Time, User, Stage| E[Incident Engine]
    E --> F[(Database: SQLite / PostgreSQL)]
    F --> G[WebSocket API]
    G --> H[React SOC Dashboard]
```

---

## 🚀 Quick Start (Zero Docker Needed — Runs Anywhere!)

SignalFusion is built to run on any computer with standard **Python (3.10+)** and **Node.js (18+)**. It uses an embedded **SQLite database by default**, so you don't need to configure PostgreSQL or install Docker Desktop.

### Option 1: One-Click Launch (Easiest)

- **On Windows:** Double-click or run:
  ```cmd
  run.bat
  ```
- **On Linux / macOS / GitHub Codespaces:**
  ```bash
  chmod +x run.sh && ./run.sh
  ```
*This automatically sets up your virtual environment, installs packages, launches both servers, and opens the dashboard!*

---

### Option 2: Standard Manual Run

#### 1. Start Backend (Terminal 1)
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```
*API will run on `http://localhost:8000` (Docs at `http://localhost:8000/docs`)*

#### 2. Start Frontend (Terminal 2)
```bash
cd frontend
npm install
npm run dev
```
*Dashboard will open on `http://localhost:5173`*

---

### Option 3: Run with Docker (Optional)

If you prefer containers with PostgreSQL:
```bash
docker-compose up --build
```

---

## 🎮 How to Test & Demo

1. Open your browser to **`http://localhost:5173`**.
2. Click **"Simulate APT Attack"** to inject a rapid series of synthetic security alerts.
3. Watch the Fusion Engine correlate those raw alerts into a single, high-severity Incident in real-time via WebSockets.
4. Click on the generated incident to inspect:
   - **Attack Timeline** (Step-by-step kill-chain)
   - **MITRE ATT&CK Mapping**
   - **Explainable Correlation Reasoning** (why the alerts were fused)

### Testing Real Wazuh Integration
- **Live Wazuh SIEM:** Follow the setup guide in [`docs/wazuh-setup.md`](./docs/wazuh-setup.md) to point your Wazuh Manager to `http://<YOUR_IP>:8000/alerts/wazuh`.
- **Wazuh Simulator:** Simulate real Wazuh webhooks without needing a full Wazuh cluster:
  ```bash
  python backend/wazuh_simulator.py
  ```

---

## 🛠️ Technology Stack
- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** SQLite (Zero-config default) / PostgreSQL (Optional via Docker)
- **Frontend:** React, Vite, TailwindCSS, WebSockets
- **Deployment:** 1-Click Scripts (`run.bat`, `run.sh`), GitHub Codespaces, or Docker Compose
- **Security:** Native Wazuh Webhook Collector & MITRE ATT&CK Mapping


