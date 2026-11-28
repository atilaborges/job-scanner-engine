# Job Scanner Engine

A modular, privacy-conscious engine for discovering and evaluating publicly accessible job listings.

## Security posture
- Generic public code only; no candidate profile or personal history.
- No secrets configured or accessed.
- No live portal scraping enabled.
- Workflow is manual-only and runs unit tests with synthetic data.
- No report artifacts or job data uploaded.
- Do not add personal data, tokens, browser cookies, credentials, or real reports here.

## Development
Python 3.11+. Run:
```
python -m unittest discover -s tests -v
```

## Consolidation status
Phase 14 planning consolidation is documented. Offline processing and utilities are implemented; live collection, private-profile storage, persistent history, and private delivery remain unimplemented and gated by approval.

- [Phase 14 consolidation](docs/phase-14-consolidation.md)
- [Consolidated architecture](docs/architecture-consolidated.md)
- [Private profile integration specification](docs/private-profile-integration-spec.md)
- [Operational protocol](docs/operational-protocol.md)
- [Gap register](docs/gap-register-phase-14.md)
- [Navega source access review](docs/source-access-review-navega.md)

## Phase 15 batches
- [Batch 15.1 — Contracts and security](docs/phase-15-1-contracts-security.md): **passed locally, 46 tests.**
- [Batch 15.2 — Private criteria validation](docs/phase-15-2-profile-validation.md): **passed locally, 57 total tests.**
- [Batch 15.3 — Storage foundation](docs/phase-15-3-storage.md): **passed locally, 69 total tests.**
- [Batch 15.4 — Controlled ingestion](docs/phase-15-4-ingestion.md): **passed locally, 80 total tests.**
- [Batch 15.5 — History and change detection](docs/phase-15-5-history.md): **passed locally, 91 total tests.**
- [Batch 15.6 — Ranking and delivery](docs/phase-15-6-reporting.md): **passed locally, 101 total tests.**\n- [Batch 15.7 — Orchestration and resilience](docs/phase-15-7-orchestration.md): **passed locally, 111 total tests.**

## Roadmap
1. Security and test-only bootstrap.
2. Connector contract, normalization, and offline utilities.
3. Source-specific permission/access review and approved ingestion method.
4. Private profile integration, only after security design and explicit approval.
5. Private result delivery and duplicate tracking.
6. Scheduled production operation after user approval.


## Phase 16 — Safe operational preparation
- [Phase 16 plan](docs/phase-16-safe-plan.md): seven controlled batches; no live collection or activation.
- [Phase 16.1 audit checklist](docs/phase-16-1-audit.md): audit checklist prepared; execution evidence pending.


## Phase 16 progress
- [Phase 16.1 technical audit](docs/phase-16-1-audit.md): closed with limited audit evidence.
- [Phase 16.2 private profile contract](docs/phase-16-2-private-profile-contract.md): synthetic-only contract specification; no real profile data or integration.

- Phase 16.2 validator: `core/private_profile.py`; synthetic contract tests: `tests/test_phase_16_2_profile_contract.py`.


### Phase 16.3 (synthetic isolation)
- `tests/test_phase_16_3_isolation.py`
- `docs/phase-16-3-isolation.md`
- `docs/phase-16-3-test-protocol.md`
