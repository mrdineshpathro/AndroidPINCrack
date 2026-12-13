"""Lazy optional Textual dashboard entry point."""


def run_dashboard() -> None:
    """Run an optional, lightweight Textual landing screen."""
    from textual.app import App, ComposeResult
    from textual.widgets import Footer, Header, Static

    class ResearchDashboard(App[None]):
        TITLE = "AndroidPINCrack · Synthetic Research"
        BINDINGS = [("q", "quit", "Quit")]

        def compose(self) -> ComposeResult:
            yield Header()
            yield Static(
                "Offline education dashboard\nSynthetic-only lab · No device credential recovery\nUse CLI commands for research, analysis, reports and diagnostics."
            )
            yield Footer()

    ResearchDashboard().run()
