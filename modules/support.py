from core.db import get_connection
from datetime import datetime

def create_ticket(user_name, issue):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO support_tickets(user_name, issue, created_at) VALUES (?,?,?)",
        (user_name, issue, datetime.now().isoformat(timespec="seconds"))
    )
    conn.commit()
    ticket_id = cur.lastrowid
    conn.close()
    return ticket_id
