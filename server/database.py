import sqlite3
from datetime import datetime

DB_NAME = "dlp_detections.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            hostname TEXT,
            ip TEXT,
            mac TEXT,
            user TEXT,
            os TEXT,
            risk TEXT,
            type TEXT,
            match_snippet TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_detection(endpoint_info, detection):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO detections
        (timestamp, hostname, ip, mac, user, os, risk, type, match_snippet)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().isoformat(),
        endpoint_info.get("hostname"),
        endpoint_info.get("ip"),
        endpoint_info.get("mac"),
        endpoint_info.get("user"),
        endpoint_info.get("os"),
        detection.get("risk"),
        detection.get("type"),
        str(detection.get("matches"))
    ))
    conn.commit()
    conn.close()

def get_all_detections():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM detections ORDER BY timestamp DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    init_db()
    print("Database initialized:", DB_NAME)