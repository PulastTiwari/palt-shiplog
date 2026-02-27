"""Smoke tests for TUI app construction."""

from shiplog.tui.app import ShiplogApp


def test_tui_app_metadata() -> None:
    app = ShiplogApp()
    assert app.TITLE == "Shiplog"
    assert "standup" in app.SUB_TITLE.lower()
