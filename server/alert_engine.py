import sqlite3
import time
import os
from datetime import datetime, timedelta

# Get the exact folder where alert_engine.py lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database.db')

print("Starting Alert Engine... Watching for hackers...")

# This loop keeps the detective working forever, checking every 10 seconds
while True:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 1. Figure out exactly what time it was 60 seconds ago
    time_threshold = (datetime.now() - timedelta(seconds=60)).strftime("%Y-%m-%d %H:%M:%S")

    # 2. The SQL Query: "Count how many LOGIN_FAILED events happened per IP in the last 60 seconds"
    cursor.execute('''
        SELECT ip, COUNT(*) as fail_count
        FROM logs
        WHERE event_type = 'LOGIN_FAILED' AND timestamp >= ?
        GROUP BY ip
        HAVING fail_count >= 5
    ''', (time_threshold,))

    # 3. Fetch the results (This will be a list of guilty IP addresses)
    suspicious_ips = cursor.fetchall()

    for row in suspicious_ips:
        ip_address = row[0]
        fail_count = row[1]
        
        description = f"High severity: {fail_count} failed logins detected from IP {ip_address} within 60 seconds."
        
        # 4. Save this newly discovered threat into the 'alerts' database table
        cursor.execute('''
            INSERT INTO alerts (timestamp, severity, description, status)
            VALUES (?, ?, ?, ?)
        ''', (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "HIGH", description, "NEW"))
        
        conn.commit()
        print(f"🚨 ALERT TRIGGERED: {description}")

    conn.close()
    
    # Rest for 10 seconds before checking the database again
    time.sleep(10)