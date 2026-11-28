# Phase 15.6 — Ranking and delivery

Status: implemented; local test execution pending.

## Scope
Build a report from caller-supplied records, apply generic filters, rank by existing scoring field, attach transparent criterion explanations, summarize and export JSON.

## Behavior
- Filtering uses existing generic filter utility.
- Ranking is deterministic through existing rank module.
- Each scored item gets an explanation object referencing matched/unmet runtime criteria.
- Unscored items remain in report and are marked with null explanation.
- Summary covers the filtered collection before optional output truncation.
- Optional limit constrains displayed results only.
- JSON export uses safe serialization.

## Safeguards
- No candidate profile or specific criteria embedded in code.
- Tests use synthetic data.
- No network, external delivery, or real job data.
- Export function returns text; no files or external transmission.

## Files
- `core/reporting.py`
- `tests/test_phase_15_6_reporting.py`

Run:
```
python -m unittest discover -s tests -v
```
