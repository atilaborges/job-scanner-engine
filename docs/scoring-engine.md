# Generic scoring engine

This module provides a profile-neutral scoring primitive. Runtime criteria are
supplied by an external configuration and are not embedded in this public repo.

Each criterion specifies a field, substring, and integer weight. The function
returns a total and lists matched/unmatched criteria for transparency.

This is a prototype primitive, not a complete candidate evaluation system.
No candidate-specific profile, salary, location priorities, employment history,
ranking thresholds, or personal report is stored here.
