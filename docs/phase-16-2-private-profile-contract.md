# Phase 16.2 — Private profile contract (design only)

Status: contract specification; no real candidate profile data, secrets, or integrations.

## Purpose
Define a generic, private profile configuration contract for later local testing and integration. This document and all example files are synthetic.

## Proposed data shape
A private profile configuration may contain:
- schema_version: explicit version string
- profile_label: user-defined alias, not a legal name
- locations: prioritized location strings
- role_keywords: desired job-title terms
- exclude_keywords: terms to reject
- criteria: optional, bounded scoring criteria
- constraints: optional commute, vehicle, compensation or other criteria
- output_preferences: private delivery format preferences

## Isolation and privacy requirements
- Profile configuration must be stored outside the public repository.
- Never commit real values, backups, exports, screenshots or generated reports.
- Tests use synthetic values only.
- Do not put sensitive profile contents into logs or error messages.
- Loader interface should accept an explicit path and fail closed if absent or invalid.
- Reject unexpected keys, malformed structures, invalid types, oversized files and non-finite numeric values.
- Do not read from environment variables or external secret stores in this stage.
- Do not implement collection, scheduling, or delivery.

## Synthetic fixture
Use only the following harmless example for test design:
{
  "schema_version": "1",
  "profile_label": "synthetic-test",
  "locations": ["Example City"],
  "role_keywords": ["Example Role"],
  "exclude_keywords": ["Example Exclusion"],
  "criteria": {},
  "constraints": {},
  "output_preferences": {"format": "json"}
}

## Acceptance tests for batch 16.2
- Contract example is valid.
- Missing schema_version is rejected.
- Unknown keys are rejected.
- Invalid field types are rejected.
- Non-list keyword/location fields are rejected.
- Empty and oversized configuration are rejected.
- Non-finite scoring values are rejected.
- Error messages do not echo the supplied profile contents.
- No real profile configuration is committed or used.

## Scope boundary
This batch defines the contract and validates synthetic fixtures. Private local configuration implementation and actual profile integration are deferred until the user explicitly approves them.
