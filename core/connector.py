"""Connector contract for job sources. No networking is implemented here."""
from typing import Protocol


class JobSource(Protocol):
    source_id: str

    def collect(self) -> list[dict]:
        """Return raw public listing records; implementations must respect source rules."""
        ...


def collect_from(source: JobSource) -> list[dict]:
    """Collect from a source and normalize its records using the common schema."""
    from .normalizer import normalize_listing
    raw_records = source.collect()
    if not isinstance(raw_records, list):
        raise TypeError("Source collect() must return a list")
    normalized = []
    for record in raw_records:
        if not isinstance(record, dict):
            raise TypeError("Each collected listing must be a dict")
        normalized.append(normalize_listing(record, source.source_id))
    return normalized
