from ..repositories import media_repo
from ..model import pattern

def list_all_media():
    rows = media_repo.get_all_media()
    for r in rows:
        media = pattern.MediaFactory.create_media(
            r[2], r[0], r[1]
        )
        print(f"{media.id} | {media.title} | {media.media_type}")
