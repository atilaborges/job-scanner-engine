# Navega Mais Empregos — source access review

Review date: 2026-11-28

## Public observations
- Public opportunity search pages were observable through the browser and search index.
- User supplied screenshots demonstrating query entry, result pagination, job detail view, and sharing URL.
- Observed search query format: `/oportunidades?termo=<term>&bairro=&page=<n>`.
- Observed job-detail route format: `/oportunidade/<slug>-<identifier>`.

## Permission and policy status
- This review did not establish explicit permission for automated collection.
- robots.txt could not be verified during this review.
- No verified automated collection terms or rate limits were identified.
- Public accessibility is not treated as permission for scraping.

## Decision
Live requests and automated collection remain disabled.
The next evidence-gathering step should be a manual capture of a small HTML sample using a browser, if permitted by the site, with personal information removed and only job listing content retained. Alternatively, request permission from the platform.

## Privacy
Do not include candidate-profile data, rankings, personal reports, cookies, account credentials, or candidate data in this public repository.

## Reassessment conditions
A source-specific live adapter may be considered only after source rules/permission and a conservative rate limit are established. No bypassing login, CAPTCHA, access restrictions, or anti-bot protections.

## User-provided page inspection
- User-provided screenshots show a public vacancy detail page and its footer area.
- Detail-page text visibly includes schedule, contract-model section, workplace, modality, publication date, and expiration date.
- The screenshots are used only as structural observations; no screenshot or candidate-related information is committed.
- These observations do not establish permission for automated fetching or selectors for the site's DOM.
