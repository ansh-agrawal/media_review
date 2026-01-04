from ..cache import r

from database import get_connection

def create_user(name, email, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (name, email, password)
    )

    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    print("user registered")
    return user_id


def get_user_by_email(email):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, name, email, password FROM users WHERE email = ?",
        (email,)
    )

    row = cur.fetchone()
    conn.close()
    return row



