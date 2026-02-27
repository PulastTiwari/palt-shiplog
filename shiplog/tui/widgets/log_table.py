"""Log table widget for the TUI dashboard."""

from typing import Any

from textual.widgets import DataTable

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogEntry

STATUS_DISPLAY = {
    LogStatus.DONE: "done",
    LogStatus.DOING: "doing",
    LogStatus.BLOCKER: "blocker",
}


class LogTable(DataTable[str]):
    """A DataTable widget displaying log entries."""

    BINDINGS = [
        ("j", "cursor_down", "Down"),
        ("k", "cursor_up", "Up"),
    ]

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._log_entries: list[LogEntry] = []

    def populate(self, logs: list[LogEntry]) -> None:
        """Clear and repopulate the table with log entries."""
        self._log_entries = logs
        self.clear(columns=True)

        self.add_column("ID", key="id", width=6)
        self.add_column("Time", key="time", width=8)
        self.add_column("Status", key="status", width=12)
        self.add_column("Description", key="desc")
        self.add_column("Project", key="project", width=14)
        self.add_column("Duration", key="duration", width=10)

        for log in logs:
            time_str = log.timestamp.strftime("%H:%M")
            status_str = STATUS_DISPLAY.get(log.status, log.status.value)
            project_str = f"#{log.project}" if log.project else ""
            duration_str = f"{log.duration_minutes}m" if log.duration_minutes else ""

            self.add_row(
                str(log.id),
                time_str,
                status_str,
                log.description,
                project_str,
                duration_str,
                key=str(log.id),
            )

    def get_selected_log_id(self) -> int | None:
        """Get the log ID of the currently selected row."""
        if self.cursor_row is not None and self.cursor_row < len(self._log_entries):
            return self._log_entries[self.cursor_row].id
        return None

    def get_selected_log(self) -> LogEntry | None:
        """Get the LogEntry of the currently selected row."""
        if self.cursor_row is not None and self.cursor_row < len(self._log_entries):
            return self._log_entries[self.cursor_row]
        return None
