"""Validate a generic private-profile configuration structure.

This module validates synthetic/generic configuration data only. It does not
load secrets, connect to external services, or collect job listings.
"""
from __future__ import annotations

import json
import copy
import math
from pathlib import Path
from typing import Any

ALLOWED_KEYS = {
    "schema_version",
    "profile_label",
    "locations",
    "role_keywords",
    "exclude_keywords",
    "criteria",
    "constraints",
    "output_preferences",
}
MAX_BYTES = 16_384
MAX_ITEMS = 100
MAX_TEXT_LENGTH = 256


class ProfileConfigError(ValueError):
    """Raised when a profile configuration is invalid."""


def _validate_text_list(value: Any, field: str) -> None:
    if not isinstance(value, list) or len(value) > MAX_ITEMS:
        raise ProfileConfigError(f"Invalid field: {field}")
    for item in value:
        if not isinstance(item, str) or not item.strip() or len(item) > MAX_TEXT_LENGTH:
            raise ProfileConfigError(f"Invalid field: {field}")


def _validate_json_value(value: Any, field: str = "criteria", depth: int = 0) -> None:
    if depth > 8:
        raise ProfileConfigError(f"Invalid field: {field}")
    if value is None or isinstance(value, (str, bool, int)):
        if isinstance(value, str) and len(value) > MAX_TEXT_LENGTH:
            raise ProfileConfigError(f"Invalid field: {field}")
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ProfileConfigError(f"Invalid field: {field}")
        return
    if isinstance(value, list):
        if len(value) > MAX_ITEMS:
            raise ProfileConfigError(f"Invalid field: {field}")
        for item in value:
            _validate_json_value(item, field, depth + 1)
        return
    if isinstance(value, dict):
        if len(value) > MAX_ITEMS:
            raise ProfileConfigError(f"Invalid field: {field}")
        for key, item in value.items():
            if not isinstance(key, str) or len(key) > MAX_TEXT_LENGTH:
                raise ProfileConfigError(f"Invalid field: {field}")
            _validate_json_value(item, field, depth + 1)
        return
    raise ProfileConfigError(f"Invalid field: {field}")


def validate_profile_config(config: Any) -> dict[str, Any]:
    if not isinstance(config, dict):
        raise ProfileConfigError("Configuration must be an object")
    unknown = set(config) - ALLOWED_KEYS
    if unknown:
        raise ProfileConfigError("Unknown configuration keys")
    if config.get("schema_version") != "1":
        raise ProfileConfigError("Invalid schema_version")
    label = config.get("profile_label")
    if label is not None and (
        not isinstance(label, str) or not label.strip() or len(label) > MAX_TEXT_LENGTH
    ):
        raise ProfileConfigError("Invalid profile_label")
    for field in ("locations", "role_keywords", "exclude_keywords"):
        if field in config:
            _validate_text_list(config[field], field)
    for field in ("criteria", "constraints", "output_preferences"):
        if field in config:
            if not isinstance(config[field], dict):
                raise ProfileConfigError(f"Invalid field: {field}")
            _validate_json_value(config[field], field)
    # Return a detached copy so callers cannot mutate the original input through the validated result.\n    return copy.deepcopy(config)\n\n\ndef load_profile_config(path: str | Path) -> dict[str, Any]:
    path = Path(path)
    try:
        if path.stat().st_size > MAX_BYTES:
            raise ProfileConfigError("Configuration file too large")
        raw = path.read_text(encoding="utf-8")
        config = json.loads(raw)
    except ProfileConfigError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError):
        raise ProfileConfigError("Configuration could not be loaded") from None
    return validate_profile_config(config)
