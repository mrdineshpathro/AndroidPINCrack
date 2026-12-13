"""CSV report serialization with automatic redaction and report metadata."""

import csv
import io

from androidpincrack.reports.json_report import report_data


def render_csv(results: dict[str, object] | None = None) -> str:
    """Render a two-column export including common report metadata."""
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow(("metric", "value"))
    for key, value in report_data(results).items():
        writer.writerow((key, value if not isinstance(value, (dict, list)) else repr(value)))
    return out.getvalue()
