"""JSON report generation."""

import json
import uuid
from datetime import datetime, timezone

from androidpincrack import __version__
from androidpincrack.constants import DISCLAIMER

REPORT_SCHEMA_VERSION = "1.0"
_SENSITIVE_TERMS = (
    "password",
    "passcode",
    "pin",
    "secret",
    "credential",
    "plaintext",
    "hash",
    "digest",
    "token",
)


def _redact(value: object) -> object:
    """Recursively redact report values under credential-like field names."""
    if isinstance(value, dict):
        safe: dict[str, object] = {}
        for key, item in value.items():
            label = str(key)
            safe[label] = (
                "[REDACTED]"
                if any(term in label.lower() for term in _SENSITIVE_TERMS)
                else _redact(item)
            )
        return safe
    if isinstance(value, (list, tuple)):
        return [_redact(item) for item in value]
    return value


def report_data(results: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "report_id": str(uuid.uuid4()),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "application_version": __version__,
        "schema_version": REPORT_SCHEMA_VERSION,
        "scope": "Synthetic educational assessment only",
        "results": _redact(results or {}),
        "findings": [],
        "risk_severity": "informational",
        "methodology": "Local mathematical estimates and bounded synthetic simulation.",
        "limitations": "Not an assessment of an Android device; entropy is an idealized estimate.",
        "recommendations": [
            "Use unique, long credentials and enable supported device protections."
        ],
        "disclaimer": DISCLAIMER,
    }


def render_json(results: dict[str, object] | None = None) -> str:
    return json.dumps(report_data(results), indent=2, ensure_ascii=False)
