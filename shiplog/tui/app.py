"""Shiplog TUI application."""

from textual.app import App

from shiplog.tui.screens.dashboard import DashboardScreen


class ShiplogApp(App[None]):
    """The main Shiplog TUI application."""

    TITLE = "Shiplog"
    SUB_TITLE = "Micro-task logging & standup generator"
    CSS = """
    Screen {
        background: $background;
    }
    """

    def on_mount(self) -> None:
        """Push the dashboard screen on startup."""
        self.push_screen(DashboardScreen())
