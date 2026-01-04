import json
from ..cache import r
from src.repositories.media_repo import get_media_by_id

def get_top_rated_media_type():
    total = {}   # media_type -> total rating
    count = {}   # media_type -> count

    all_users = [int(u) for u in r.smembers("users")]

    for user_id in all_users:
        

        reviews = r.lrange(f"user:{user_id}:reviews", 0, -1)

        for rj in reviews:
            review = json.loads(rj)

            media = get_media_by_id(review["media_id"])
            if not media:
                continue

            media_type = media[2] 
            total[media_type] = total.get(media_type, 0) + int(review["rating"])
            count[media_type] = count.get(media_type, 0) + 1

    if not total:
        print("No reviews found")
        return

    avg = {m: total[m] / count[m] for m in total}
    top_media_type = max(avg, key=avg.get)

    print(f"Top Rated Media Type: {top_media_type}")
