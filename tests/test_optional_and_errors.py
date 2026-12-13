"""Optional integration and failure-path tests; all fixture values are synthetic."""

import sys
import types

import pytest
from typer.testing import CliRunner

from androidpincrack.cli import app
from androidpincrack.core.policies import AuthPolicy
from androidpincrack.core.simulator import create_fixture, verify_fixture
from androidpincrack.exceptions import ConfigurationError, OptionalDependencyError, ValidationError
from androidpincrack.reports.json_report import render_json
from androidpincrack.reports.pdf_report import render_pdf
from androidpincrack.research import keystore, weaver
from androidpincrack.utils.diagnostics import collect_diagnostics

runner = CliRunner()


def test_policy_all_validation_failures():
    for kwargs in ({"max_attempts": 0}, {"lockout_seconds": 0}, {"minimum_pin_length": 3}):
        with pytest.raises(ValueError):
            AuthPolicy(**kwargs)


def test_fixture_iteration_and_candidate_bounds():
    with pytest.raises(ValueError):
        create_fixture("classroom", iterations=9_999)
    fixture = create_fixture("classroom", iterations=10_000)
    assert not verify_fixture("x" * 257, fixture)


def test_malformed_json_and_unwritable_config(tmp_path):
    from androidpincrack.config import AppConfig, load_config, save_config

    broken = tmp_path / "bad.json"
    broken.write_text("not-json", encoding="utf-8")
    with pytest.raises(ConfigurationError):
        load_config(broken)
    (tmp_path / "a-file").write_text("file", encoding="utf-8")
    with pytest.raises(ConfigurationError):
        save_config(AppConfig(), tmp_path / "a-file" / "config.json")


def test_report_redacts_nested_sensitive_fields_and_empty_results():
    report = render_json({"nested": {"credential_hash": "synthetic-digest", "count": 4}})
    assert "synthetic-digest" not in report
    assert "[REDACTED]" in report
    assert '"results": {}' in render_json()


def test_optional_pdf_missing_dependency(monkeypatch, tmp_path):
    monkeypatch.setitem(sys.modules, "reportlab", None)
    with pytest.raises(OptionalDependencyError):
        render_pdf("synthetic report", str(tmp_path / "report.pdf"))


def test_real_pdf_output_when_extra_installed(tmp_path):
    pytest.importorskip("reportlab")
    target = tmp_path / "generated.pdf"
    render_pdf("Synthetic classroom report", str(target))
    assert target.read_bytes().startswith(b"%PDF-")


def test_optional_pdf_adapter_with_fake_backend(monkeypatch, tmp_path):
    calls = []
    reportlab = types.ModuleType("reportlab")
    pdfgen = types.ModuleType("reportlab.pdfgen")

    class Canvas:
        def drawString(self, x, y, text):
            calls.append((x, y, text))

        def showPage(self):
            calls.append("page")

        def save(self):
            calls.append("saved")

    pdfgen.canvas = types.SimpleNamespace(Canvas=lambda path: Canvas())
    monkeypatch.setitem(sys.modules, "reportlab", reportlab)
    monkeypatch.setitem(sys.modules, "reportlab.pdfgen", pdfgen)
    render_pdf(("synthetic report" + chr(10)) * 60, str(tmp_path / "test.pdf"))
    assert calls[0][2] == "synthetic report"
    assert "page" in calls and calls[-1] == "saved"


def test_optional_gui_missing_dependency(monkeypatch):
    monkeypatch.setitem(sys.modules, "PySide6", None)
    from androidpincrack.gui.app import run_gui

    with pytest.raises(OptionalDependencyError):
        run_gui()


def test_optional_gui_with_stubbed_widgets(monkeypatch):
    widgets = types.ModuleType("PySide6.QtWidgets")

    class FakeApp:
        def __init__(self, args):
            pass

        def exec(self):
            return 0

    class FakeLabel:
        def __init__(self, text):
            self.text = text

    class FakeWindow:
        def setWindowTitle(self, title):
            self.title = title

        def setCentralWidget(self, widget):
            self.widget = widget

        def resize(self, width, height):
            self.size = (width, height)

        def show(self):
            pass

    widgets.QApplication = FakeApp
    widgets.QLabel = FakeLabel
    widgets.QMainWindow = FakeWindow
    package = types.ModuleType("PySide6")
    package.__path__ = []
    monkeypatch.setitem(sys.modules, "PySide6", package)
    monkeypatch.setitem(sys.modules, "PySide6.QtWidgets", widgets)
    from androidpincrack.gui.app import run_gui

    run_gui()


def test_textual_dashboard_entry_without_starting_terminal(monkeypatch):
    from textual.app import App

    from androidpincrack.dashboard.app import run_dashboard

    instances = []
    monkeypatch.setattr(App, "run", lambda self: instances.append(type(self)))
    run_dashboard()
    assert len(instances) == 1
    assert instances[0].__name__ == "ResearchDashboard"


def test_dashboard_policy_simulation_and_search():
    import asyncio

    from androidpincrack.dashboard.app import ResearchDashboard

    async def exercise_dashboard():
        async with ResearchDashboard().run_test() as pilot:
            table = pilot.app.query_one("#research-table")
            assert table.row_count >= 5
            tabs = pilot.app.query_one("TabbedContent")
            tabs.active = "lab"
            await pilot.pause()
            await pilot.click("#simulate")
            await pilot.pause()
            output = pilot.app.query_one("#lab-result").renderable
            assert "locked_out" in str(output)
            tabs.active = "research"
            await pilot.pause()
            await pilot.click("#research-search")
            await pilot.press("g", "a", "t", "e")
            await pilot.pause()
            assert table.row_count >= 1
            await pilot.press("2")
            assert tabs.active == "lab"
            from textual.widgets import Button

            app = pilot.app
            attempts = app.query_one("#attempts")
            simulate = Button.Pressed(app.query_one("#simulate"))
            attempts.value = "not-a-number"
            app.on_button_pressed(simulate)
            assert "whole number" in str(app.query_one("#lab-result").renderable)
            attempts.value = "101"
            app.on_button_pressed(simulate)
            assert "between 0 and 100" in str(app.query_one("#lab-result").renderable)
            app.on_button_pressed(Button.Pressed(app.query_one("#reset-lab")))
            assert "reset" in str(app.query_one("#lab-result").renderable)
            app.action_reset_lab()
            await pilot.pause()
            app.action_show_privacy()
            assert tabs.active == "privacy"
            app.action_show_research()
            assert tabs.active == "research"
            from textual.widgets import Input

            search = app.query_one("#research-search")
            app.on_input_changed(Input.Changed(search, "gate"))
            assert table.row_count >= 1
            app.on_input_changed(Input.Changed(search, "no-match"))
            assert table.row_count == 0
            app.on_input_changed(Input.Changed(attempts, "101"))
            assert table.row_count == 0

    asyncio.run(exercise_dashboard())


def test_tui_flags_and_research_constants():
    assert runner.invoke(app, ["--no-color", "lab", "demo"]).exit_code == 0
    assert keystore.SUMMARY and weaver.SUMMARY
    assert collect_diagnostics()["python"]
    with pytest.raises(ValidationError):
        from androidpincrack.laboratory.validation import reject_external_hash

        reject_external_hash("b" * 64)
