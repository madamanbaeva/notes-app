class Note:
    """A note with a title, text and tags."""

    def __init__(self, title, text, tags):
        if not title.strip():
            raise ValueError("title is empty")
        self._title = title
        self._text = text
        self._tags = tags

    def __str__(self):
        return f"{self._title}: {self._text}"

    def word_count(self):
        return len(self._text.split())
