"""Typer CLI for safe, synthetic-only Android authentication education."""

from __future__ import annotations

import getpass
import json
import logging
import secrets
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from androidpincrack import __version__
from androidpincrack.constants import AUTHOR, DISCLAIMER
from androidpincrack.core.entropy import estimate_entropy
from androidpincrack.core.policies import AuthPolicy
from androidpincrack.core.simulator import create_fixture, run_policy_demo
from androidpincrack.core.strength import analyze_strength
from androidpincrack.reports.csv_report import render_csv
from androidpincrack.reports.html_report import render_html
from androidpincrack.reports.json_report import render_json
from androidpincrack.reports.text_report import render_markdown, render_text
from androidpincrack.research.android import get_notes
from androidpincrack.research.gatekeeper import SUMMARY as GATEKEEPER_SUMMARY
from androidpincrack.research.samsung import SUMMARY as SAMSUNG_SUMMARY
from androidpincrack.utils.diagnostics import collect_diagnostics
from androidpincrack.utils.logger import configure_logger

console = Console()
logger = configure_logger()
BANNER = r""" _   _                 _           ____ ___ _   _
| | | | __ _ _ __   __| | ___ _ __|  _ \_ _| \ | |
| |_| |/ _` | '_ \ / _` |/ _ \ '__| |_) | ||  \| |
|  _  | (_| | | | | (_| |  __/ |  |  __/| || |\  |
|_| |_|\__,_|_| |_|\__,_|\___|_|  |_|  |___|_| \_|
"""
app = typer.Typer(
    help="Offline Android authentication research and synthetic security labs.",
    no_args_is_help=True,
)
lab_app = typer.Typer(
    help="Isolated synthetic laboratory; no device hashes or credential recovery.",
    no_args_is_help=True,
)
analyze_app = typer.Typer(
    help="Assess values locally without storing or transmitting them.", no_args_is_help=True
)
research_app = typer.Typer(
    help="High-level Android authentication architecture notes.", no_args_is_help=True
)
report_app = typer.Typer(
    help="Generate reports from synthetic educational results.", no_args_is_help=True
)
app.add_typer(lab_app, name="lab")
app.add_typer(analyze_app, name="analyze")
app.add_typer(research_app, name="research")
app.add_typer(report_app, name="report")


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        False, "--version", help="Show application version.", is_eager=True
    ),
    no_color: bool = typer.Option(False, "--no-color", help="Disable terminal colors."),
    quiet: bool = typer.Option(False, "--quiet", help="Reduce non-essential output."),
    verbose: bool = typer.Option(False, "--verbose", help="Enable verbose diagnostics."),
    debug: bool = typer.Option(False, "--debug", help="Enable debug logging."),
) -> None:
    """AndroidPINCrack — educational framework, synthetic fixtures only."""
    if version:
        console.print(__version__)
        raise typer.Exit()
    ctx.ensure_object(dict)
    ctx.obj.update(no_color=no_color, quiet=quiet, verbose=verbose, debug=debug)
    console.quiet = quiet
    logger.setLevel(logging.DEBUG if verbose or debug else logging.INFO)
    if verbose or debug:
        logger.debug("Diagnostic verbosity enabled; sensitive input is never logged.")
    if no_color:
        console.no_color = True


@app.command()
def doctor(
    json_output: bool = typer.Option(False, "--json", help="Emit machine-readable JSON."),
) -> None:
    """Inspect runtime and host capabilities without probing GPUs."""
    data = collect_diagnostics()
    if json_output:
        typer.echo(json.dumps(data, indent=2))
    else:
        table = Table(title="System diagnostics")
        table.add_column("Check")
        table.add_column("Value")
        for key, value in data.items():
            table.add_row(key, json.dumps(value) if isinstance(value, (dict, list)) else str(value))
        console.print(table)


@app.command()
def interactive() -> None:
    """Show a simple interactive learning menu."""
    console.print(BANNER, style="bold cyan")
    console.print(
        Panel(
            f"AndroidPINCrack {__version__}\nBy {AUTHOR}\n{DISCLAIMER}", title="Research framework"
        )
    )
    console.print("1. Android research overview\n2. Policy simulation\n3. Exit")
    choice = typer.prompt("Select", default="3")
    if choice == "1":
        _print_notes(get_notes())
    elif choice == "2":
        _print_json(run_policy_demo())
    elif choice != "3":
        raise typer.BadParameter("Choose 1, 2, or 3")


@lab_app.command("demo")
def lab_demo(
    attempts: int = typer.Option(7, min=0, max=100), threshold: int = typer.Option(5, min=1, max=20)
) -> None:
    """Run a bounded failed-login policy simulation."""
    result = run_policy_demo(failures=attempts, policy=AuthPolicy(max_attempts=threshold))
    _print_json(result)


