# Offline pipeline integration

This stage connects the parser, normalizer, validator and deduplication modules
for locally supplied synthetic HTML fixtures.

- Input: list of HTML strings.
- No HTTP/network requests.
- No candidate profile or ranking logic.
- Returns normalized unique records and validation warnings.
- Source-specific selectors remain unverified; fixture is synthetic.
