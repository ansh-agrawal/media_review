from .media import Media

class Song(Media):
    def __init__(self, media_id, title):
        super().__init__(media_id, title, "songs")