@lab_app.command("generate")
def lab_generate(
    kind: str = typer.Option("pin", help="Synthetic fixture kind: pin or password."),
    length: int = typer.Option(6, min=4, max=32),
) -> None:
    """Generate and display an application-created synthetic sample and its fixture metadata."""
    if kind not in {"pin", "password"}:
        raise typer.BadParameter("kind must be pin or password")
    if kind == "pin" and length > 16:
        raise typer.BadParameter("synthetic PIN length must be 4..16")
    alphabet = (
        "0123456789"
        if kind == "pin"
        else "abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789!@#"
    )
    secret = "".join(secrets.choice(alphabet) for _ in range(length))
    fixture = create_fixture(secret)
    console.print(
        Panel(
            f"Synthetic {kind}: [bold]{secret}[/bold]\nSalt: {fixture.salt_hex}\nDigest: {fixture.digest_hex}\nIterations: {fixture.iterations}\n\nGenerated only for this local teaching exercise; do not use as a real credential.",
            title="Lab fixture",
        )
    )


@lab_app.command("reset")
def lab_reset() -> None:
    """Reset volatile state; lab data is not persisted by default."""
    console.print("Lab reset complete. This release keeps no persistent lab state.")


@analyze_app.command("strength")
def analyze_strength_command(
    pin: bool = typer.Option(False, "--pin", help="Treat input as a numeric PIN."),
    min_length: int | None = typer.Option(None, min=1, max=256),
) -> None:
    """Assess a credential entered via hidden local prompt; never logged."""
    secret = getpass.getpass("Synthetic/test value (input hidden; not stored): ")
    try:
        result = analyze_strength(secret, is_pin=pin, min_length=min_length)
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from exc
    finally:
        del secret
    _print_json(result.to_dict())


@analyze_app.command("entropy")
def analyze_entropy_command(
    pin: bool = typer.Option(False, "--pin", help="Use a numeric PIN alphabet."),
) -> None:
    """Estimate idealized entropy locally; never predicts compromise time."""
    secret = getpass.getpass("Synthetic/test value (input hidden; not stored): ")
    try:
        estimate = estimate_entropy(secret, alphabet_size=10 if pin else None)
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from exc
    finally:
        del secret
    _print_json(
        {
            "entropy_bits_estimate": estimate.bits,
            "alphabet_size_estimate": estimate.alphabet_size,
            "length": estimate.length,
            "interpretation": estimate.method,
        }
    )


@research_app.command("android")
def research_android() -> None:
    _print_notes(get_notes())


@research_app.command("samsung")
def research_samsung() -> None:
    console.print(SAMSUNG_SUMMARY)


@research_app.command("gatekeeper")
def research_gatekeeper() -> None:
    console.print(GATEKEEPER_SUMMARY)


@report_app.command("generate")
def report_generate(
    format: str = typer.Option("json", help="json, csv, markdown, html, txt, or pdf"),
    output: Path | None = typer.Option(None, "--output"),  # noqa: B008
) -> None:
    """Export a generic educational report; plaintext credential fields are never included."""
    results: dict[str, object] = {
        "scope": "synthetic-only",
        "result": "No real device assessed",
    }
    extension = {"markdown": "md", "md": "md"}.get(format, format)
    target = output or Path(f"androidpincrack-report.{extension}")
    if format == "json":
        content = render_json(results)
    elif format == "csv":
        content = render_csv(results)
    elif format == "html":
        content = render_html(results)
    elif format in {"markdown", "md"}:
        content = render_markdown(results)
    elif format == "txt":
        content = render_text(results)
    elif format == "pdf":
        from androidpincrack.reports.pdf_report import render_pdf

        render_pdf(render_text(results), str(target))
        console.print(f"Wrote {target}")
        return
    else:
        raise typer.BadParameter("unsupported format")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    console.print(f"Wrote {target}")


@app.command()
def dashboard() -> None:
    """Launch optional Textual TUI."""
    try:
        from androidpincrack.dashboard.app import run_dashboard

        run_dashboard()
    except ImportError as exc:
        raise typer.BadParameter("Install androidpincrack[dashboard] to use the dashboard") from exc


@app.command("self-test")
def self_test() -> None:
    """Run quick offline safety and fixture sanity checks."""
    fx = create_fixture("synthetic-demo")
    from androidpincrack.core.simulator import verify_fixture

    if not (verify_fixture("synthetic-demo", fx) and not verify_fixture("wrong", fx)):
        raise RuntimeError("Synthetic fixture verification self-test failed")
    if run_policy_demo(failures=5)["locked_out"] is not True:
        raise RuntimeError("Policy simulation self-test failed")
    if analyze_strength("abc123XYZ!!!").length != 12:
        raise RuntimeError("Strength analysis self-test failed")
    console.print("Self-test passed (synthetic fixture, policy and strength checks).")


def _print_json(data: object) -> None:
    console.print_json(json.dumps(data, ensure_ascii=False))


def _print_notes(notes: dict[str, str]) -> None:
    for title, body in notes.items():
        console.print(Panel(body, title=title.replace("_", " ").title()))


if __name__ == "__main__":
    app()
