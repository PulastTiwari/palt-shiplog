"""Business logic service for log operations."""

from datetime import datetime
from pathlib import Path

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogCreate, LogEntry, LogUpdate
from shiplog.db.repository import LogRepository


class LogService:
    """Service layer for log operations."""

    def __init__(self, db_path: Path | None = None) -> None:
        self.repo = LogRepository(db_path)

    def add_log(
        self,
        description: str,
        status: LogStatus = LogStatus.DOING,
        project: str | None = None,
        duration_minutes: int | None = None,
        error_snippet: str | None = None,
    ) -> LogEntry:
        """Add a new log entry."""
        log_create = LogCreate(
            description=description,
            status=status,
            project=project,
            duration_minutes=duration_minutes,
            error_snippet=error_snippet,
        )
        return self.repo.create(log_create)

    def edit_log(
        self,
        log_id: int,
        description: str | None = None,
        status: LogStatus | None = None,
        project: str | None = None,
        duration_minutes: int | None = None,
        error_snippet: str | None = None,
    ) -> LogEntry:
        """Edit an existing log entry."""
        log_update = LogUpdate(
            description=description,
            status=status,
            project=project,
            duration_minutes=duration_minutes,
            error_snippet=error_snippet,
        )
        return self.repo.update(log_id, log_update)

    def delete_log(self, log_id: int) -> bool:
        """Delete a log entry by ID."""
        return self.repo.delete(log_id)

    def get_log(self, log_id: int) -> LogEntry | None:
        """Get a single log entry by ID. Returns None if not found."""
        try:
            return self.repo.get_by_id(log_id)
        except ValueError:
            return None

    def list_logs(
        self,
        from_date: datetime | None = None,
        to_date: datetime | None = None,
        project: str | None = None,
        status: LogStatus | None = None,
        limit: int = 100,
    ) -> list[LogEntry]:
        """List logs with optional filters."""
        return self.repo.list_logs(
            from_date=from_date,
            to_date=to_date,
            project=project,
            status=status,
            limit=limit,
        )
