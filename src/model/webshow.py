from .media import Media

class WebShow(Media):
    def __init__(self, media_id, title):
        super().__init__(media_id, title, "webshow")
