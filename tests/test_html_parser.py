import unittest
from pathlib import Path

from core.html_parser import parse_job_links, parse_job_cards

FIXTURE = Path(__file__).parent / "fixtures" / "navega_sample.html"


class OfflineHtmlParserTests(unittest.TestCase):
    def test_extracts_links_and_titles_from_fixture(self):
        records = parse_job_links(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["title"], "Consultor comercial")
        self.assertEqual(records[0]["url"], "https://navegamaisempregos.empregaja.org/oportunidade/consultor-comercial-12345")
        self.assertIn("Itajaí/SC", records[0]["description"])

    def test_ignores_non_job_links(self):
        records = parse_job_links('<a href="/sobre">Sobre</a><a href="/oportunidade/x-1">X</a>')
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["title"], "X")

    def test_extracts_structured_card_fields(self):
        records = parse_job_cards(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["company"], "Empresa Exemplo")
        self.assertEqual(records[0]["location"], "Itajaí/SC")
        self.assertEqual(records[0]["description"], "Venda consultiva e prospecção.")

    def test_skips_card_without_job_link(self):
        records = parse_job_cards('<div class="job-card"><p class="company">X</p></div>')
        self.assertEqual(records, [])


if __name__ == "__main__":
    unittest.main()
