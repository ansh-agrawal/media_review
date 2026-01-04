from  .review import add_review

from concurrent.futures import ThreadPoolExecutor


def process_bulk_reviews(file_name):
    tasks = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        with open(file_name) as f:
            for line in f:
                user_id, media_id, rating, comment = line.strip().split(",")
                task = executor.submit(
                    add_review,
                    int(user_id),
                    int(media_id),
                    int(rating),
                    comment,
                )

                tasks.append(task)
                
        for task in tasks:
            task.result()


