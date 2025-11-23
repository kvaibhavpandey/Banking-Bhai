import sqlite3
import os

DB_PATH = os.path.join("data", "banking.db")

def get_connection():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_account (
            id INTEGER PRIMARY KEY,
            name TEXT DEFAULT 'Vaibhav',
            balance REAL DEFAULT 0
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT,
            issue TEXT,
            created_at TEXT
        )
    """)

    # ensure one default user
    cur.execute("SELECT id FROM user_account WHERE id=1")
    if not cur.fetchone():
        cur.execute("INSERT INTO user_account(id, name, balance) VALUES (1, 'Vaibhav', 0)")
    conn.commit()
    conn.close()
