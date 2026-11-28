"""Minimal normalization primitives; no candidate data or network access."""


def normalize_listing(raw: dict, source_id: str) -> dict:
    """Return a normalized listing record from a synthetic/raw input."""
    return {
        "source_id": source_id,
        "source_job_id": raw.get("source_job_id"),
        "title": (raw.get("title") or "").strip() or None,
        "company": (raw.get("company") or "").strip() or None,
        "location": (raw.get("location") or "").strip() or None,
        "url": raw.get("url"),
        "description": raw.get("description"),
        "salary_min": raw.get("salary_min"),
        "salary_max": raw.get("salary_max"),
        "salary_fixed": raw.get("salary_fixed"),
    }
