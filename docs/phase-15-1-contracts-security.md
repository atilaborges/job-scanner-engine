# Phase 15.1 — contracts and security

Status: implementation of offline contract checks; no collector activation.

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

## Tests
Implemented in `tests/test_phase_15_1_contracts.py`. Execute locally with:
```
python -m unittest discover -s tests -v
```
