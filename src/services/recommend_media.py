import json
from ..repositories import review_repositories, media_repo
from .user_favorite import get_favorite_media_type



def recommend_media(user_id):
    fav = get_favorite_media_type(user_id)
    if not fav:
        print("No recommendations")
        return
    reviews = review_repositories.get_reviews_by_user(user_id)

    reviewed_media_ids = set()
    for rj in reviews:
        r = json.loads(rj)
        reviewed_media_ids.add(r["media_id"])

    rows = media_repo.get_all_media()

    print(f"Recommended {fav}s:")
    found = False

    for r in rows:
        if r[2] == fav and r[0] not in reviewed_media_ids:
            print("-", r[1])
            found = True

    if not found:
        print("No new media to recommend")
