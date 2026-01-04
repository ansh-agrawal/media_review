import json
from ..cache import r
from database import get_connection

def review(user_id,media_id,rating,comment):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO reviews (user_id, media_id, rating, comment)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, media_id, rating, comment)
        )

        conn.commit()
        conn.close()

def save_review(user_id, review):

    
    r.lpush(f"user:{user_id}:reviews", json.dumps(review))
    r.sadd("users", user_id)

    r.lpush(
        f"media:{review['media_id']}:reviews",
        json.dumps(review)
    )

def get_reviews_by_user(user_id):
    return r.lrange(f"user:{user_id}:reviews", 0, -1)

