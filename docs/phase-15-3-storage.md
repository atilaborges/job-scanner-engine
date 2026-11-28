# Phase 15.3 — storage foundation

Status: implementation pending local test execution.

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

## Files
- `core/storage.py`
- `tests/test_phase_15_3_storage.py`

Run:
```
python -m unittest discover -s tests -v
```
