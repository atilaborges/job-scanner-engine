import json
import math
import tempfile
import unittest
from pathlib import Path

from core.private_profile import ProfileConfigError, load_profile_config, validate_profile_config


SAMPLE = {
    "schema_version": "1",
    "profile_label": "synthetic-test",
    "locations": ["Example City"],
    "role_keywords": ["Example Role"],
    "exclude_keywords": ["Example Exclusion"],
    "criteria": {},
    "constraints": {},
    "output_preferences": {"format": "json"},
}


class PrivateProfileContractTests(unittest.TestCase):
    def test_valid_synthetic_contract(self):
        self.assertEqual(validate_profile_config(SAMPLE), SAMPLE)

    def test_rejects_non_object(self):
        with self.assertRaises(ProfileConfigError):
            validate_profile_config([])

    def test_rejects_missing_schema(self):
        config = dict(SAMPLE)
        del config["schema_version"]
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_unknown_key(self):
        config = dict(SAMPLE, secret="nope")
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_invalid_list_types(self):
        config = dict(SAMPLE, locations="Example City")
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_blank_list_item(self):
        config = dict(SAMPLE, role_keywords=[" "])
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_non_dict_criteria(self):
        config = dict(SAMPLE, criteria=[])
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_non_finite_values(self):
        config = dict(SAMPLE, criteria={"weight": float("nan")})
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_rejects_deeply_nested_values(self):
        value = {}
        cursor = value
        for _ in range(10):
            cursor["nested"] = {}
            cursor = cursor["nested"]
        config = dict(SAMPLE, criteria=value)
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)

    def test_loader_reads_synthetic_json(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.json"
            path.write_text(json.dumps(SAMPLE), encoding="utf-8")
            self.assertEqual(load_profile_config(path), SAMPLE)

    def test_loader_hides_parse_error_details(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.json"
            path.write_text("{bad", encoding="utf-8")
            with self.assertRaises(ProfileConfigError) as context:
                load_profile_config(path)
            self.assertNotIn("{bad", str(context.exception))


if __name__ == "__main__":
    unittest.main()
