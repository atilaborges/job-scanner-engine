import unittest
from pathlib import Path

from core.html_parser import parse_job_links


FIXTURE = Path(__file__).parent / "fixtures" / "navega_sample.html"


class OfflineHtmlParserTests(unittest.TestCase):
    def test_extracts_links_and_titles_from_fixture(self):
        html = FIXTURE.read_text(encoding="utf-8")
        records = parse_job_links(html)
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["title"], "Consultor comercial")
        self.assertEqual(records[0]["url"], "https://navegamaisempregos.empregaja.org/oportunidade/consultor-comercial-12345")
        self.assertIn("Itajaí/SC", records[0]["description"])

    def test_ignores_non_job_links(self):
        records = parse_job_links('<a href="/sobre">Sobre</a><a href="/oportunidade/x-1">X</a>')
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["title"], "X")


if __name__ == "__main__":
    unittest.main()
