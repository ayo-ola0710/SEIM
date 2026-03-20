import sqlite3
import os
from flask import Flask, request, jsonify, render_template

# 1. Get the exact folder where server.py lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database.db')

# 2. Tell it to go up one level, then into dashboard, then into templates
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'dashboard', 'templates')
STATIC_DIR = os.path.join(BASE_DIR, '..', 'dashboard', 'static')

# 3. Initialize Flask with this bulletproof path
app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            event_type TEXT,
            user TEXT,
            ip TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            severity TEXT,
            description TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/logs', methods=['POST'])
def receive_logs():
    log_data = request.get_json()
    if not log_data:
        return jsonify({"error": "No data provided"}), 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO logs (timestamp, event_type, user, ip)
        VALUES (?, ?, ?, ?)
    ''', (log_data['timestamp'], log_data['event_type'], log_data['user'], log_data['ip']))
    conn.commit()
    conn.close()
    
    return jsonify({"status": "success", "message": "Log saved"}), 200

# --- NEW: The Dashboard UI Route ---
@app.route('/')
def dashboard():
    conn = sqlite3.connect(DB_PATH)
    
    # Grab the 50 most recent logs
    logs = conn.execute('SELECT * FROM logs ORDER BY id DESC LIMIT 50').fetchall()
    
    # Grab the 10 most recent alerts
    alerts = conn.execute('SELECT * FROM alerts ORDER BY id DESC LIMIT 10').fetchall()
    
    # Calculate stats for the dashboard
    total_logs = conn.execute('SELECT COUNT(*) FROM logs').fetchone()[0]
    critical_alerts = conn.execute("SELECT COUNT(*) FROM alerts WHERE severity = 'CRITICAL'").fetchone()[0]
    high_alerts = conn.execute("SELECT COUNT(*) FROM alerts WHERE severity = 'HIGH'").fetchone()[0]
    other_alerts = conn.execute("SELECT COUNT(*) FROM alerts WHERE severity NOT IN ('CRITICAL', 'HIGH')").fetchone()[0]
    unique_ips = conn.execute('SELECT COUNT(DISTINCT ip) FROM logs').fetchone()[0]
    
    conn.close()
    
    # Send this data to our HTML file
    return render_template('dashboard.html', 
                           logs=logs, 
                           alerts=alerts, 
                           total_logs=total_logs,
                           critical_alerts=critical_alerts,
                           high_alerts=high_alerts,
                           other_alerts=other_alerts,
                           unique_ips=unique_ips)

if __name__ == '__main__':
    print("Starting Central SIEM Server on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)