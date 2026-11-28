# Batch utility modules

Adds profile-neutral ranking, filtering, collection summary metrics and JSON serialization.
All are offline utilities operating on caller-provided records. No candidate-specific
criteria or data are embedded. Filtering supports title, company, location and description
substring matching. Ranking uses an optional nested scoring.score and treats absent scores
as zero. Summary metrics count records, scored records, warnings and score bounds.
JSON serialization rejects non-serializable and non-finite values.
