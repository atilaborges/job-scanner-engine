import tempfile
import unittest
from pathlib import Path

from core.orchestration import run_offline_workflow


FIXTURE = """
<html><body>
<div class="job-card">
<a href="https://example.invalid/oportunidade/commercial-1"><h2>Commercial Analyst</h2></a>
<p class="company">Synthetic Co</p><p class="location">Navegantes</p>
</div>
</body></html>
"""


class OfflineOrchestrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def criteria(self):
        return [{"field": "title", "contains": "Commercial", "weight": 5}]

    def test_full_flow_and_export(self):
        result = run_offline_workflow([FIXTURE], self.criteria(),
                                     history_path=Path(self.tmp.name)/"db.sqlite")
        self.assertEqual(len(result["records"]), 1)
        self.assertEqual(result["report"]["results"][0]["scoring"]["score"], 5)
        self.assertIn('"results"', result["json"])

    def test_history_persists_and_repeat_is_stable(self):
        path=Path(self.tmp.name)/"db.sqlite"
        first=run_offline_workflow([FIXTURE],self.criteria(),history_path=path)
        second=run_offline_workflow([FIXTURE],self.criteria(),history_path=path)
        self.assertTrue(first["history"][0]["changed"])
        self.assertFalse(second["history"][0]["changed"])

    def test_filter_can_return_empty_results(self):
        result=run_offline_workflow([FIXTURE],self.criteria(),
                                    filters={"location":"Elsewhere"})
        self.assertEqual(result["report"]["results"],[])
        self.assertEqual(result["report"]["summary"]["total_listings"],0)

    def test_limit_applied(self):
        result=run_offline_workflow([FIXTURE],self.criteria(),limit=0)
        self.assertEqual(result["report"]["results"],[])

    def test_invalid_pages_type_rejected(self):
        with self.assertRaises(TypeError):
            run_offline_workflow("not a list")

    def test_invalid_page_rejected(self):
        with self.assertRaises(TypeError):
            run_offline_workflow([None])

    def test_invalid_criteria_rejected(self):
        with self.assertRaises(TypeError):
            run_offline_workflow([FIXTURE],scoring_criteria="bad")

    def test_invalid_limit_rejected(self):
        with self.assertRaises(ValueError):
            run_offline_workflow([FIXTURE],limit=-1)

    def test_warnings_propagate(self):
        result=run_offline_workflow([FIXTURE],warnings=["synthetic"])
        self.assertIn("synthetic",result["warnings"])
        self.assertEqual(result["report"]["summary"]["warning_count"],1)

    def test_no_history_when_path_omitted(self):
        result=run_offline_workflow([FIXTURE],self.criteria())
        self.assertEqual(result["history"],[])


if __name__ == "__main__":
    unittest.main()
