"""Batch 15.1 — contract and safety boundary tests (synthetic/offline only)."""
import unittest

from core.connector import collect_from
from core.validation import validate_listing
from core.navega_batch import build_search_batch, MAX_TERMS, MAX_PAGES


class DummySource:
    source_id = "synthetic"

    def collect(self):
        return [{"title": "Sales role", "company": "Example", "location": "Navegantes",
                 "url": "https://example.invalid/job/1"}]


class BadSource:
    source_id = "synthetic"

    def collect(self):
        return "not-a-list"


class ContractSafetyTests(unittest.TestCase):
    def test_connector_contract_normalizes_records(self):
        records = collect_from(DummySource())
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["source_id"], "synthetic")
        self.assertEqual(records[0]["title"], "Sales role")

    def test_connector_rejects_non_list(self):
        with self.assertRaises(TypeError):
            collect_from(BadSource())

    def test_connector_rejects_non_dict_record(self):
        class Source:
            source_id = "synthetic"
            def collect(self):
                return [None]
        with self.assertRaises(TypeError):
            collect_from(Source())

    def test_validation_reports_missing_fields(self):
        warnings = validate_listing({"title": "Role"})
        self.assertIn("missing:source_id", warnings)
        self.assertIn("missing:company", warnings)
        self.assertIn("missing:location", warnings)
        self.assertIn("missing:url", warnings)

    def test_validation_rejects_non_http_url(self):
        warnings = validate_listing({"source_id": "x", "title": "Role",
                                    "company": "Example", "location": "City",
                                    "url": "javascript:alert(1)"})
        self.assertIn("url:not_http", warnings)

    def test_batch_plan_is_bounded_and_offline(self):
        urls = build_search_batch(["sales", "logistics"], pages=2)
        self.assertEqual(len(urls), 4)
        self.assertTrue(all(isinstance(url, str) for url in urls))

    def test_batch_rejects_term_limit(self):
        with self.assertRaises(ValueError):
            build_search_batch(["term"] * (MAX_TERMS + 1))

    def test_batch_rejects_page_limit(self):
        with self.assertRaises(ValueError):
            build_search_batch(["term"], pages=MAX_PAGES + 1)

    def test_batch_rejects_boolean_page_count(self):
        with self.assertRaises(ValueError):
            build_search_batch(["term"], pages=True)

    def test_batch_rejects_invalid_terms(self):
        for terms in ([], ["  "], [None]):
            with self.subTest(terms=terms):
                with self.assertRaises(ValueError):
                    build_search_batch(terms)


if __name__ == "__main__":
    unittest.main()
