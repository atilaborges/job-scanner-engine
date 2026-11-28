import unittest
from core.connector import collect_from
from core.validation import validate_listing


class DummySource:
    source_id = "synthetic"
    def collect(self):
        return [{"title": "Analyst", "company": "Example", "location": "SC", "url": "https://example.invalid/1"}]


class ConnectorContractTests(unittest.TestCase):
    def test_collect_normalizes(self):
        result = collect_from(DummySource())
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["source_id"], "synthetic")
        self.assertEqual(result[0]["title"], "Analyst")

    def test_validation_clean_record(self):
        record = {"source_id":"x", "title":"A", "company":"B", "location":"C", "url":"https://example.invalid"}
        self.assertEqual(validate_listing(record), [])

    def test_validation_warnings(self):
        record = {"source_id":"x", "url":"ftp://example.invalid"}
        warnings = validate_listing(record)
        self.assertIn("missing:title", warnings)
        self.assertIn("url:not_http", warnings)

    def test_non_list_source_result_rejected(self):
        class BadSource:
            source_id = "bad"
            def collect(self): return "not a list"
        with self.assertRaises(TypeError): collect_from(BadSource())


if __name__ == "__main__":
    unittest.main()
