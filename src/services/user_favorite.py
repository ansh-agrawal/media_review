from ..repositories import review_repositories,media_repo
from ..cache import r
import json

def get_favorite_media_type(user_id):
    key = f"user:{user_id}:reviews"
    reviews = r.lrange(key, 0, -1)


    if not reviews:
        return None

    total = {}
    count = {}

    for k in reviews:
        review = json.loads(k)
        media_id=review["media_id"]
        media = media_repo.get_media_by_id(media_id)
        media_type=media[2]

        total[media_type] = total.get(media_type, 0) + review["rating"]
        count[media_type] = count.get(media_type, 0) + 1

    avg = {m: total[m] / count[m] for m in total}
    return max(avg, key=avg.get)
