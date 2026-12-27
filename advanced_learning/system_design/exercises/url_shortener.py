"""Exercice 1 : URL Shortener.

Implementez les methodes de cette classe sans modifier la signature.
"""


class URLShortener:
    def shorten(self, long_url: str) -> str:
        raise NotImplementedError("Implementez la methode shorten")

    def resolve(self, short_code: str) -> str | None:
        raise NotImplementedError("Implementez la methode resolve")
