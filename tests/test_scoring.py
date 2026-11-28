import unittest
from core.scoring import score_listing


class ScoringTests(unittest.TestCase):
    def test_scores_matches_and_reports_unmet(self):
        listing = {"title": "Consultor Comercial", "location": "Itajaí/SC"}
        criteria = [
            {"field": "title", "contains": "comercial", "weight": 10},
            {"field": "location", "contains": "Itajaí", "weight": 5},
            {"field": "title", "contains": "gerente", "weight": 3},
        ]
        result = score_listing(listing, criteria)
        self.assertEqual(result["score"], 15)
        self.assertEqual(len(result["matched"]), 2)
        self.assertEqual(len(result["unmet"]), 1)

    def test_case_insensitive(self):
        self.assertEqual(score_listing({"x": "ABC"}, [{"field": "x", "contains": "abc", "weight": 2}])["score"], 2)

    def test_rejects_bad_inputs(self):
        with self.assertRaises(TypeError):
            score_listing([], [])
        with self.assertRaises(ValueError):
            score_listing({}, [{"field": "", "contains": "x", "weight": 1}])


if __name__ == "__main__":
    unittest.main()
