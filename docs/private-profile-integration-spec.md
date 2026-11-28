# Private profile integration — specification

## Purpose
Apply candidate-specific criteria without disclosing them in the public codebase.

## Separation
- Public engine: generic logic and neutral tests.
- Private configuration: candidate preferences and scoring weights in an approved private store.
- Private output: ranked listings, explanations and report history.

## Runtime contract
The private layer supplies a validated criteria list to the generic scoring API. Criteria must be loaded at runtime and must not be copied into public fixtures, documentation, logs, commits, or public workflow artifacts.

## Criteria categories (generic schema)
- field: listing field name
- contains: string matching value
- weight: integer
No candidate-specific values are specified in this public document.

## Security requirements
- No secrets or profile values in public repo.
- Restrict access to private configuration.
- Avoid logs containing profile criteria or match explanations.
- Test using synthetic profile criteria only.
- Validate private outputs before delivery.
- Review source data handling and retention.

## Status
Specification only. No private profile store or integration has been implemented.
