"""CLI edge paths and entry-point regression tests."""

import subprocess
import sys
import types

from typer.testing import CliRunner

from androidpincrack import cli
from androidpincrack.cli import app

runner = CliRunner()


def test_interactive_menu_routes_and_invalid_input():
    assert runner.invoke(app, ["interactive"], input="1\n").exit_code == 0
    assert runner.invoke(app, ["interactive"], input="2\n").exit_code == 0
    assert runner.invoke(app, ["interactive"], input="x\n").exit_code != 0


def test_analyzer_validation_errors_are_cli_errors(monkeypatch):
    monkeypatch.setattr(cli.getpass, "getpass", lambda _: "")
    assert runner.invoke(app, ["analyze", "strength"]).exit_code != 0
    assert runner.invoke(app, ["analyze", "entropy"]).exit_code != 0
    monkeypatch.setattr(cli.getpass, "getpass", lambda _: "not-a-pin")
    assert runner.invoke(app, ["analyze", "strength", "--pin"]).exit_code != 0


def test_dashboard_command_and_optional_pdf_report(tmp_path, monkeypatch):
    monkeypatch.setattr("androidpincrack.dashboard.app.run_dashboard", lambda: None)
    assert runner.invoke(app, ["dashboard"]).exit_code == 0

    pdfgen = types.ModuleType("reportlab.pdfgen")

    class Canvas:
        def __init__(self, destination):
            self.destination = destination

        def drawString(self, *args):
            pass

        def showPage(self):
            pass

        def save(self):
            pass

    pdfgen.canvas = types.SimpleNamespace(Canvas=Canvas)
    reportlab = types.ModuleType("reportlab")
    reportlab.__path__ = []
    monkeypatch.setitem(sys.modules, "reportlab", reportlab)
    monkeypatch.setitem(sys.modules, "reportlab.pdfgen", pdfgen)
    target = tmp_path / "education.pdf"
    result = runner.invoke(app, ["report", "generate", "--format", "pdf", "--output", str(target)])
    assert result.exit_code == 0, result.output


def test_quiet_verbose_and_debug_flags():
    quiet = runner.invoke(app, ["--quiet", "lab", "demo"])
    assert quiet.exit_code == 0 and quiet.output == ""
    verbose = runner.invoke(app, ["--verbose", "lab", "demo"])
    assert verbose.exit_code == 0 and cli.logger.level == 10
    debug = runner.invoke(app, ["--debug", "lab", "demo"])
    assert debug.exit_code == 0 and cli.logger.level == 10
    normal = runner.invoke(app, ["lab", "demo"])
    assert normal.exit_code == 0 and cli.logger.level == 20


def test_python_module_entry_point():
    result = subprocess.run(
        [sys.executable, "-m", "androidpincrack", "--version"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert result.stdout.strip() == "2.1.0"
