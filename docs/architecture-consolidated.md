# Consolidated architecture

## Boundary
The public repository is a generic, offline engine. Candidate-specific configuration, operational collection, and reports belong in a separate private environment.

## Data flow
1. **Ingestion boundary:** local fixture, manual capture, approved API/feed, or explicitly permitted source adapter.
2. **Parsing:** extract candidate-neutral listing fields from source data.
3. **Normalization:** standardize fields and source identifiers.
4. **Validation:** detect missing/invalid fields and emit warnings.
5. **Deduplication:** remove duplicate records.
6. **Scoring:** optional runtime criteria, never hardcoded candidate data.
7. **Ranking and filtering:** arrange and narrow the records.
8. **Summary/export:** structured output for a private delivery layer.

## Core fields
Fields may include title, company, location, description, source, source URL, publication date, closing date, and collection timestamp when available. Missing fields must remain missing or be represented explicitly; do not fabricate values.

## Error handling
Warnings should identify data quality issues without including sensitive candidate data. Avoid logging source credentials, session material, private criteria, or candidate reports.

## Components already represented
- parsing, normalization, validation, deduplication and offline pipeline
- generic scoring primitive
- ranking, filtering, summary and JSON export
- bounded batch URL planner (planning only; not a network collector)

## Not implemented
Network collection, approved source adapter, candidate private config, private storage, notification/delivery, production scheduling.
