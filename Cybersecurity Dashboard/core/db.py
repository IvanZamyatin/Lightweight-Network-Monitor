import sqlite3
from datetime import datetime

DB_NAME = "netwatch.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        mac TEXT,
        hostname TEXT,
        timestamp TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        message TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

def log_device(ip, mac, hostname="unknown"):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        INSERT INTO devices (ip, mac, hostname, timestamp)
        VALUES (?, ?, ?, ?)
    """, (ip, mac, hostname, datetime.now().isoformat()))

    conn.commit()
    conn.close()

def log_alert(alert_type, message):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        INSERT INTO alerts (type, message, timestamp)
        VALUES (?, ?, ?)
    """, (alert_type, message, datetime.now().isoformat()))

    conn.commit()
    conn.close()