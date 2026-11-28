"""Summary metrics for processed listing collections."""


def summarize_listings(listings, warnings=None):
    if not isinstance(listings, list):
        raise TypeError("listings must be a list")
    if warnings is None:
        warnings = []
    if not isinstance(warnings, list):
        raise TypeError("warnings must be a list")
    scored = sum(1 for item in listings if isinstance(item, dict) and isinstance(item.get("scoring"), dict))
    score_values = [item["scoring"].get("score") for item in listings
                    if isinstance(item, dict) and isinstance(item.get("scoring"), dict)
                    and isinstance(item["scoring"].get("score"), (int, float))]
    return {"total_listings": len(listings), "scored_listings": scored,
            "unscored_listings": len(listings)-scored, "warning_count": len(warnings),
            "highest_score": max(score_values) if score_values else None,
            "lowest_score": min(score_values) if score_values else None}
