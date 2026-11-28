# Security boundaries and bootstrap status

- **Public engine:** generic source-independent code, tests, and documentation.
- **Private data:** candidate profile, preferences, history, and reports must remain in a separate private store.
- **Secrets:** none configured; no secret-reading code in bootstrap.
- **Workflows:** manual-only, read-only permissions, tests only.
- **Outputs:** no artifacts, no persistent report data.
- **Collector:** not implemented or enabled in this bootstrap.

Public code that later receives secrets could still expose them if compromised or unsafe. A secret store alone is not a security guarantee. Before profile integration, review the code, restrict token scope, prevent output/log leakage, and explicitly approve the design.

Production gates: security review, dummy-data test, output privacy validation, access/terms review for sources, and explicit owner approval.
