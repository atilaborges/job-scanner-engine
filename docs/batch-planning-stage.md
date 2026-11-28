# Bounded search batch planning

Adds a batch planner that constructs search URLs from a list of terms and a
page count. It performs no network requests.

Safety bounds:
- Up to 20 terms per batch.
- Up to 10 pages per term.
- Empty terms and invalid page limits are rejected.

This is planning only; no live collection, candidate-profile access, scheduling,
or report generation is enabled.
