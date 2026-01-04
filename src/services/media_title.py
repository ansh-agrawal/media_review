from src.repositories.media_repo import get_media_by_title

def search_media(title):
    rows = get_media_by_title(title)

    if not rows:
        print("No media found")
        return

    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]}")
