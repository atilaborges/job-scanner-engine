"""Offline orchestration across parsing, history and reporting stages."""
from core.source_pipeline import process_html_pages
from core.history import ListingHistory
from core.reporting import build_report, export_report


def run_offline_workflow(html_pages, scoring_criteria=None, filters=None,
                         history_path=None, warnings=None, limit=None):
    """Run the offline fixture workflow; never performs network or external writes."""
    pipeline_result = process_html_pages(html_pages, scoring_criteria=scoring_criteria)
    records = pipeline_result["records"]
    collected_warnings = list(pipeline_result["warnings"])
    collected_warnings.extend(list(warnings or []))
    history_results = []
    if history_path is not None:
        history = ListingHistory(history_path)
        for record in records:
            history_results.append(history.record_observation(record))
    report = build_report(records, filters=filters, warnings=collected_warnings,
                          limit=limit)
    return {
        "records": records,
        "warnings": collected_warnings,
        "history": history_results,
        "report": report,
        "json": export_report(report),
    }
