from  ..repositories import media_repo,review_repositories
from ..model import pattern
from ..services import notify_users


def add_review(user_id, media_id, rating, comment):

    review_repositories.review(user_id, media_id, rating, comment)

    review = {
        "user_id":user_id,
        "media_id": media_id,
        "rating": rating,
        "comment": comment
    }

    review_repositories.save_review(user_id, review)
    notify_users.show_latest_notification(media_id)
