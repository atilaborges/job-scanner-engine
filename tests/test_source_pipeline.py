import unittest
from pathlib import Path

from core.source_pipeline import process_html_pages

FIXTURE = Path(__file__).parent / "fixtures" / "navega_sample.html"


class OfflinePipelineTests(unittest.TestCase):
    def test_pipeline_from_fixture(self):
        result = process_html_pages([FIXTURE.read_text(encoding="utf-8")])
        self.assertEqual(len(result["records"]), 2)
        self.assertEqual(result["warnings"], [])

    def test_deduplicates_multiple_pages(self):
        html = FIXTURE.read_text(encoding="utf-8")
        result = process_html_pages([html, html])
        self.assertEqual(len(result["records"]), 2)

    def test_pipeline_applies_optional_runtime_scoring(self):
        html = FIXTURE.read_text(encoding="utf-8")
        criteria = [{"field": "title", "contains": "comercial", "weight": 4}]
        result = process_html_pages([html], scoring_criteria=criteria)
        self.assertTrue(all("scoring" in record for record in result["records"]))
        self.assertTrue(all(record["scoring"]["score"] >= 0 for record in result["records"]))

    def test_rejects_invalid_input(self):
        with self.assertRaises(TypeError):
            process_html_pages("not a list")
        with self.assertRaises(TypeError):
            process_html_pages([None])
        with self.assertRaises(TypeError):
            process_html_pages([], scoring_criteria="invalid")


if __name__ == "__main__":
    unittest.main()
