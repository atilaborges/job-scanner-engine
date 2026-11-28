"""Lightweight checks for normalized job records; no candidate data involved."""
REQUIRED_KEYS = ("source_id", "title", "company", "location", "url")


def validate_listing(record: dict) -> list[str]:
    """Return validation warnings; empty list means no warnings."""
    if not isinstance(record, dict):
        return ["record is not a dict"]
    warnings = []
    for key in REQUIRED_KEYS:
        if not record.get(key):
            warnings.append(f"missing:{key}")
    url = record.get("url")
    if url and not (url.startswith("https://") or url.startswith("http://")):
        warnings.append("url:not_http")
    return warnings
