from .media import Media

class Movie(Media):
    def __init__(self, media_id, title):
        super().__init__(media_id, title,"movies")

