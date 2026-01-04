from database import get_connection

def get_all_media():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, title, type FROM media")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_media_by_id(media_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, title, type FROM media WHERE id = ?",
        (media_id,)
    )
    row = cur.fetchone()
    conn.close()
    return row

def get_media_by_title(title):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, title, type FROM media WHERE title LIKE ?",
        (f"%{title}%",)
    )
    rows = cur.fetchall()

    conn.close()
    return rows
