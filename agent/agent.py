import time
import os
import requests

# 1. Find the log file, just like we did in the generator
current_folder = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(current_folder, "..", "logs", "security.log")

# The URL of our future server (which we will build in the next phase)
SERVER_URL = "http://127.0.0.1:5000/logs"

print("Starting Agent... Waiting for new logs...")

# 2. Open the file to read it
with open(log_file_path, "r") as file:
    # 3. Move the pointer to the very end of the file [cite: 242]
    # This ensures we only read NEW logs generated from now on, not old ones.
    file.seek(0, 2)

    # 4. Continuously check for new lines [cite: 243]
    while True:
        line = file.readline()

        if not line:
            # If there's no new line, pause for 1 second and check again
            time.sleep(1)
            continue

        # 5. We found a new line! Let's clean it up and parse it.
        # Example line: 2026-03-19 13:15:14 | LOGIN_FAILED | user=root | ip=10.0.0.2
        parts = [part.strip() for part in line.split("|")]

        if len(parts) == 4:
            timestamp = parts[0]
            event_type = parts[1]
            
            # Extract the actual user and ip values (remove "user=" and "ip=")
            user = parts[2].replace("user=", "")
            ip = parts[3].replace("ip=", "")

            # 6. Format it into structured JSON [cite: 244]
            log_data = {
                "timestamp": timestamp,
                "event_type": event_type,
                "user": user,
                "ip": ip
            }

            print(f"Agent grabbed log: {log_data}")

            # 7. Send the data to the server [cite: 244]
            try:
                response = requests.post(SERVER_URL, json=log_data)
                print(f"Sent to server! Server responded with status: {response.status_code}")
            except requests.exceptions.ConnectionError:
                # We expect this error right now because we haven't built the server yet!
                print("⚠️ Server is offline. Could not send data (This is normal right now!).")