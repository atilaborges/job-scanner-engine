# Phase 16.3 — Test protocol

Run from the repository root in Termux:

```bash
git pull
python -m unittest discover -s tests -v
```

Expected result: all tests pass. This batch adds five synthetic isolation checks. If tests fail, stop and send the output before proceeding.
