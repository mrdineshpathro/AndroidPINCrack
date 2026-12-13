from typer.testing import CliRunner

from androidpincrack.cli import app

runner = CliRunner()


def test_help_and_version():
    assert runner.invoke(app, ["--help"]).exit_code == 0
    assert runner.invoke(app, ["--version"]).exit_code == 0


def test_commands_available():
    for args in (
        ["doctor", "--json"],
        ["lab", "demo"],
        ["research", "gatekeeper"],
        ["research", "samsung"],
        ["research", "android"],
        ["self-test"],
    ):
        result = runner.invoke(app, list(args))
        assert result.exit_code == 0, result.output


def test_lab_generation(tmp_path):
    result = runner.invoke(app, ["lab", "generate", "--kind", "pin", "--length", "4"])
    assert result.exit_code == 0
    assert "Synthetic pin" in result.output


def test_report_generation(tmp_path):
    target = tmp_path / "out.html"
    result = runner.invoke(app, ["report", "generate", "--format", "html", "--output", str(target)])
    assert result.exit_code == 0 and target.exists()
    assert "synthetic" in target.read_text().lower()
