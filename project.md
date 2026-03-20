# 🛡️ Lightweight SIEM System

**Security Information and Event Management**

## 📌 Project Overview

This project is a lightweight, distributed **Security Information and Event Management (SIEM)** system designed to monitor, detect, and alert administrators of potential security threats in real-time. It uses a **Client-Server architecture** to collect logs from target machines and process them through a centralized rule-based threat detection engine.

This system was built as a demonstration of automated threat detection and network log monitoring.

---

## 🏗️ System Architecture

The architecture is divided into two primary components:

1.  **The Central Server (HQ):** Built with Python, Flask, and SQLite. It receives incoming logs via HTTP POST requests, stores them permanently, runs continuous threat analysis, and serves a real-time web dashboard.
2.  **The Target Agent (Client):** Standalone executable (`.exe`) scripts running on monitored computers. The generator simulates system logs (or reads real ones), while the agent parses and transmits them over the network to the central server.

---

## 🚀 Key Features

- **Real-Time Log Ingestion:** Agents forward system events instantly to the central server.
- **Rule-Based Threat Detection:** The Alert Engine scans the database continuously for:
  - **High Severity:** Brute Force Attacks (5+ failed logins within 60 seconds).
  - **Critical Severity:** SQL Injection Attempts.
  - **Medium Severity:** Account Lockouts (Password reset locked).
  - **System Health:** Critical System Warnings (e.g., Disk Space Full).
- **Web Dashboard:** A clean, responsive UI built with Bootstrap to visualize system health, recent logs, and active security alerts.

---

## 💻 How to Run the Project (Demo Guide)

To properly demonstrate this system, you will need the **Central Server** running on one machine (the administrator), and the **Client Agents** running on another (the target).

### Part 1: Starting the Central Server (HQ)

> **Note:** Python 3 must be installed on this computer.

1.  **Clone the repository and navigate to the project folder:**

    ```bash
    git clone <your-repository-url>
    cd mini_siem_project
    ```

2.  **Set up a virtual environment and install dependencies:**

    ```bash
    python -m venv venv

    # Activate on Windows:
    .\venv\Scripts\activate

    # Activate on Mac/Linux:
    source venv/bin/activate

    pip install flask
    ```

3.  **Start the API & Web Server:**

    ```bash
    cd server
    python server.py
    ```

    _The server is now listening for incoming logs and hosting the dashboard._

4.  **Start the Alert Engine (The Detective):**
    Open a second terminal window, activate the virtual environment, and run:

    ```bash
    cd server
    python alert_engine.py
    ```

5.  **View the Dashboard:**
    Open your web browser and go to `http://127.0.0.1:5000` (or your machine's local IP address).

### Part 2: Running the Target Agent (Victim PC)

> **Note:** The target PC does NOT need Python installed if using pre-compiled executables.

1.  On the target computer, locate the two executable files:
    - `log_generator.exe`
    - `agent.exe`
2.  Place both files in the same folder.
3.  Double-click `log_generator.exe` to begin simulating system events locally.
4.  Double-click `agent.exe` to begin reading the logs and transmitting them to the Central Server.

> **Pro Tip:** Ensure the `SERVER_URL` in the `agent.py` code is updated to the Central Server's exact IPv4 address before compiling the `.exe` files. Get your IP: Open your terminal, type ipconfig (Windows) or ifconfig (Mac/Linux),

---

## 📁 Repository Structure

```text
/
├── agent/            # Source code for the client-side agent
│   └── agent.py      # Reads logs and sends to server
├── dashboard/        # Frontend web interface
│   └── templates/
│       └── dashboard.html # UI for monitoring logs and alerts
├── generator/        # Source code for the log simulator
│   └── log_generator.py   # Generates fake security events
├── server/           # Backend server and database logic
│   ├── server.py     # Flask API to catch logs and serve the UI
│   └── alert_engine.py    # Background job that detects threats
├── .gitignore        # Ignores local databases and caches
└── project.md        # Project documentation
```

---

## 🛠️ Technologies Used

- **Backend:** Python 3, Flask
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Bootstrap 5, Jinja2 Templating
- **Deployment:** PyInstaller (for agent distribution)
