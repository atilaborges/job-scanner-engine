# Operational protocol — pre-production

## Allowed while collector is disabled
- Offline tests using synthetic data.
- Manual capture only when source policies permit.
- Review and normalization of locally supplied listing data.
- Generic engine improvements and documentation.

## Collection approval checklist
Before a source is activated:
1. Identify source owner and terms/policy.
2. Verify permission or a clearly permitted collection mechanism.
3. Review robots/access restrictions and relevant rate limits.
4. Avoid login-only, CAPTCHA, anti-bot, or restricted endpoints and bypasses.
5. Define conservative request cadence, scope, and stop conditions.
6. Keep source-specific secrets and candidate data private.
7. Test on a small permitted sample and assess data quality.
8. Obtain explicit owner approval before activation.

## Run protocol (manual/offline)
- Provide a permitted HTML/text/JSON sample with session and personal information removed.
- Process it locally/offline through the pipeline.
- Review warnings and duplicates.
- Score only with private runtime criteria.
- Review results privately; do not commit them.

## Stop conditions
Stop if access rules are unclear, the source changes its access policy, access controls are encountered, unexpected traffic or errors occur, or the collection exceeds its approved scope.

## Status
No live collector is enabled. No production schedule is approved.
