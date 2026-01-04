import argparse
from threading import Thread

from src.services.media_service import list_all_media
from src.services import review
from src.services.recommend_media import recommend_media
from src.repositories import user_repository,review_repositories
from src.services import login_user,bulk_review, media_title,top_rated_media, notify_users

from database import init_db


def main():
    init_db()
    parser = argparse.ArgumentParser(
        description="Media Review System (CLI)"
    )



    
    parser.add_argument(
    "--register",
    nargs=3,
    metavar=("NAME", "EMAIL", "PASSWORD")
)

    parser.add_argument(
        "--login",
        nargs=2,
        metavar=("EMAIL", "PASSWORD")
    )


    parser.add_argument(
        "--list",
        action="store_true",
        help="List all media"
    )

    parser.add_argument(
        "--review",
        nargs=4,
        metavar=("user_id, media_id, rating, comment"),
        help="Add a review for a media"
    )

    parser.add_argument(
    "--bulk-review",
    nargs=1,
    metavar=("file_name"),
    help="Add multiple reviews from a file using multithreading"
)


    parser.add_argument(
        "--recommend",
        metavar="user_id",
        help="recommend to the particular user"
    )

    parser.add_argument(
    "--notification",
    metavar="media_id",
    help="Show most recent review for a media"
)
    
    parser.add_argument(
        "--search",
        metavar="title",
        help="Show media with title"
    )

    parser.add_argument(
        "--top-rated",
        action="store_true",
        help="Show top rated media type"
    )


    args = parser.parse_args()

    if args.list:
        list_all_media()

    elif args.review:
        user_id=int(args.review[0])
        media_id = int(args.review[1])
        rating = int(args.review[2])
        comment = args.review[3]
        review.add_review(user_id,media_id,rating,comment)
    
    elif args.bulk_review:
        file_name=args.bulk_review[0]
        bulk_review.process_bulk_reviews(file_name)



    elif args.recommend:
        user_id = int(args.recommend)
        recommend_media(user_id)
    
    elif args.register:
        name, email, password = args.register
        user_repository.create_user(name, email, password)
        print("user_registered")

    elif args.login:
        email, password = args.login
        login_user.login_user(email, password)

    elif args.search:
        title=args.search
        media_title.search_media(title)

    elif args.top_rated:
        top_rated_media.get_top_rated_media_type()
    
    elif args.notification:
        media_id=args.notification
        notify_users.show_latest_notification(media_id)


    else:
        parser.print_help()


if __name__ == "__main__":
    main()
