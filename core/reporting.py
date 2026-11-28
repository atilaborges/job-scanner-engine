"""Profile-neutral ranking/report assembly and export-ready output."""
from core.filtering import filter_listings
from core.ranking import rank_listings
from core.summary import summarize_listings
from core.export_json import export_json


def explain_score(scoring):
    if not isinstance(scoring, dict):
        raise TypeError("scoring must be a dictionary")
    score = scoring.get("score")
    matched = scoring.get("matched", [])
    unmet = scoring.get("unmet", [])
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValueError("score must be numeric")
    if not isinstance(matched, list) or not isinstance(unmet, list):
        raise ValueError("matched and unmet must be lists")
    return {"score": score, "matched_criteria": matched,
            "unmet_criteria": unmet, "explanation_available": True}


def build_report(listings, filters=None, warnings=None, limit=None):
    if not isinstance(listings, list):
        raise TypeError("listings must be a list")
    if limit is not None and (not isinstance(limit, int) or isinstance(limit, bool) or limit < 0):
        raise ValueError("limit must be a non-negative integer or None")
    filtered = filter_listings(listings, filters)
    ranked = rank_listings(filtered)
    report_items = []
    for item in ranked:
        entry = dict(item)
        if isinstance(item.get("scoring"), dict):
            entry["score_explanation"] = explain_score(item["scoring"])
        else:
            entry["score_explanation"] = None
        report_items.append(entry)
    if limit is not None:
        report_items = report_items[:limit]
    return {"results": report_items, "summary": summarize_listings(filtered, warnings),
            "warnings": list(warnings or []), "filters_applied": dict(filters or {}),
            "limited": limit is not None}


def export_report(report, indent=2):
    if not isinstance(report, dict) or not isinstance(report.get("results"), list):
        raise ValueError("report must contain a results list")
    return export_json(report, indent=indent)
