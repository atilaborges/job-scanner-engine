"""Safe JSON serialization of caller-supplied listing data."""
import json


def export_json(data, indent=2):
    try:
        return json.dumps(data, ensure_ascii=False, indent=indent, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError("data is not JSON-serializable") from exc
