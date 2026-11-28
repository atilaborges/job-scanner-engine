import unittest
from core.ranking import rank_listings
from core.filtering import filter_listings
from core.summary import summarize_listings
from core.export_json import export_json

class BatchFeaturesTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"title":"Vendedor", "location":"Navegantes/SC", "scoring":{"score":5}},
            {"title":"Comercial", "location":"Itajaí/SC", "scoring":{"score":12}},
            {"title":"Analista", "location":"Blumenau/SC"}
        ]
    def test_ranking(self):
        self.assertEqual(rank_listings(self.items)[0]["scoring"]["score"],12)
    def test_filters(self):
        self.assertEqual(len(filter_listings(self.items,{"location":"itajai"})),1)
        self.assertEqual(len(filter_listings(self.items,{"title":"comercial"})),1)
    def test_summary(self):
        summary=summarize_listings(self.items,["warn"])
        self.assertEqual(summary["total_listings"],3)
        self.assertEqual(summary["scored_listings"],2)
        self.assertEqual(summary["warning_count"],1)
    def test_json_export(self):
        encoded=export_json(self.items)
        self.assertIn('"score": 12',encoded)
    def test_invalid_inputs(self):
        with self.assertRaises(TypeError): rank_listings("bad")
        with self.assertRaises(ValueError): filter_listings(self.items,{"salary":"x"})
        with self.assertRaises(ValueError): export_json({"x":object()})

if __name__ == "__main__": unittest.main()
