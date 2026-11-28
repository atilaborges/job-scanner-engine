import tempfile
import unittest
from pathlib import Path

from core.history import ListingHistory


class ListingHistoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.history = ListingHistory(Path(self.tmp.name) / "history.db")

    def tearDown(self):
        self.tmp.cleanup()

    def record(self, **extra):
        base = {"title": "Synthetic", "company": "Example",
                "url": "https://example.invalid/job"}
        base.update(extra)
        return base

    def test_first_observation_is_change(self):
        self.assertTrue(self.history.record_observation(self.record())["changed"])

    def test_identical_observation_not_repeated(self):
        self.history.record_observation(self.record())
        result = self.history.record_observation(self.record())
        self.assertFalse(result["changed"])
        self.assertEqual(self.history.count_observations(), 1)

    def test_changed_payload_creates_snapshot(self):
        self.history.record_observation(self.record())
        self.history.record_observation(self.record(title="Updated"))
        self.assertEqual(self.history.count_observations(), 2)

    def test_change_updates_current_store_record(self):
        self.history.record_observation(self.record())
        key = "url:https://example.invalid/job"
        self.history.record_observation(self.record(title="Updated"))
        self.assertEqual(self.history.store.get(key)["title"], "Updated")

    def test_history_payloads_retrievable(self):
        self.history.record_observation(self.record())
        self.history.record_observation(self.record(title="Updated"))
        rows = self.history.history("url:https://example.invalid/job")
        self.assertEqual(len(rows), 2)
        self.assertTrue(all("digest" in item for item in rows))

    def test_key_fallback_supported(self):
        record = {"source_id": "fixture", "source_job_id": "42", "title": "Synthetic"}
        result = self.history.record_observation(record)
        self.assertEqual(result["record_key"], "source:fixture:42")

    def test_non_dict_rejected(self):
        with self.assertRaises(TypeError):
            self.history.record_observation(None)

    def test_nonserializable_rejected(self):
        with self.assertRaises(ValueError):
            self.history.record_observation(self.record(bad=object()))

    def test_non_finite_rejected(self):
        with self.assertRaises(ValueError):
            self.history.record_observation(self.record(value=float("inf")))

    def test_count_by_key(self):
        self.history.record_observation(self.record())
        self.history.record_observation({"url": "https://example.invalid/other"})
        self.assertEqual(self.history.count_observations("url:https://example.invalid/job"), 1)


if __name__ == "__main__":
    unittest.main()
