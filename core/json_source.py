"""JSON file adapter for offline/source-export testing; no network access."""
import json
from pathlib import Path


class JsonFileSource:
    """Load a list of raw listings from a local JSON file."""
    def __init__(self, path: str | Path, source_id: str):
        self.path = Path(path)
        self.source_id = source_id

    def collect(self) -> list[dict]:
        with self.path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, list):
            raise TypeError("JSON source file must contain a list of listing objects")
        if any(not isinstance(item, dict) for item in data):
            raise TypeError("Every JSON listing must be an object")
        return data
