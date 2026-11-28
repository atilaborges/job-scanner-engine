"""Offline pipeline orchestration: parsing, normalization, validation, deduplication."""
from core.html_parser import parse_job_cards
from core.normalizer import normalize_job
from core.validation import validate_record
from core.deduplication import deduplicate_records


def process_html_pages(html_pages):
    """Process a list of locally supplied HTML pages; never fetches the network."""
    if not isinstance(html_pages, list):
        raise TypeError("html_pages must be a list of strings")
    records = []
    warnings = []
    for index, html in enumerate(html_pages, start=1):
        if not isinstance(html, str):
            raise TypeError(f"page {index} must be a string")
        parsed = parse_job_cards(html)
        for item in parsed:
            normalized = normalize_job(item)
            result = validate_record(normalized)
            records.append(normalized)
            if result:
                warnings.extend([f"page {index}: {warning}" for warning in result])
    unique = deduplicate_records(records)
    return {"records": unique, "warnings": warnings}
