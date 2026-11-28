# Phase 16 — Safe operational preparation

Status: planning; collector remains disabled.

## Safety principles
- Public repository contains generic code only.
- No candidate profile, secrets, tokens, reports, or real job data in public files or tests.
- No network collection or source adapter activation during Phase 16.
- No paid service, scheduled job, external write, or billing activation.
- Use synthetic data and local Termux testing.
- Each batch is reviewed and user-confirmed before moving to the next.

## Batches
### 16.1 — Technical audit and readiness inventory
Review module boundaries, public/private separation, tests, dependencies, repository hygiene, and known gaps. Produce a findings register; no code activation.

### 16.2 — Private profile design and configuration contract
Define storage and loading contracts with synthetic-only tests. No real profile data stored or connected.

### 16.3 — Private configuration validation and isolation
Test validation, malformed inputs, access boundaries, and error handling using synthetic criteria. No secret storage provider connected.

### 16.4 — Source approval and acquisition method
Review sources and permitted mechanisms, terms, robots/access rules, and approved manual/API/feed options. No scraping or live request.

### 16.5 — Local simulated operation
Run full processing on synthetic sanitized sample data and test lifecycle, dedupe, history, failure handling, and data-quality warnings.

### 16.6 — Private delivery design
Define report formatting, output location, retention, access, and redaction. Test only synthetic outputs; no messaging integration.

### 16.7 — Final readiness review
Review evidence, risks, limitations, stop conditions, and remaining gates. Produce a readiness report; do not activate collection.

## Completion criterion
Phase 16 is complete only when all seven batches have documented evidence and approval. Completion means pre-production readiness review, not live collection approval.
