# Phase 15.5 — history and change detection

Status: **PASS — 91 tests executed locally via Termux (Android), all passing.**

## Scope
Record successive observations of generic listing records locally, avoiding duplicate snapshots when the serialized content is unchanged.

## Behavior
- Stable identity uses existing storage key contract.
- Canonical JSON serialization and SHA-256 content digest.
- Repeat observation of identical content is not recorded again.
- Changed content produces a new history snapshot and updates current local record.
- History can be retrieved per record and counted.
- Tests use temporary SQLite files and synthetic records.

## Test evidence\n- Command: `python -m unittest discover -s tests -v`\n- Result: **Ran 91 tests — OK; zero failures/errors.**\n- Evidence: user-provided Termux screenshot (local execution).\n\n## Safeguards
- Local SQLite only; no network, portal collection, candidate profile, cloud storage or paid services.
- No timestamps or digest presented as source authenticity verification.
- Prototype is not hardened for concurrent production operations.

## Files
- `core/history.py`
- `tests/test_phase_15_5_history.py`

Run:
```
python -m unittest discover -s tests -v
```
