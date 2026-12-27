import unittest

from mini_search import MiniSearch
from url_shortener import URLShortener
from view_counter import ViewCounter


class URLShortenerTests(unittest.TestCase):
    def test_shortens_resolves_and_reuses_existing_url(self):
        shortener = URLShortener()

        first = shortener.shorten("https://example.com/article")
        duplicate = shortener.shorten("https://example.com/article")
        second = shortener.shorten("https://example.com/other")

        self.assertEqual(first, duplicate)
        self.assertNotEqual(first, second)
        self.assertEqual(
            shortener.resolve(first),
            "https://example.com/article",
        )
        self.assertIsNone(shortener.resolve("missing"))

    def test_rejects_empty_url(self):
        with self.assertRaises(ValueError):
            URLShortener().shorten(" ")


class ViewCounterTests(unittest.TestCase):
    def test_records_and_reads_views(self):
        counter = ViewCounter()

        counter.record_view("article-1")
        counter.record_view("article-1")

        self.assertEqual(counter.get_views("article-1"), 2)
        self.assertEqual(counter.get_views("article-2"), 0)

    def test_rejects_empty_article_id(self):
        with self.assertRaises(ValueError):
            ViewCounter().record_view("")


class MiniSearchTests(unittest.TestCase):
    def setUp(self):
        self.search = MiniSearch()
        self.search.index_document("1", "cat, sat")
        self.search.index_document("2", "dog, ran")
        self.search.index_document("3", "cat, hat")
        self.search.index_document("4", "my cat")

    def test_searches_for_one_word(self):
        self.assertEqual(self.search.search("cat"), ["1", "3", "4"])

    def test_searches_for_multiple_words_with_intersection(self):
        self.search.index_document("5", "cat hat")

        self.assertEqual(self.search.search("cat hat"), ["3", "5"])
        self.assertEqual(self.search.search("unknown"), [])

    def test_updates_document_index(self):
        self.search.index_document("1", "dog")

        self.assertEqual(self.search.search("cat"), ["3", "4"])
        self.assertEqual(self.search.search("dog"), ["1", "2"])


if __name__ == "__main__":
    unittest.main()
