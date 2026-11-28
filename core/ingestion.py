"""Controlled offline ingestion for manual and JSON batches."""
from .connector import collect_from
from .json_source import JsonFileSource

MAX_RECORDS = 500
MAX_SOURCE_ID_LENGTH = 80
MAX_KEYS_PER_RECORD = 100


class _MemorySource:
    def __init__(self, records, source_id):
        self.records = records
        self.source_id = source_id

    def collect(self):
        return self.records


def controlled_ingest(records, source_id):
    """Validate bounded raw inputs and normalize; no network access."""
    if not isinstance(source_id, str) or not source_id.strip():
        raise ValueError("source_id must be a nonblank string")
    source_id = source_id.strip()
    if len(source_id) > MAX_SOURCE_ID_LENGTH:
        raise ValueError("source_id too long")
    if not isinstance(records, list):
        raise TypeError("records must be a list")
    if len(records) > MAX_RECORDS:
        raise ValueError("batch exceeds maximum record count")
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(f"record[{index}] must be a dict")
        if len(record) > MAX_KEYS_PER_RECORD:
            raise ValueError(f"record[{index}] exceeds maximum keys")
    return collect_from(_MemorySource(records, source_id))


def controlled_json_ingest(path, source_id):
    """Load a local JSON list then apply the same bounded ingestion checks."""
    raw = JsonFileSource(path, source_id).collect()
    return controlled_ingest(raw, source_id)
