"""Generic, profile-neutral listing filters."""

import unicodedata


def _fold(value):
    value = value.casefold()
    return "".join(
        char for char in unicodedata.normalize("NFKD", value)
        if not unicodedata.combining(char)
    )


def filter_listings(listings, filters=None):
    if not isinstance(listings, list):
        raise TypeError("listings must be a list")
    filters = filters or {}
    if not isinstance(filters, dict):
        raise TypeError("filters must be a dictionary")
    allowed = {"title", "company", "location", "description"}
    if any(key not in allowed for key in filters):
        raise ValueError("unsupported filter field")
    for item in listings:
        if not isinstance(item, dict):
            raise TypeError("each listing must be a dictionary")
    def matches(item):
        for field, needle in filters.items():
            if not isinstance(needle, str):
                raise TypeError("filter values must be strings")
            value = item.get(field)
            if not isinstance(value, str) or _fold(needle) not in _fold(value):
                return False
        return True
    return [item for item in listings if matches(item)]
