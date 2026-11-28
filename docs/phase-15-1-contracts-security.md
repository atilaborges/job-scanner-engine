# Phase 15.1 — contracts and security

Status: **PASS — executed on Android via Termux (2026-11-28)**. Collector remains disabled.

## Scope
- Check the generic source connector's contract (list of dictionary records).
- Confirm input shape errors fail closed with explicit exceptions.
- Verify normalized output receives a source identifier.
- Exercise validation of required fields and URL protocol.
- Verify batch-planning limits and invalid input rejection.
- Use synthetic data only; no network calls or candidate-specific data.

## Acceptance criteria
1. Source collector returns a list; invalid top-level types raise `TypeError`.
2. Each record is a dictionary; malformed records raise `TypeError`.
3. Valid records pass through the common normalization contract.
4. Validation flags missing core fields and non-HTTP(S) URL schemes.
5. Batch planner enforces term and page limits, and rejects invalid inputs.
6. Tests remain offline and use synthetic fixtures only.

## Exclusions and safeguards
- No network or browser access.
- No candidate profile, salary, personal history, private criteria, or report data.
- No secrets or authentication.
- No workflow changes, scheduling, live sources, persistence, or paid services.

## Test evidence
- Command: `python -m unittest discover -s tests -v`
- Environment: Android, Termux, Python.
- Result: **46 tests run, all passed (OK), zero failures.**
- Evidence was provided by the project owner via terminal screenshot.
- Tests executed locally; this was not a GitHub Actions run.

## Tests
Implemented in `tests/test_phase_15_1_contracts.py`. Execute locally with:
```
python -m unittest discover -s tests -v
```
