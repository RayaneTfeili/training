"""Solution 3 : Mini moteur de recherche."""

import re


class MiniSearch:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._documents: dict[str, set[str]] = {}

    def index_document(self, document_id: str, text: str) -> None:
        if not document_id:
            raise ValueError("document_id must be non-empty")

        self.remove_document(document_id)
        words = self._normalize(text)
        self._documents[document_id] = words

        for word in words:
            self._index.setdefault(word, set()).add(document_id)

    def remove_document(self, document_id: str) -> None:
        for word in self._documents.pop(document_id, set()):
            document_ids = self._index.get(word)
            if document_ids is not None:
                document_ids.discard(document_id)
                if not document_ids:
                    del self._index[word]

    def search(self, query: str) -> list[str]:
        words = sorted(self._normalize(query))
        if not words:
            return []

        result = set(self._index.get(words[0], set()))
        for word in words[1:]:
            result.intersection_update(self._index.get(word, set()))
        return sorted(result)

    @staticmethod
    def _normalize(text: str) -> set[str]:
        if not isinstance(text, str):
            raise ValueError("text must be a string")
        return set(re.findall(r"[a-z0-9]+", text.lower()))
