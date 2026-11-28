"""Offline pipeline orchestration: parsing, normalization, validation, deduplication."""
from core.html_parser import parse_job_cards
from core.normalizer import normalize_listing
from core.validation import validate_listing
from core.deduplication import deduplicate


SOURCE_ID = "navega_fixture"


def process_html_pages(html_pages):
    """Process locally supplied HTML pages; never fetches the network."""
    if not isinstance(html_pages, list):
        raise TypeError("html_pages must be a list of strings")
    records = []
    warnings = []
    for index, html in enumerate(html_pages, start=1):
        if not isinstance(html, str):
            raise TypeError(f"page {index} must be a string")
        for item in parse_job_cards(html):
            normalized = normalize_listing(item, SOURCE_ID)
            warnings.extend([f"page {index}: {warning}" for warning in validate_listing(normalized)])
            records.append(normalized)
    return {"records": deduplicate(records), "warnings": warnings}
