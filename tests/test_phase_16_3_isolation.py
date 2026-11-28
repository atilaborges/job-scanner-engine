import json
import tempfile
import unittest
from pathlib import Path

from core.private_profile import ProfileConfigError, load_profile_config, validate_profile_config

SAMPLE = {
    "schema_version": "1",
    "profile_label": "synthetic-isolation",
    "locations": ["Example City"],
    "role_keywords": ["Example Role"],
    "exclude_keywords": [],
    "criteria": {"weights": {"example": 1}},
    "constraints": {},
    "output_preferences": {},
}


class ProfileIsolationTests(unittest.TestCase):
    def test_validation_returns_detached_copy(self):
        result = validate_profile_config(SAMPLE)
        result["criteria"]["weights"]["example"] = 99
        self.assertEqual(SAMPLE["criteria"]["weights"]["example"], 1)

    def test_nested_mutations_do_not_leak_to_input(self):
        result = validate_profile_config(SAMPLE)
        result["locations"].append("Other City")
        self.assertEqual(SAMPLE["locations"], ["Example City"])

    def test_loader_returns_detached_data(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "synthetic.json"
            path.write_text(json.dumps(SAMPLE), encoding="utf-8")
            first = load_profile_config(path)
            first["criteria"]["weights"]["example"] = 7
            second = load_profile_config(path)
            self.assertEqual(second["criteria"]["weights"]["example"], 1)

    def test_loader_error_does_not_echo_sensitive_content(self):
        marker = "SYNTHETIC_MARKER_SHOULD_NOT_LEAK"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.json"
            path.write_text(marker + " {bad", encoding="utf-8")
            with self.assertRaises(ProfileConfigError) as context:
                load_profile_config(path)
            self.assertNotIn(marker, str(context.exception))

    def test_invalid_config_is_not_modified(self):
        config = dict(SAMPLE, unexpected_synthetic_field="x")
        before = dict(config)
        with self.assertRaises(ProfileConfigError):
            validate_profile_config(config)
        self.assertEqual(config, before)


if __name__ == "__main__":
    unittest.main()
