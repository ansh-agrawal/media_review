import json
from ..cache import r

def show_latest_notification(media_id):
    key = f"media:{media_id}:reviews"

    review_json = r.lindex(key, 0)

    if not review_json:
        print(" No notifications found for this media")
        return

    review = json.loads(review_json)

    print("\n Recent Review Notification")
    print(f"User {review['user_id']} added review:")
    print(f" \"{review['comment']}\"")


