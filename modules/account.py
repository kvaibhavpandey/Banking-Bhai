from core.db import get_connection

def get_balance(user_id=1):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT balance FROM user_account WHERE id=?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else 0.0

def update_balance(amount, user_id=1):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE user_account SET balance=? WHERE id=?", (amount, user_id))
    conn.commit()
    conn.close()

def deposit(amount, user_id=1):
    bal = get_balance(user_id)
    new_bal = bal + amount
    update_balance(new_bal, user_id)
    return new_bal

def withdraw(amount, user_id=1):
    bal = get_balance(user_id)
    if amount > bal:
        return None, "Insufficient balance."
    new_bal = bal - amount
    update_balance(new_bal, user_id)
    return new_bal, None
