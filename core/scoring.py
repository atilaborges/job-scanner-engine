"""Generic vacancy scoring primitive.

Profile criteria must be supplied at runtime from a private configuration.
This module contains no candidate-specific data, defaults, or profile.
"""


def score_listing(listing, criteria):
    if not isinstance(listing, dict):
        raise TypeError("listing must be a dictionary")
    if not isinstance(criteria, list):
        raise TypeError("criteria must be a list")
    score = 0
    matched = []
    unmet = []
    for criterion in criteria:
        if not isinstance(criterion, dict):
            raise TypeError("each criterion must be a dictionary")
        field = criterion.get("field")
        expected = criterion.get("contains")
        weight = criterion.get("weight", 0)
        if not isinstance(field, str) or not field:
            raise ValueError("criterion field must be a non-empty string")
        if not isinstance(expected, str) or not expected:
            raise ValueError("criterion contains must be a non-empty string")
        if not isinstance(weight, int) or isinstance(weight, bool):
            raise ValueError("criterion weight must be an integer")
        value = listing.get(field)
        hit = isinstance(value, str) and expected.casefold() in value.casefold()
        if hit:
            score += weight
            matched.append({"field": field, "contains": expected, "weight": weight})
        else:
            unmet.append({"field": field, "contains": expected, "weight": weight})
    return {"score": score, "matched": matched, "unmet": unmet}
