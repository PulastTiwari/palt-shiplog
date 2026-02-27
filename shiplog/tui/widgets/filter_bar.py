"""Filter bar widget for the TUI dashboard."""

from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, Select, Static

from shiplog.core.enums import LogStatus


class FilterBar(Static):
    """A filter bar with project and status filters."""

    DEFAULT_CSS = """
    FilterBar {
        dock: top;
        height: 3;
        padding: 0 1;
        background: $surface;
    }

    FilterBar Horizontal {
        height: 3;
        width: 100%;
    }

    FilterBar Input {
        width: 1fr;
        margin-right: 1;
    }

    FilterBar Select {
        width: 20;
        margin-right: 1;
    }

    FilterBar .filter-label {
        width: auto;
        padding: 1 1 0 0;
        color: $text-muted;
    }
    """

    def compose(self) -> ComposeResult:
        with Horizontal():
            yield Static("Filter:", classes="filter-label")
            yield Input(placeholder="Search logs...", id="filter-search")
            yield Select(
                [
                    ("All Statuses", "all"),
                    ("Done", LogStatus.DONE.value),
                    ("Doing", LogStatus.DOING.value),
                    ("Blocker", LogStatus.BLOCKER.value),
                ],
                value="all",
                id="filter-status",
                allow_blank=False,
            )
