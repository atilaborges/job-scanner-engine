import unittest

from core.reporting import build_report, explain_score, export_report


class ReportingTests(unittest.TestCase):
    def listings(self):
        return [
            {"title": "Sales A", "company": "A", "location": "Navegantes",
             "scoring": {"score": 8, "matched": [{"field": "title", "contains": "Sales"}],
                         "unmet": []}},
            {"title": "Sales B", "company": "B", "location": "Itajaí",
             "scoring": {"score": 4, "matched": [], "unmet": [{"field": "title"}]}},
            {"title": "Unscored", "company": "C", "location": "Navegantes"}
        ]

    def test_ranks_by_score(self):
        report = build_report(self.listings())
        self.assertEqual(report["results"][0]["company"], "A")
        self.assertEqual(report["results"][1]["company"], "B")

    def test_explanation_attached(self):
        report = build_report(self.listings())
        self.assertEqual(report["results"][0]["score_explanation"]["score"], 8)
        self.assertEqual(report["results"][0]["score_explanation"]["matched_criteria"][0]["contains"], "Sales")

    def test_unscored_explanation_is_none(self):
        report = build_report(self.listings())
        self.assertIsNone(report["results"][2]["score_explanation"])

    def test_filtering_applied(self):
        report = build_report(self.listings(), {"location": "Navegantes"})
        self.assertEqual(len(report["results"]), 2)
        self.assertEqual(report["summary"]["total_listings"], 2)

    def test_limit(self):
        report = build_report(self.listings(), limit=1)
        self.assertEqual(len(report["results"]), 1)

    def test_summary_includes_unscored(self):
        report = build_report(self.listings())
        self.assertEqual(report["summary"]["unscored_listings"], 1)

    def test_warnings_copied(self):
        report = build_report(self.listings(), warnings=["synthetic warning"])
        self.assertEqual(report["summary"]["warning_count"], 1)
        self.assertEqual(report["warnings"], ["synthetic warning"])

    def test_export_json(self):
        output = export_report(build_report(self.listings()))
        self.assertIn('"results"', output)
        self.assertIn('"score_explanation"', output)

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            build_report(self.listings(), limit=-1)

    def test_invalid_explanation(self):
        with self.assertRaises(TypeError):
            explain_score(None)


if __name__ == "__main__":
    unittest.main()
