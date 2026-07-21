# DLP Monitor

A lightweight, cross-platform Data Loss Prevention (DLP) proof-of-concept that monitors clipboard activity on an endpoint, detects sensitive data in real time, and reports risk-ranked findings to a centralized server — along with endpoint metadata for traceability.

Built to demonstrate core concepts behind real-world DLP/EDR (Endpoint Detection & Response) tools: lightweight agents, centralized processing, pattern-based detection, and severity classification.

---

## How It Works

1. **Agent** runs on the monitored machine, watching clipboard activity every 2 seconds.
2. When new clipboard content is detected, it's sent to the **central server** along with endpoint metadata (hostname, IP, MAC address, OS, username).
3. The server runs the content through a **regex-based detection engine** that flags sensitive data patterns.
4. Each detection is tagged with a **risk level** (critical / high / medium / low) and the **type of data** found (e.g. credit card, API key, email).
5. Results are stored in a **SQLite database** and viewable on a **live web dashboard**.

**Flow:**
Agent (monitored machine) → Flask API → Detection Engine → SQLite DB → Dashboard

---

## Features

- **Cross-platform clipboard monitoring** — works on Linux (X11 & Wayland), Windows, and macOS
- **Risk-ranked detection engine** covering:
  - **Critical** — private keys, AWS secrets, API tokens, JWTs, GitHub/Slack tokens
  - **High** — credit card numbers, SSNs, passport numbers, bank accounts
  - **Medium** — emails, phone numbers, IP addresses
  - **Low** — file paths
- **Endpoint identification** — every detection is tied to hostname, IP, MAC address, OS, and user
- **Centralized Flask server** for processing and logging
- **Live web dashboard** with auto-refresh and color-coded risk badges

---

## Tech Stack

- **Language:** Python
- **Backend:** Flask
- **Database:** SQLite
- **Detection:** Regex pattern matching
- **Frontend:** HTML/CSS (Jinja2 templates)

---

## Project Structure

    dlp-monitor/
    ├── agent/
    │   ├── agent.py           # Clipboard watcher, cross-platform
    │   ├── endpoint_info.py   # Collects hostname/IP/MAC/user
    │   └── requirements.txt
    ├── server/
    │   ├── server.py          # Flask app + dashboard route
    │   ├── detectors.py       # Regex patterns + risk ranking
    │   ├── database.py        # SQLite storage layer
    │   ├── templates/
    │   │   └── index.html     # Dashboard UI
    │   └── requirements.txt
    ├── .gitignore
    └── README.md

---

## Setup & Usage

### 1. Install dependencies

**Server:**

    cd server
    pip install -r requirements.txt

**Agent:**

    cd agent
    pip install -r requirements.txt

### 2. Start the server

    cd server
    python3 server.py

Server runs on `http://0.0.0.0:5000`

### 3. Start the agent

    cd agent
    python3 agent.py

### 4. View the dashboard

Open `http://127.0.0.1:5000/dashboard` in your browser.

> To monitor a different machine, update `SERVER_URL` in `agent.py` to point to the server's IP address instead of `127.0.0.1`.

---

## Disclaimer

This project was built for educational purposes to demonstrate security engineering and monitoring concepts. **Only run this on machines you own or have explicit permission to monitor.** Unauthorized monitoring of systems you don't own may violate privacy laws and organizational policies.

---

## Future Improvements

- File system monitoring (not just clipboard)
- Email/Slack alerting for critical detections
- Authentication on the dashboard
- Docker containerization for easier deployment