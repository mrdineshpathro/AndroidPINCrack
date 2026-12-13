import json
from pathlib import Path

import pytest

from androidpincrack.config import AppConfig, load_config, save_config
from androidpincrack.exceptions import ConfigurationError
from androidpincrack.reports.html_report import render_html
from androidpincrack.reports.json_report import render_json


def test_config_round_trip_and_private_mode(tmp_path: Path):
    target = tmp_path / "nested" / "config.json"
    cfg = AppConfig(theme="light")
    save_config(cfg, target)
    assert load_config(target) == cfg
    assert not list(target.parent.glob("*.tmp"))


def test_malformed_config_rejected(tmp_path: Path):
    path = tmp_path / "bad.json"
    path.write_text('{"unknown": true}')
    with pytest.raises(ConfigurationError):
        load_config(path)


def test_reports_have_scope_and_no_plaintext():
    report = render_json({"scope": "synthetic", "token": "should-not-be-reported"})
    data = json.loads(report)
    assert data["scope"] == "Synthetic educational assessment only"
    assert data["schema_version"] == "1.0"
    assert data["results"]["token"] == "[REDACTED]"
    assert "should-not-be-reported" not in report
    assert "disclaimer" in report


def test_html_escapes_input():
    assert "<script>" not in render_html({"note": "<script>alert(1)</script>"})
