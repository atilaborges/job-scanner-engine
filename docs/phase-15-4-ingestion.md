# Phase 15.4 — controlled ingestion

Status: **PASS — executed on Android via Termux (2026-11-28)**.

## Scope
Bounded offline ingestion of manually supplied records or local JSON files, followed by the shared normalization contract.

## Limits and behavior
- Batch must be a list; maximum 500 records.
- Each record must be a dictionary; maximum 100 keys per record.
- Source identifier must be a nonblank string of at most 80 characters.
- JSON adapter requires a JSON list of object records.
- Inputs are normalized through the shared connector.
- No network collection or source-specific scraping.

## Safeguards
- Synthetic fixtures only in tests.
- No real job data, candidate profile, private reports, network, credentials, cloud services, or paid services.
- This does not establish permission to ingest from any external portal.

## Test evidence\n- Command: `python -m unittest discover -s tests -v`\n- Environment: Android, Termux, Python.\n- Result: **80 tests run, all passed (OK), zero failures.**\n- Evidence reported by project owner.\n- Local execution; not a GitHub Actions run.\n\n## Files
- `core/ingestion.py`
- `tests/test_phase_15_4_ingestion.py`

Run:
```
python -m unittest discover -s tests -v
```
