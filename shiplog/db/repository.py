"""Database repository for CRUD operations on log entries."""

import sqlite3
from datetime import datetime
from pathlib import Path

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogCreate, LogEntry, LogUpdate
from shiplog.db.connection import get_db


class LogRepository:
    """Repository for log entry CRUD operations."""

    def __init__(self, db_path: Path | None = None) -> None:
        self.db_path = db_path

    def create(self, log: LogCreate) -> LogEntry:
        """Insert a new log entry and return it."""
        with get_db(self.db_path) as conn:
            cursor = conn.execute(
                """
                INSERT INTO logs (description, status, project, duration_minutes, error_snippet)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    log.description,
                    log.status.value,
                    log.project,
                    log.duration_minutes,
                    log.error_snippet,
                ),
            )
            log_id = cursor.lastrowid
            assert log_id is not None
            return self._get_by_id(conn, log_id)

    def get_by_id(self, log_id: int) -> LogEntry | None:
        """Get a log entry by its ID."""
        with get_db(self.db_path) as conn:
            return self._get_by_id(conn, log_id)

    def _get_by_id(self, conn: sqlite3.Connection, log_id: int) -> LogEntry:
        """Internal: fetch a log entry by ID using an existing connection."""
        row = conn.execute("SELECT * FROM logs WHERE id = ?", (log_id,)).fetchone()
        if row is None:
            raise ValueError(f"Log entry with id {log_id} not found")
        return self._row_to_entry(row)

    def update(self, log_id: int, update: LogUpdate) -> LogEntry:
        """Update an existing log entry."""
        with get_db(self.db_path) as conn:
            # Build dynamic SET clause from non-None fields
            fields: list[str] = []
            values: list[object] = []

            update_data = update.model_dump(exclude_none=True)
            if not update_data:
                raise ValueError("No fields to update")

            for key, value in update_data.items():
                if key == "status" and isinstance(value, LogStatus):
                    value = value.value
                fields.append(f"{key} = ?")
                values.append(value)

            fields.append("updated_at = datetime('now', 'localtime')")
            values.append(log_id)

            set_clause = ", ".join(fields)
            conn.execute(
                f"UPDATE logs SET {set_clause} WHERE id = ?",  # noqa: S608
                values,
            )
            return self._get_by_id(conn, log_id)

    def delete(self, log_id: int) -> bool:
        """Delete a log entry by ID. Returns True if deleted."""
        with get_db(self.db_path) as conn:
            cursor = conn.execute("DELETE FROM logs WHERE id = ?", (log_id,))
            return cursor.rowcount > 0

    def list_logs(
        self,
        from_date: datetime | None = None,
        to_date: datetime | None = None,
        project: str | None = None,
        status: LogStatus | None = None,
        limit: int = 100,
    ) -> list[LogEntry]:
        """List log entries with optional filters."""
        conditions: list[str] = []
        params: list[object] = []

        if from_date:
            conditions.append("timestamp >= ?")
            params.append(self._to_db_datetime(from_date))
        if to_date:
            conditions.append("timestamp <= ?")
            params.append(self._to_db_datetime(to_date))
        if project:
            conditions.append("project = ?")
            params.append(project)
        if status:
            conditions.append("status = ?")
            params.append(status.value)

        where_clause = ""
        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)

        params.append(limit)

        with get_db(self.db_path) as conn:
            rows = conn.execute(
                f"SELECT * FROM logs {where_clause} ORDER BY timestamp DESC LIMIT ?",  # noqa: S608
                params,
            ).fetchall()
            return [self._row_to_entry(row) for row in rows]

    @staticmethod
    def _to_db_datetime(value: datetime) -> str:
        """Format datetime for SQLite lexical comparisons against DATETIME text."""
        return value.strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def _row_to_entry(row: sqlite3.Row) -> LogEntry:
        """Convert a database row to a LogEntry model."""
        return LogEntry(
            id=row["id"],
            user_id=row["user_id"],
            timestamp=datetime.fromisoformat(row["timestamp"]),
            description=row["description"],
            status=LogStatus(row["status"]),
            project=row["project"],
            duration_minutes=row["duration_minutes"],
            error_snippet=row["error_snippet"],
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]),
        )
