# Phase 14 — Consolidation and operational preparation

Status: consolidated planning baseline (2026-11-28). This phase does not activate live collection.

## Objective
Consolidate the offline engine, identify operational gaps, and define safe ingestion, private criteria, storage, and source governance.

## Baseline
- Offline parsing, normalization, validation, deduplication, optional scoring, ranking, filtering, summary and JSON export modules exist.
- Test suite was reported passing by the project owner after the accent-insensitive filtering correction (36 tests).
- Navega URL shape is observational only. Automated fetching is not authorized or implemented.
- Public repo must remain profile-neutral.

## Decisions
1. Keep public engine generic and candidate-neutral.
2. Do not add candidate profiles, preferences, salaries, work history, reports, credentials, cookies or real listing data to this repository.
3. Keep network collection disabled until a source-specific permission/access review, limits, and explicit approval.
4. Prefer user-approved feeds/APIs, permitted manual capture, or other explicitly permitted ingestion paths.
5. Design private profile configuration and result storage outside this repository.
6. No paid services, billing activation, scheduled workflows, or persistent external writes without explicit approval.

## Proposed pipeline
Ingestion (approved/manual/local) -> parsing -> normalization -> validation -> deduplication -> private runtime scoring -> ranking -> filters -> summary -> private output.

## Phase 14 deliverables
- Consolidated architecture and data-flow specification.
- Privacy and private-profile integration specification.
- Ingestion/source governance and operating procedure.
- Gap register and readiness gates.

## Remaining gaps
- No approved live source connector.
- Parser selectors not validated against real HTML.
- No private profile storage or configuration implementation.
- No private report delivery, persistence, or duplicate-history store.
- No production schedule or collector.
- No source-specific permission/robots/rate-limit evidence.

## Exit gates
The phase is considered planning-consolidated; production readiness is not achieved. Each production gate must be separately reviewed and approved.
