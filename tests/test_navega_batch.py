import unittest
from urllib.parse import parse_qs, urlparse

from core.navega_batch import build_search_batch


class NavegaBatchPlanTests(unittest.TestCase):
    def test_builds_bounded_batch_for_terms_and_pages(self):
        urls = build_search_batch(["Comercial", "Vendas"], pages=2)
        self.assertEqual(len(urls), 4)
        self.assertEqual(parse_qs(urlparse(urls[0]).query)["page"], ["1"])
        self.assertEqual(parse_qs(urlparse(urls[1]).query)["page"], ["2"])
        self.assertEqual(parse_qs(urlparse(urls[2]).query)["termo"], ["Vendas"])

    def test_rejects_empty_terms_and_invalid_limits(self):
        for args in [([], 1), (["Comercial"], 0), (["Comercial"], 11), ([""], 1)]:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    build_search_batch(args[0], pages=args[1])

    def test_rejects_too_many_terms(self):
        with self.assertRaises(ValueError):
            build_search_batch([f"term{i}" for i in range(21)])


if __name__ == "__main__":
    unittest.main()
