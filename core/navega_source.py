"""Safe URL-building utilities for Navega Mais Empregos.

This module does not fetch pages or parse live HTML. It only builds search URLs
based on the observed public query structure, pending source-policy review.
"""
from urllib.parse import urlencode

BASE_URL = "https://navegamaisempregos.empregaja.org/oportunidades"


def build_search_url(term: str, bairro: str = "", page: int = 1) -> str:
    """Build a search URL using observed parameters; page must be positive."""
    if not isinstance(term, str) or not term.strip():
        raise ValueError("term must be a non-empty string")
    if not isinstance(page, int) or isinstance(page, bool) or page < 1:
        raise ValueError("page must be a positive integer")
    params = {"termo": term.strip(), "bairro": bairro, "page": page}
    return f"{BASE_URL}?{urlencode(params)}"
