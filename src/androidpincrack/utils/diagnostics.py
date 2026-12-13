"""Informational, non-invasive local diagnostics."""

import importlib.util
import os
import platform
import sys
from pathlib import Path


def collect_diagnostics() -> dict[str, object]:
    """Return available host/runtime details; no GPU attack capability is provided."""
    try:
        import os as _os

        cpu_count = _os.cpu_count()
    except Exception:
        cpu_count = None
    try:
        import psutil  # type: ignore[import-untyped]  # optional

        memory = psutil.virtual_memory().available
    except (ImportError, Exception):
        memory = None
    return {
        "os": platform.platform(),
        "python": sys.version.split()[0],
        "architecture": platform.machine(),
        "cpu_count": cpu_count,
        "available_memory_bytes": memory,
        "terminal": {"isatty": sys.stdout.isatty(), "color": bool(os.environ.get("TERM"))},
        "virtual_environment": sys.prefix != sys.base_prefix,
        "optional_dependencies": {
            name: importlib.util.find_spec(name) is not None
            for name in ("rich", "textual", "PySide6", "reportlab", "psutil")
        },
        "config_exists": (Path.home() / ".config/androidpincrack/config.json").exists(),
        "permissions": {
            "cwd_writable": os.access(Path.cwd(), os.W_OK),
            "home_writable": os.access(Path.home(), os.W_OK),
        },
        "gpu": "Not queried; hardware acceleration for credential attacks is out of scope.",
    }
