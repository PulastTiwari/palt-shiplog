"""Main dashboard screen for the TUI."""

from datetime import datetime

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Container
from textual.screen import Screen
from textual.widgets import Footer, Header, Static

from shiplog.core.enums import LogStatus
from shiplog.db.connection import init_db
from shiplog.services.log_service import LogService
from shiplog.services.standup_service import StandupService
from shiplog.tui.widgets.filter_bar import FilterBar
from shiplog.tui.widgets.log_table import LogTable


class DashboardScreen(Screen[None]):
    """Main dashboard screen showing today's logs with filters."""

    BINDINGS = [
        Binding("q", "quit", "Quit", priority=True),
        Binding("e", "edit_log", "Edit"),
        Binding("d", "delete_log", "Delete"),
        Binding("s", "generate_standup", "Standup"),
        Binding("f", "toggle_filter", "Filter"),
        Binding("a", "add_log", "Add"),
        Binding("r", "refresh", "Refresh"),
    ]

    DEFAULT_CSS = """
    DashboardScreen {
        layout: vertical;
    }

    #log-table-container {
        height: 1fr;
    }

    #status-bar {
        dock: bottom;
        height: 1;
        padding: 0 1;
        background: $primary;
        color: $text;
    }

    #standup-output {
        display: none;
        height: auto;
        max-height: 50%;
        padding: 1;
        background: $surface;
        border: solid $primary;
        overflow-y: auto;
    }

    #standup-output.visible {
        display: block;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self.log_service = LogService()
        self.standup_service = StandupService()
        self._filter_visible = True
        self._current_status_filter: str = "all"
        self._current_search: str = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield FilterBar()
        yield Container(
            LogTable(id="log-table", cursor_type="row"), id="log-table-container"
        )
        yield Static("", id="standup-output")
        yield Static("", id="status-bar")
        yield Footer()

    def on_mount(self) -> None:
        """Load data when the screen is mounted."""
        init_db()
        self._refresh_logs()

    def _refresh_logs(self) -> None:
        """Refresh the log table with current filters."""
        now = datetime.now()
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)

        status_filter = None
        if self._current_status_filter != "all":
            status_filter = LogStatus(self._current_status_filter)

        logs = self.log_service.list_logs(
            from_date=today_start,
            to_date=now,
            status=status_filter,
        )

        # Apply search filter
        if self._current_search:
            search_lower = self._current_search.lower()
            logs = [
                log
                for log in logs
                if search_lower in log.description.lower()
                or (log.project and search_lower in log.project.lower())
            ]

        table = self.query_one("#log-table", LogTable)
        table.populate(logs)

        # Update status bar
        done_count = sum(1 for log_entry in logs if log_entry.status == LogStatus.DONE)
        doing_count = sum(
            1 for log_entry in logs if log_entry.status == LogStatus.DOING
        )
        blocker_count = sum(
            1 for log_entry in logs if log_entry.status == LogStatus.BLOCKER
        )
        total_duration = sum(log_entry.duration_minutes or 0 for log_entry in logs)

        status_text = (
            f" done {done_count}  doing {doing_count}  blocker {blocker_count}"
            f"  |  time {total_duration}m tracked  |  {len(logs)} entries"
        )
        self.query_one("#status-bar", Static).update(status_text)

    def on_select_changed(self, event: object) -> None:
        """Handle filter select changes."""

        if hasattr(event, "select") and hasattr(event, "value"):
            select = event.select
            if hasattr(select, "id") and select.id == "filter-status":
                self._current_status_filter = str(event.value)
                self._refresh_logs()

    def on_input_changed(self, event: object) -> None:
        """Handle search input changes."""

        if hasattr(event, "input") and hasattr(event, "value"):
            inp = event.input
            if hasattr(inp, "id") and inp.id == "filter-search":
                self._current_search = str(event.value)
                self._refresh_logs()

    def action_quit(self) -> None:
        """Quit the application."""
        self.app.exit()

    def action_refresh(self) -> None:
        """Refresh the log table."""
        self._refresh_logs()

    def action_toggle_filter(self) -> None:
        """Toggle the filter bar visibility."""
        filter_bar = self.query_one(FilterBar)
        self._filter_visible = not self._filter_visible
        filter_bar.display = self._filter_visible

    def action_generate_standup(self) -> None:
        """Generate and display standup report."""
        report = self.standup_service.generate()
        markdown_text = self.standup_service.render_markdown(report)

        standup_widget = self.query_one("#standup-output", Static)
        standup_widget.update(markdown_text)
        standup_widget.toggle_class("visible")

    def action_delete_log(self) -> None:
        """Delete the selected log entry."""
        table = self.query_one("#log-table", LogTable)
        log_id = table.get_selected_log_id()
        if log_id is not None:
            self.log_service.delete_log(log_id)
            self._refresh_logs()

    def action_edit_log(self) -> None:
        """Edit the selected log — toggles status for now."""
        table = self.query_one("#log-table", LogTable)
        log = table.get_selected_log()
        if log is not None:
            # Cycle status: doing → done → blocker → doing
            next_status = {
                LogStatus.DOING: LogStatus.DONE,
                LogStatus.DONE: LogStatus.BLOCKER,
                LogStatus.BLOCKER: LogStatus.DOING,
            }
            new_status = next_status.get(log.status, LogStatus.DOING)
            self.log_service.edit_log(log.id, status=new_status)
            self._refresh_logs()

    def action_add_log(self) -> None:
        """Quick-add a log via inline input (placeholder)."""
        self.notify("Use 'shiplog add' from the terminal to add logs.", title="Add Log")
