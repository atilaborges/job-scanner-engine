# Job Scanner Engine

A modular, privacy-conscious engine for discovering and evaluating publicly accessible job listings.

## Security posture (bootstrap)
- This repository contains generic code only; no candidate profile or personal history.
- No secrets are configured or accessed.
- No live portal scraping is enabled in this bootstrap stage.
- Workflow is manual-only and runs unit tests with synthetic data.
- No report artifacts or job data are uploaded.
- Do not add personal data, tokens, browser cookies, credentials, or real reports here.

## Development
Python 3.11+. Run:
```
python -m unittest discover -s tests -v
```

## Roadmap
1. Security and test-only bootstrap.
2. Connector contract and normalization.
3. Public-source connector validation, respecting terms and access controls.
4. Private profile integration, only after security design and explicit approval.
5. Private result delivery and duplicate tracking.
6. Scheduled production operation after user approval.
