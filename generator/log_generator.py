import time
import random
from datetime import datetime
import os

current_folder = os.path.dirname(os.path.abspath(__file__))
# We will save the log file in the same folder as the script for the .exe version
log_file_path = os.path.join(current_folder, "security.log")

# NEW: We added Medium and High severity events
events = [
    "LOGIN_SUCCESS", 
    "LOGIN_FAILED", "LOGIN_FAILED", "LOGIN_FAILED", # Increased probability
    "PASSWORD_RESET_LOCKED",  
    "SQL_INJECTION_ATTEMPT",           
    "XSS_ATTEMPT_DETECTED",     
    "DISK_SPACE_CRITICAL"       
]
users = ["admin", "user", "guest", "root", "system"]
ips = ["192.168.1.5", "10.0.0.2", "192.168.1.100", "172.16.0.4"]

print("Starting Fake Hacker (Log Generator)...")
print(f"Writing logs to: {log_file_path}")

while True:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    event = random.choice(events)
    user = random.choice(users)
    ip = random.choice(ips)

    log_line = f"{now} | {event} | user={user} | ip={ip}\n"

    with open(log_file_path, "a") as file:
        file.write(log_line)

    print(f"Generated: {log_line.strip()}")
    time.sleep(random.randint(2, 15))