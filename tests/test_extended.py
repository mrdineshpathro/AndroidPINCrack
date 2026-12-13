"""Additional regression tests use generated or plainly synthetic values only."""

import csv
import io

import pytest
from typer.testing import CliRunner

from androidpincrack import cli
from androidpincrack.cli import app
from androidpincrack.config import AppConfig, load_config
from androidpincrack.core.entropy import estimate_entropy
from androidpincrack.core.strength import analyze_strength
from androidpincrack.laboratory.fixtures import synthetic_fixture
from androidpincrack.laboratory.scenarios import SCENARIOS
from androidpincrack.laboratory.validation import reject_external_hash, validate_synthetic_secret
from androidpincrack.reports.csv_report import render_csv
from androidpincrack.reports.json_report import report_data
from androidpincrack.reports.text_report import render_markdown, render_text
from androidpincrack.utils.diagnostics import collect_diagnostics
from androidpincrack.utils.logger import configure_logger

runner = CliRunner()


def test_invalid_config_values_and_missing_config(tmp_path):
    assert load_config(tmp_path / "absent.json") == AppConfig()
    with pytest.raises(ValueError):
        AppConfig(theme="ultraviolet")
    with pytest.raises(ValueError):
        AppConfig(max_lab_attempts=0)


def test_entropy_input_validation():
    with pytest.raises(ValueError):
        estimate_entropy("")
    with pytest.raises(ValueError):
        estimate_entropy("demo", alphabet_size=257)


def test_strength_repeated_sequence_and_improvement():
    result = analyze_strength("123456")
    assert result.risk == "HIGH"
    assert any("sequence" in item for item in result.findings)
    assert result.recommendations
    assert analyze_strength("A very long synthetic example! 9").character_classes == 4


def test_fixture_input_and_external_hash_validation():
    fixture = synthetic_fixture("classroom sample")
    assert len(fixture.salt_hex) == 32
    with pytest.raises(ValueError):
        validate_synthetic_secret("")
    with pytest.raises(ValueError):
        validate_synthetic_secret("z" * 257)
    reject_external_hash("not a device hash")


def test_all_report_renderers_redact_sensitive_fields():
    results = {"password": "not-for-output", "count": 2}
    assert "not-for-output" not in render_csv(results)
    assert "[REDACTED]" in render_csv(results)
    assert "not-for-output" not in render_markdown(results)
    assert "not-for-output" not in render_text(results)
    assert report_data(results)["results"]["password"] == "[REDACTED]"
    rows = list(csv.reader(io.StringIO(render_csv(results))))
    assert rows[0] == ["metric", "value"]
    assert any(row[0] == "report_id" for row in rows)


def test_diagnostics_and_logger_are_local():
    report = collect_diagnostics()
    assert report["python"]
    assert "gpu" in report
    assert configure_logger() is configure_logger()


def test_cli_analysis_uses_hidden_local_prompt(monkeypatch):
    monkeypatch.setattr(cli.getpass, "getpass", lambda _: "123456")
    result = runner.invoke(app, ["analyze", "strength", "--pin"])
    assert result.exit_code == 0, result.output
    assert "123456" not in result.output
    assert "HIGH" in result.output
    entropy = runner.invoke(app, ["analyze", "entropy", "--pin"])
    assert entropy.exit_code == 0 and "19.93" in entropy.output


def test_cli_interactive_reset_research_and_report_formats(tmp_path):
    assert runner.invoke(app, ["lab", "reset"]).exit_code == 0
    assert runner.invoke(app, ["interactive"], input="3\n").exit_code == 0
    for output_format in ("csv", "txt", "markdown", "json", "html"):
        output = tmp_path / f"report.{output_format}"
        result = runner.invoke(
            app,
            ["report", "generate", "--format", output_format, "--output", str(output)],
        )
        assert result.exit_code == 0, result.output
        assert output.is_file() and output.stat().st_size > 0
    assert runner.invoke(app, ["research", "android"]).exit_code == 0
    assert runner.invoke(app, ["doctor"]).exit_code == 0


def test_cli_rejects_unsupported_and_overlong_pin(tmp_path):
    result = runner.invoke(
        app,
        ["report", "generate", "--format", "xml", "--output", str(tmp_path / "x")],
    )
    assert result.exit_code != 0
    result = runner.invoke(app, ["lab", "generate", "--kind", "pin", "--length", "17"])
    assert result.exit_code != 0


def test_guided_scenario_catalog_is_synthetic():
    assert set(SCENARIOS) == {"salt", "policy", "storage", "entropy"}
    assert all(text.strip() for text in SCENARIOS.values())
    assert "synthetic" in SCENARIOS["storage"].lower()
    assert "candidate" in SCENARIOS["policy"].lower()
