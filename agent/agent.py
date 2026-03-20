import time
import os
import requests
from dotenv import load_dotenv

# Load variables from .env if it exists
load_dotenv()

current_folder = os.path.dirname(os.path.abspath(__file__))
# 🛠️ Point to the generator's log file
log_file_path = os.path.join(current_folder, "..", "generator", "security.log")

# 🔐 SECURITY: Load Server URL from environment variable
# If not set, it will fallback to your current IP for now
SERVER_URL = os.getenv("SERVER_URL", "http://10.190.181.179:5000/logs") 

print(f"Starting Agent... Pointing to HQ at {SERVER_URL}")

# Create the file if it doesn't exist yet so the agent doesn't crash
if not os.path.exists(log_file_path):
    open(log_file_path, 'w').close()

with open(log_file_path, "r") as file:
    file.seek(0, 2)

    while True:
        line = file.readline()
        if not line:
            time.sleep(1)
            continue

        parts = [part.strip() for part in line.split("|")]

        if len(parts) == 4:
            log_data = {
                "timestamp": parts[0],
                "event_type": parts[1],
                "user": parts[2].replace("user=", ""),
                "ip": parts[3].replace("ip=", "")
            }

            print(f"Agent grabbed log: {log_data['event_type']}")

            try:
                response = requests.post(SERVER_URL, json=log_data)
                print(f"Sent to HQ! Status: {response.status_code}")
            except requests.exceptions.ConnectionError:
                print("⚠️ HQ Server is offline or unreachable.")