"""Validation helpers for synthetic/private runtime criteria; no profile storage."""
ALLOWED_FIELDS = {
    "title", "company", "location", "description", "salary_min",
    "salary_max", "salary_fixed", "source_id"
}
MAX_CRITERIA = 100
MIN_WEIGHT = -1000
MAX_WEIGHT = 1000


def validate_criteria(criteria):
    """Return a list of errors. Empty list indicates a valid criteria payload."""
    if not isinstance(criteria, list):
        return ["criteria:not_list"]
    if len(criteria) > MAX_CRITERIA:
        return ["criteria:too_many"]
    errors = []
    seen = set()
    for i, item in enumerate(criteria):
        prefix = f"criteria[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix}:not_dict")
            continue
        if set(item) - {"field", "contains", "weight"}:
            errors.append(f"{prefix}:unsupported_keys")
        field = item.get("field")
        contains = item.get("contains")
        weight = item.get("weight", 0)
        if not isinstance(field, str) or not field.strip():
            errors.append(f"{prefix}:invalid_field")
        elif field not in ALLOWED_FIELDS:
            errors.append(f"{prefix}:unsupported_field")
        if not isinstance(contains, str) or not contains.strip():
            errors.append(f"{prefix}:invalid_contains")
        if not isinstance(weight, int) or isinstance(weight, bool):
            errors.append(f"{prefix}:invalid_weight")
        elif weight < MIN_WEIGHT or weight > MAX_WEIGHT:
            errors.append(f"{prefix}:weight_out_of_range")
        if isinstance(field, str) and isinstance(contains, str):
            key = (field, contains.casefold())
            if key in seen:
                errors.append(f"{prefix}:duplicate")
            seen.add(key)
    return errors
