import tempfile
import unittest
from pathlib import Path

from core.storage import ListingStore


class ListingStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.store = ListingStore(Path(self.temp_dir.name) / "test.db")

    def tearDown(self):
        self.temp_dir.cleanup()

    def sample(self, **extra):
        record = {"title": "Synthetic job", "company": "Example",
                  "url": "https://example.invalid/1"}
        record.update(extra)
        return record

    def test_save_and_get_roundtrip(self):
        key = self.store.save(self.sample())
        self.assertEqual(self.store.get(key)["title"], "Synthetic job")

    def test_count_increments(self):
        self.store.save(self.sample())
        self.assertEqual(self.store.count(), 1)

    def test_upsert_same_url(self):
        key = self.store.save(self.sample())
        updated = self.sample(title="Updated")
        self.assertEqual(self.store.save(updated), key)
        self.assertEqual(self.store.count(), 1)
        self.assertEqual(self.store.get(key)["title"], "Updated")

    def test_key_fallback_source_and_job_id(self):
        key = self.store.save({"source_id": "mock", "source_job_id": "123", "title": "x"})
        self.assertEqual(key, "source:mock:123")

    def test_invalid_key_rejected(self):
        with self.assertRaises(ValueError):
            self.store.save({"title": "Missing identity"})

    def test_non_dict_rejected(self):
        with self.assertRaises(TypeError):
            self.store.save(None)

    def test_non_serializable_rejected(self):
        with self.assertRaises(ValueError):
            self.store.save(self.sample(extra=object()))

    def test_non_finite_number_rejected(self):
        with self.assertRaises(ValueError):
            self.store.save(self.sample(score=float("nan")))

    def test_delete_existing(self):
        key = self.store.save(self.sample())
        self.assertTrue(self.store.delete(key))
        self.assertEqual(self.store.count(), 0)

    def test_delete_missing_returns_false(self):
        self.assertFalse(self.store.delete("missing"))

    def test_list_records(self):
        self.store.save(self.sample(url="https://example.invalid/1"))
        self.store.save(self.sample(url="https://example.invalid/2"))
        self.assertEqual(self.store.count(), 2)
        self.assertEqual(len(self.store.list_records()), 2)

    def test_missing_get_returns_none(self):
        self.assertIsNone(self.store.get("missing"))


if __name__ == "__main__":
    unittest.main()
