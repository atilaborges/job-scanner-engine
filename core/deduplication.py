"""Basic duplicate elimination."""


def deduplicate(listings: list[dict]) -> list[dict]:
    seen = set()
    result = []
    for listing in listings:
        key = listing.get("url") or (listing.get("source_id"), listing.get("source_job_id"))
        if key in seen:
            continue
        seen.add(key)
        result.append(listing)
    return result
