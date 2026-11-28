import json
import tempfile
import unittest
from pathlib import Path
from core.connector import collect_from
from core.json_source import JsonFileSource


class JsonSourceTests(unittest.TestCase):
    def test_load_and_normalize_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.json"
            path.write_text(json.dumps([{"title":"Vendedor","url":"https://example.invalid/job"}]), encoding="utf-8")
            records = collect_from(JsonFileSource(path, "fixture"))
            self.assertEqual(records[0]["source_id"], "fixture")
            self.assertEqual(records[0]["title"], "Vendedor")

    def test_reject_non_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.json"
            path.write_text(json.dumps({"title":"bad"}), encoding="utf-8")
            with self.assertRaises(TypeError): JsonFileSource(path, "fixture").collect()

    def test_reject_non_object_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.json"
            path.write_text(json.dumps(["bad"]), encoding="utf-8")
            with self.assertRaises(TypeError): JsonFileSource(path, "fixture").collect()


if __name__ == "__main__":
    unittest.main()
