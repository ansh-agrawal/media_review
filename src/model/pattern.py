from .movies import Movie
from .songs import Song
from .webshow import WebShow

class MediaFactory:

    @staticmethod
    def create_media(media_type, media_id, title):
        if media_type == "movie":
            return Movie(media_id, title)
        elif media_type == "song":
            return Song(media_id, title)
        elif media_type == "webshow":
            return WebShow(media_id, title)
        else:
            raise ValueError("Invalid media type")
