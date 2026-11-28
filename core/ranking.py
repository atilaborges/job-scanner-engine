"""Deterministic ranking for already processed listings."""


def rank_listings(listings, score_field="scoring"):
    if not isinstance(listings, list):
        raise TypeError("listings must be a list")
    for item in listings:
        if not isinstance(item, dict):
            raise TypeError("each listing must be a dictionary")
    def score(item):
        data = item.get(score_field, {})
        value = data.get("score", 0) if isinstance(data, dict) else 0
        return value if isinstance(value, (int, float)) and not isinstance(value, bool) else 0
    return sorted(listings, key=score, reverse=True)
