import unittest

from core.profile_validation import validate_criteria, MAX_CRITERIA


class ProfileCriteriaValidationTests(unittest.TestCase):
    def test_valid_synthetic_criteria(self):
        self.assertEqual(validate_criteria([
            {"field": "title", "contains": "sales", "weight": 10},
            {"field": "location", "contains": "Navegantes", "weight": 5},
        ]), [])

    def test_empty_list_is_valid(self):
        self.assertEqual(validate_criteria([]), [])

    def test_non_list_rejected(self):
        self.assertEqual(validate_criteria({}), ["criteria:not_list"])

    def test_non_dict_item_rejected(self):
        self.assertIn("criteria[0]:not_dict", validate_criteria([None]))

    def test_invalid_field_rejected(self):
        self.assertIn("criteria[0]:unsupported_field",
                      validate_criteria([{"field": "password", "contains": "x"}]))

    def test_missing_or_blank_values_rejected(self):
        errors = validate_criteria([{"field": "", "contains": " ", "weight": 0}])
        self.assertIn("criteria[0]:invalid_field", errors)
        self.assertIn("criteria[0]:invalid_contains", errors)

    def test_weight_bool_rejected(self):
        self.assertIn("criteria[0]:invalid_weight",
                      validate_criteria([{"field": "title", "contains": "x", "weight": True}]))

    def test_weight_range_enforced(self):
        self.assertIn("criteria[0]:weight_out_of_range",
                      validate_criteria([{"field": "title", "contains": "x", "weight": 1001}]))

    def test_unknown_keys_rejected(self):
        self.assertIn("criteria[0]:unsupported_keys",
                      validate_criteria([{"field": "title", "contains": "x", "token": "secret"}]))

    def test_duplicate_criteria_detected(self):
        items = [{"field": "title", "contains": "Sales", "weight": 1},
                 {"field": "title", "contains": "sales", "weight": 2}]
        self.assertIn("criteria[1]:duplicate", validate_criteria(items))

    def test_maximum_criteria_enforced(self):
        payload = [{"field": "title", "contains": str(i), "weight": 1}
                   for i in range(MAX_CRITERIA + 1)]
        self.assertEqual(validate_criteria(payload), ["criteria:too_many"])


if __name__ == "__main__":
    unittest.main()
