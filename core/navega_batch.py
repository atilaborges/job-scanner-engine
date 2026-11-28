"""Offline batch planning for observed Navega search URLs.

This module creates a bounded list of search URLs; it does not fetch them.
"""
from core.navega_source import build_search_url

MAX_TERMS = 20
MAX_PAGES = 10


def build_search_batch(terms, pages=1, bairro=""):
    if not isinstance(terms, list) or not terms:
        raise ValueError("terms must be a non-empty list")
    if len(terms) > MAX_TERMS:
        raise ValueError(f"terms cannot exceed {MAX_TERMS}")
    if not isinstance(pages, int) or isinstance(pages, bool) or pages < 1 or pages > MAX_PAGES:
        raise ValueError(f"pages must be between 1 and {MAX_PAGES}")
    cleaned = []
    for term in terms:
        if not isinstance(term, str) or not term.strip():
            raise ValueError("each term must be a non-empty string")
        cleaned.append(term.strip())
    return [build_search_url(term, bairro, page)
            for term in cleaned for page in range(1, pages + 1)]
