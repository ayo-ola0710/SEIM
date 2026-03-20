import sqlite3
import time
import os
from datetime import datetime, timedelta

# Get the exact folder where alert_engine.py lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database.db')

print("Starting Alert Engine... Watching for hackers...")

while True:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    time_threshold = (datetime.now() - timedelta(seconds=60)).strftime("%Y-%m-%d %H:%M:%S")

    # 1. BRUTE FORCE (3 failures in 60s)
    cursor.execute('''
        SELECT ip, COUNT(*) as fail_count FROM logs
        WHERE event_type = 'LOGIN_FAILED' AND timestamp >= ?
        GROUP BY ip HAVING fail_count >= 3
    ''', (time_threshold,))
    
    for row in cursor.fetchall():
        ip_addr = row[0]
        fail_count = row[1]
        
        # Check if we already alerted for this IP in the last 60 seconds to avoid spam
        cursor.execute('SELECT id FROM alerts WHERE severity = "HIGH" AND description LIKE ? AND timestamp >= ?', 
                       (f"%{ip_addr}%", time_threshold))
        
        if not cursor.fetchone():
            description = f"High severity: {fail_count} failed logins detected from IP {ip_addr}."
            cursor.execute('INSERT INTO alerts (timestamp, severity, description, status) VALUES (?, ?, ?, ?)', 
                           (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "HIGH", description, "NEW"))
            print(f"🚨 {description}")

    # 2. MEDIUM SEVERITY (Password Reset Locked)
    cursor.execute('''
        SELECT ip, user FROM logs 
        WHERE event_type = 'PASSWORD_RESET_LOCKED' AND timestamp >= ?
    ''', (time_threshold,))
    
    for row in cursor.fetchall():
        description = f"Medium severity: Account '{row[1]}' locked from IP {row[0]}."
        cursor.execute('INSERT INTO alerts (timestamp, severity, description, status) VALUES (?, ?, ?, ?)', 
                       (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "MEDIUM", description, "NEW"))
        print(f"⚠️ {description}")

    # 3. CRITICAL SEVERITY (SQL Injection)
    cursor.execute('''
        SELECT ip FROM logs 
        WHERE event_type = 'SQL_INJECTION_ATTEMPT' AND timestamp >= ?
    ''', (time_threshold,))
    
    for row in cursor.fetchall():
        description = f"CRITICAL: SQL Injection attack detected from IP {row[0]}."
        cursor.execute('INSERT INTO alerts (timestamp, severity, description, status) VALUES (?, ?, ?, ?)', 
                       (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "CRITICAL", description, "NEW"))
        print(f"🔥 {description}")
    
    # 4. CRITICAL SEVERITY (XSS Attempt)
    cursor.execute('''
        SELECT ip FROM logs 
        WHERE event_type = 'XSS_ATTEMPT_DETECTED' AND timestamp >= ?
    ''', (time_threshold,))
    
    for row in cursor.fetchall():
        description = f"CRITICAL: XSS attempt detected from IP {row[0]}."
        cursor.execute('INSERT INTO alerts (timestamp, severity, description, status) VALUES (?, ?, ?, ?)', 
                       (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "CRITICAL", description, "NEW"))
        print(f"🔥 {description}")

    # 5. SERVER HEALTH (Disk Space Critical)
    # We don't need to count this one. If a server says it's full even once, it's an emergency.
    cursor.execute('''
        SELECT ip FROM logs 
        WHERE event_type = 'DISK_SPACE_CRITICAL' AND timestamp >= ?
    ''', (time_threshold,))
    
    for row in cursor.fetchall():
        ip_address = row[0]
        description = f"SYSTEM ALERT: Server at IP {ip_address} is critically low on disk space!"
        
        cursor.execute('''
            INSERT INTO alerts (timestamp, severity, description, status) 
            VALUES (?, ?, ?, ?)
        ''', (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "CRITICAL", description, "NEW"))
        
        print(f"💾 {description}")

    conn.commit()
    conn.close()
    time.sleep(10)