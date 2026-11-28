import unittest
from urllib.parse import parse_qs, urlparse

from core.navega_source import BASE_URL, build_search_url


class NavegaSearchUrlTests(unittest.TestCase):
    def test_observed_search_url_shape(self):
        url = build_search_url("Comercial", "", 2)
        parsed = urlparse(url)
        self.assertEqual(parsed.scheme, "https")
        self.assertEqual(parsed.netloc, "navegamaisempregos.empregaja.org")
        self.assertEqual(parsed.path, "/oportunidades")
        self.assertEqual(parse_qs(parsed.query), {"termo": ["Comercial"], "page": ["2"]})

    def test_encodes_term(self):
        query = parse_qs(urlparse(build_search_url("vendas externas", page=1)).query)
        self.assertEqual(query["termo"], ["vendas externas"])

    def test_rejects_empty_term(self):
        with self.assertRaises(ValueError):
            build_search_url(" ")

    def test_rejects_invalid_page(self):
        for value in (0, -1, 1.5, True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    build_search_url("Comercial", page=value)


if __name__ == "__main__":
    unittest.main()
