# Offline structured HTML parser stage

Parser functions read local HTML strings only, no network access.
The synthetic fixture now uses semantic class names (job-card, company, location,
description) to demonstrate extraction of structured listing fields. These
selectors are a generic fixture contract, not verified selectors for the live
Navega Mais Empregos website.

Live retrieval and source-specific selector mapping remain disabled pending
source policy/access review and fixture capture from permitted material.
