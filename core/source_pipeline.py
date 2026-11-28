"""Offline pipeline orchestration: parsing, normalization, validation, deduplication and optional scoring."""
from core.html_parser import parse_job_cards
from core.normalizer import normalize_listing
from core.validation import validate_listing
from core.deduplication import deduplicate
from core.scoring import score_listing


SOURCE_ID = "navega_fixture"


def process_html_pages(html_pages, scoring_criteria=None):
    """Process locally supplied HTML pages; never fetches the network.

    Optional criteria are runtime input, not stored in this module.
    """
    if not isinstance(html_pages, list):
        raise TypeError("html_pages must be a list of strings")
    if scoring_criteria is not None and not isinstance(scoring_criteria, list):
        raise TypeError("scoring_criteria must be a list or None")
    records = []
    warnings = []
    for index, html in enumerate(html_pages, start=1):
        if not isinstance(html, str):
            raise TypeError(f"page {index} must be a string")
        for item in parse_job_cards(html):
            normalized = normalize_listing(item, SOURCE_ID)
            warnings.extend([f"page {index}: {warning}" for warning in validate_listing(normalized)])
            records.append(normalized)
    unique_records = deduplicate(records)
    if scoring_criteria is not None:
        for record in unique_records:
            record["scoring"] = score_listing(record, scoring_criteria)
    return {"records": unique_records, "warnings": warnings}
