"""Solution 2 : Compteur de vues."""

from threading import Lock


class ViewCounter:
    def __init__(self) -> None:
        self._counts: dict[str, int] = {}
        self._lock = Lock()

    def record_view(self, article_id: str) -> None:
        if not article_id:
            raise ValueError("article_id must be non-empty")

        with self._lock:
            self._counts[article_id] = self._counts.get(article_id, 0) + 1

    def get_views(self, article_id: str) -> int:
        with self._lock:
            return self._counts.get(article_id, 0)
