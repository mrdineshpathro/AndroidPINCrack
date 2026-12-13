"""Optional Textual research and synthetic-policy dashboard."""

from __future__ import annotations

import json

from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, DataTable, Footer, Header, Input, Static, TabbedContent, TabPane

from androidpincrack.core.simulator import run_policy_demo
from androidpincrack.research.android import get_notes


class ResearchDashboard(App[None]):
    """Small accessible dashboard for curated notes and bounded lab activity."""

    TITLE = "AndroidPINCrack · Synthetic Research"
    CSS = """
    Screen { layout: vertical; }
    #research-search, #attempts { margin: 1 2; }
    #research-table { height: 1fr; margin: 0 2; }
    #lab-panel, #privacy-panel { padding: 1 2; }
    #lab-result { margin-top: 1; min-height: 4; }
    """
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("1", "show_research", "Research"),
        ("2", "show_lab", "Policy lab"),
        ("3", "show_privacy", "Privacy"),
        ("r", "reset_lab", "Reset"),
    ]

    def compose(self) -> ComposeResult:
        """Build dashboard tabs; no secrets or lab history are persisted."""
        yield Header()
        with TabbedContent(initial="research"):
            with TabPane("Research library", id="research"):
                yield Input(placeholder="Filter topics…", id="research-search")
                yield DataTable(id="research-table", cursor_type="row")
            with TabPane("Policy lab", id="lab"):
                with Vertical(id="lab-panel"):
                    yield Static(
                        "Simulate a stated number of failed attempts against a fixed threshold. "
                        "No candidate credentials are generated or tested."
                    )
                    yield Input(
                        value="5", placeholder="Declared failed attempts (0–100)", id="attempts"
                    )
                    yield Button("Run bounded simulation", variant="primary", id="simulate")
                    yield Button("Reset simulation", id="reset-lab")
                    yield Static("No simulation run yet.", id="lab-result")
            with TabPane("Privacy & scope", id="privacy"):
                yield Static(
                    "Offline-first educational tool. Generated synthetic fixtures only.\n\n"
                    "No device access, extracted credential formats, guessing, or telemetry.\n"
                    "Python does not guarantee secure memory zeroization.",
                    id="privacy-panel",
                )
        yield Footer()

    def on_mount(self) -> None:
        """Populate searchable platform concept notes."""
        self._populate_research("")

    def _populate_research(self, query: str) -> None:
        table = self.query_one("#research-table", DataTable)
        table.clear(columns=True)
        table.add_columns("Topic", "Overview")
        normalized = query.strip().casefold()
        for topic, overview in get_notes().items():
            if (
                normalized
                and normalized not in topic.casefold()
                and normalized not in overview.casefold()
            ):
                continue
            table.add_row(topic.replace("_", " ").title(), overview)

    def on_input_changed(self, event: Input.Changed) -> None:
        """Filter research notes without retaining the search term."""
        if event.input.id == "research-search":
            self._populate_research(event.value)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Run only the requested bounded failed-attempt simulation."""
        if event.button.id == "reset-lab":
            self.query_one("#attempts", Input).value = "5"
            self.query_one("#lab-result", Static).update("Simulation reset; no state was saved.")
        elif event.button.id == "simulate":
            raw_attempts = self.query_one("#attempts", Input).value.strip()
            try:
                attempts = int(raw_attempts)
            except ValueError:
                self.query_one("#lab-result", Static).update("Enter a whole number from 0 to 100.")
                return
            if not 0 <= attempts <= 100:
                self.query_one("#lab-result", Static).update("Attempts must be between 0 and 100.")
                return
            result = run_policy_demo(failures=attempts)
            self.query_one("#lab-result", Static).update(json.dumps(result, indent=2))

    def action_show_research(self) -> None:
        """Focus the research tab."""
        self.query_one(TabbedContent).active = "research"

    def action_show_lab(self) -> None:
        """Focus the policy lab tab."""
        self.query_one(TabbedContent).active = "lab"

    def action_show_privacy(self) -> None:
        """Focus the privacy tab."""
        self.query_one(TabbedContent).active = "privacy"

    def action_reset_lab(self) -> None:
        """Reset lab controls via keyboard shortcut."""
        self.query_one("#reset-lab", Button).press()


def run_dashboard() -> None:
    """Launch the optional interactive terminal dashboard."""
    ResearchDashboard().run()
