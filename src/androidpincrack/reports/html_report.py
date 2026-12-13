"""Escaped standalone HTML report."""

from html import escape

from androidpincrack.reports.json_report import report_data


def render_html(results: dict[str, object] | None = None) -> str:
    report = report_data(results)
    rows = "".join(
        f"<tr><th>{escape(str(k))}</th><td>{escape(str(v))}</td></tr>" for k, v in report.items()
    )
    return (
        "<!doctype html><meta charset='utf-8'><title>AndroidPINCrack education report</title><h1>Synthetic lab report</h1><table>"
        + rows
        + "</table>"
    )
