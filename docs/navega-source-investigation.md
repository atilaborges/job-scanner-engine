# Navega Mais Empregos — Source investigation

Status: investigation notes and offline URL builder only.

## User-observed navigation
- Search form accepts a job term.
- Results appear as listing cards.
- A listing opens an individual page.
- Individual URLs observed in the form `/oportunidade/<slug>-<numeric-id>`.
- Search pagination is exposed through a `page` query parameter.
- Example user-provided search URL: `https://navegamaisempregos.empregaja.org/oportunidades?termo=Comercial&bairro=&page=2`.
- Screenshot indicated 20 items per page and 226 results for the specific observed search.

## Implemented in this phase
- `core/navega_source.py` builds search URLs with the observed `termo`, `bairro`, and `page` parameters.
- No network requests, scraping, browser automation, profile processing, persistence, scheduling, or candidate data.

## Not verified
- Source terms and permission for automated access.
- HTML response structure and extraction selectors.
- Whether all pages are consistently available by direct request.
- Rate limits, robots directives, and any anti-automation restrictions.

## Next gate
Review source rules and access conditions before live retrieval. If permitted, capture a minimal public HTML fixture for parser design, excluding personal applicant data and avoiding authentication or restriction bypass. Keep the collector disabled until review and offline tests pass.
