import time
import subprocess
import platform
import requests
from endpoint_info import get_endpoint_info

SERVER_URL = "http://127.0.0.1:5000/report"  # change to server's IP if on another machine

def get_clipboard():
    system = platform.system()

    try:
        if system == "Linux":
            session_type = subprocess.getenv("XDG_SESSION_TYPE", "") if hasattr(subprocess, "getenv") else ""
            import os
            session_type = os.environ.get("XDG_SESSION_TYPE", "")

            if session_type == "wayland":
                result = subprocess.run(["wl-paste"], capture_output=True, text=True, timeout=2)
                return result.stdout
            else:
                result = subprocess.run(["xclip", "-selection", "clipboard", "-o"], capture_output=True, text=True, timeout=2)
                return result.stdout

        elif system == "Windows":
            import pyperclip
            return pyperclip.paste()

        elif system == "Darwin":  # macOS
            result = subprocess.run(["pbpaste"], capture_output=True, text=True, timeout=2)
            return result.stdout

    except Exception as e:
        print(f"Clipboard read error: {e}")
        return ""

    return ""

def watch_clipboard():
    print(f"DLP agent started on {platform.system()}. Watching clipboard...")
    last_text = ""

    while True:
        try:
            current_text = get_clipboard()
            if current_text != last_text and current_text.strip():
                last_text = current_text
                send_to_server(current_text)
        except Exception as e:
            print(f"Error reading clipboard: {e}")

        time.sleep(2)

def send_to_server(text):
    payload = {
        "endpoint_info": get_endpoint_info(),
        "text": text
    }
    try:
        response = requests.post(SERVER_URL, json=payload, timeout=5)
        result = response.json()
        if result.get("detections_found", 0) > 0:
            print(f"[ALERT] {result['detections_found']} sensitive item(s) detected!")
    except Exception as e:
        print(f"Error sending to server: {e}")

if __name__ == "__main__":
    watch_clipboard()