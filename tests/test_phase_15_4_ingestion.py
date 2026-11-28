import json
import tempfile
import unittest
from pathlib import Path

from core.ingestion import controlled_ingest, controlled_json_ingest, MAX_RECORDS


class ControlledIngestionTests(unittest.TestCase):
    def sample(self, **extra):
        record = {"title": " Synthetic role ", "company": " Example Co ",
                  "location": "Navegantes", "url": "https://example.invalid/1"}
        record.update(extra)
        return record

    def test_manual_records_normalized(self):
        result = controlled_ingest([self.sample()], "manual")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["source_id"], "manual")
        self.assertEqual(result[0]["title"], "Synthetic role")

    def test_empty_batch_allowed(self):
        self.assertEqual(controlled_ingest([], "mock"), [])

    def test_non_list_rejected(self):
        with self.assertRaises(TypeError):
            controlled_ingest({}, "mock")

    def test_non_dict_record_rejected(self):
        with self.assertRaises(TypeError):
            controlled_ingest([None], "mock")

    def test_source_id_empty_rejected(self):
        with self.assertRaises(ValueError):
            controlled_ingest([], " ")

    def test_source_id_length_limit(self):
        with self.assertRaises(ValueError):
            controlled_ingest([], "x" * 81)

    def test_batch_limit(self):
        with self.assertRaises(ValueError):
            controlled_ingest([{}] * (MAX_RECORDS + 1), "mock")

    def test_record_key_limit(self):
        record = {str(i): i for i in range(101)}
        with self.assertRaises(ValueError):
            controlled_ingest([record], "mock")

    def test_json_file_ingestion(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.json"
            path.write_text(json.dumps([self.sample()]), encoding="utf-8")
            result = controlled_json_ingest(path, "jsonfixture")
            self.assertEqual(result[0]["company"], "Example Co")

    def test_json_non_list_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.json"
            path.write_text(json.dumps({"job": 1}), encoding="utf-8")
            with self.assertRaises(TypeError):
                controlled_json_ingest(path, "fixture")

    def test_json_non_object_record_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.json"
            path.write_text(json.dumps([1]), encoding="utf-8")
            with self.assertRaises(TypeError):
                controlled_json_ingest(path, "fixture")


if __name__ == "__main__":
    unittest.main()
