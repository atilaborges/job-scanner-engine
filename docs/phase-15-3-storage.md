# Phase 15.3 — storage foundation

Status: **PASS — executed on Android via Termux (2026-11-28)**.

## Scope
A local SQLite storage primitive for generic listing records. This is not a profile store.

## Behavior
- Create table automatically on use.
- Save/upsert records using URL identity, or source_id + source_job_id fallback.
- Read a single record, list records, count records, and delete records.
- JSON serialization rejects non-serializable and non-finite values.
- SQLite parameterized queries used for record keys.
- Tests use temporary databases and synthetic data only.

## Safeguards
- No cloud/database service, network, credentials, scheduling, collectors, candidate profile, or personal data.
- Storage paths supplied by caller; test DBs are temporary and cleaned up.
- The module is a local prototype, not yet hardened for concurrent production use, migration, encryption, or backup.

## Test evidence\n- Command: `python -m unittest discover -s tests -v`\n- Environment: Android, Termux, Python.\n- Result: **69 tests run, all passed (OK), zero failures.**\n- Evidence provided by project owner via terminal screenshot.\n- Local execution; not a GitHub Actions run.\n\n## Files
- `core/storage.py`
- `tests/test_phase_15_3_storage.py`

Run:
```
python -m unittest discover -s tests -v
```
