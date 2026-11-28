import unittest
from core.normalizer import normalize_listing
from core.deduplication import deduplicate


class CoreBootstrapTests(unittest.TestCase):
    def test_normalize_trims_title(self):
        result = normalize_listing({"title": "  Sales  ", "url": "https://example.invalid/job/1"}, "dummy")
        self.assertEqual(result["title"], "Sales")
        self.assertEqual(result["source_id"], "dummy")

    def test_deduplicate_by_url(self):
        items = [{"url": "https://example.invalid/1"}, {"url": "https://example.invalid/1"}]
        self.assertEqual(len(deduplicate(items)), 1)

    def test_deduplicate_without_url(self):
        items = [{"source_id": "x", "source_job_id": "1"}, {"source_id": "x", "source_job_id": "1"}]
        self.assertEqual(len(deduplicate(items)), 1)


if __name__ == "__main__":
    unittest.main()
