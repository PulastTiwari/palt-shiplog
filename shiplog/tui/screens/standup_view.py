"""Standup view screen for the TUI."""

from textual.app import ComposeResult
from textual.binding import Binding
from textual.screen import Screen
from textual.widgets import Footer, Header, Static

from shiplog.services.standup_service import StandupService


class StandupViewScreen(Screen[None]):
    """Screen for displaying a standup report."""

    BINDINGS = [
        Binding("q", "dismiss", "Back"),
        Binding("escape", "dismiss", "Back"),
    ]

    DEFAULT_CSS = """
    StandupViewScreen {
        layout: vertical;
    }

    #standup-content {
        padding: 1 2;
        overflow-y: auto;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("", id="standup-content")
        yield Footer()

    def on_mount(self) -> None:
        """Generate and display the standup."""
        service = StandupService()
        report = service.generate()
        markdown_text = service.render_markdown(report)
        self.query_one("#standup-content", Static).update(markdown_text)

    async def action_dismiss(self, result: None = None) -> None:
        """Go back to the dashboard."""
        _ = result
        self.app.pop_screen()
