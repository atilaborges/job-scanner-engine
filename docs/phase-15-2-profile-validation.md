# Phase 15.2 — private profile criteria validation

Status: **PASS — executed on Android via Termux (2026-11-28)**. No real profile/configuration integration.

## Scope
- Validate a criteria payload shape using synthetic data only.
- Restrict matching fields to an explicit generic allowlist.
- Enforce criteria count and weight limits.
- Reject malformed entries, unknown keys and duplicate field/value criteria.
- No personal data, profile persistence, secrets, external requests or reports.

## Acceptance criteria
1. Payload must be a list; maximum 100 criteria.
2. Each criterion must be a dictionary with supported keys only.
3. Field must be in the neutral allowlist.
4. Match value must be a nonblank string.
5. Weight must be an integer (boolean excluded) within -1000 to 1000.
6. Duplicate criteria are detected case-insensitively.
7. Tests use synthetic values and remain offline.

## Safeguards / exclusions
- No real candidate data or profile values.
- No private storage, integration, collection or delivery.
- No logging of profile values.
- This validates a criteria payload only; it does not implement secure storage.

## Test evidence
- Command: `python -m unittest discover -s tests -v`
- Environment: Android, Termux, Python.
- Result: **57 tests run, all passed (OK), zero failures.**
- Evidence provided by project owner.
- Local execution; not a GitHub Actions run.

## Files
- `core/profile_validation.py`
- `tests/test_phase_15_2_profile_validation.py`

Run locally:
```
python -m unittest discover -s tests -v
```
