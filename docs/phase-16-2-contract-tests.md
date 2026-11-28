# Phase 16.2 — Synthetic contract validation

The generic validator and loader accept only JSON configuration with an explicit schema version and known fields. They reject unexpected keys, invalid types, oversized input, excessive nesting, and non-finite numbers. Error messages are designed not to echo configuration values.

Tests use synthetic data only. This implementation does not create, read, or store any real candidate profile, secret, external connection, collection schedule, or report.

