"""Solution 1 : URL Shortener."""


class URLShortener:
    ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def __init__(self) -> None:
        self._urls: dict[str, str] = {}
        self._next_id = 1

    def shorten(self, long_url: str) -> str:
        if not isinstance(long_url, str) or not long_url.strip():
            raise ValueError("long_url must be a non-empty string")

        normalized_url = long_url.strip()
        for code, url in self._urls.items():
            if url == normalized_url:
                return code

        code = self._encode(self._next_id)
        self._next_id += 1
        self._urls[code] = normalized_url
        return code

    def resolve(self, short_code: str) -> str | None:
        return self._urls.get(short_code)

    @classmethod
    def _encode(cls, number: int) -> str:
        if number == 0:
            return cls.ALPHABET[0]

        base = len(cls.ALPHABET)
        encoded = []
        while number:
            number, remainder = divmod(number, base)
            encoded.append(cls.ALPHABET[remainder])
        return "".join(reversed(encoded))
