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

    def test_rejects_invalid_input(self):
        with self.assertRaises(TypeError):
            process_html_pages("not a list")
        with self.assertRaises(TypeError):
            process_html_pages([None])


if __name__ == "__main__":
    unittest.main()
