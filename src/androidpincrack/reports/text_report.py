"""Markdown and plain-text report rendering."""

from androidpincrack.reports.json_report import report_data


def render_markdown(results: dict[str, object] | None = None) -> str:
    """Render standard metadata and sanitized result values as Markdown."""
    report = report_data(results)
    lines = ["# AndroidPINCrack Synthetic Lab Report", ""]
    for key, value in report.items():
        if isinstance(value, (dict, list)):
            value = repr(value)
        lines.append(f"- **{key.replace('_', ' ').title()}**: {value}")
    return "\n".join(lines) + "\n"


def render_text(results: dict[str, object] | None = None) -> str:
    """Render a plain-text report without markup."""
    report = report_data(results)
    lines = ["AndroidPINCRACK SYNTHETIC LAB REPORT", ""]
    for key, value in report.items():
        lines.append(f"{key}: {value!r}" if isinstance(value, (dict, list)) else f"{key}: {value}")
    return "\n".join(lines) + "\n"
