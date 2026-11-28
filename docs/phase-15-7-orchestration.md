# Phase 15.7 — Orchestration and resilience

Status: implemented; local test execution pending.

## Scope
Integrate offline HTML fixture processing, optional SQLite history, generic report generation and JSON export.

## Safeguards
- Fixture HTML only; no network access or live collection.
- Criteria are runtime inputs; no private profile is embedded.
- SQLite is only used when the caller supplies a local path.
- Inputs and limits are validated through existing module contracts.
- Warnings propagate to the report.
- Tests use synthetic records and fixtures.

## Test cases
Full workflow, history repeat stability, empty filtered results, limits, invalid input types, criteria validation, warning propagation, and history omission.

## Files
- `core/orchestration.py`
- `tests/test_phase_15_7_orchestration.py`

Run:
```
python -m unittest discover -s tests -v
```
