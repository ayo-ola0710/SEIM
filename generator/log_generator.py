import time
import random
from datetime import datetime
import os

# We tell the script where to save the text file (inside the logs folder)
# We use os.path to make sure it finds the folder no matter where you run it from
current_folder = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(current_folder, "..", "logs", "security.log")

# These are the fake options the script will randomly choose from
events = ["LOGIN_SUCCESS", "LOGIN_FAILED"]
users = ["admin", "israel", "guest", "root", "system"]
ips = ["192.168.1.5", "10.0.0.2", "192.168.1.100", "172.16.0.4"]

print("Starting Log Generator... Press Ctrl+C to stop.")

# This is a continuous loop that runs forever until you stop it
while True:
    # 1. Get the exact current time
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 2. Pick a random event, user, and IP address
    event = random.choice(events)
    user = random.choice(users)
    ip = random.choice(ips)

    # 3. Format the text exactly how the guide requires: timestamp | EVENT_TYPE | user= | ip=
    log_line = f"{now} | {event} | user={user} | ip={ip}\n"

    # 4. Open the security.log file in "append" mode ('a') and write the line
    with open(log_file_path, "a") as file:
        file.write(log_line)

    # Print it to your terminal screen so you can watch it working
    print(f"Generated: {log_line.strip()}")

    # 5. Tell the script to pause for 2 to 5 seconds before making the next log
    time.sleep(random.randint(2, 5))