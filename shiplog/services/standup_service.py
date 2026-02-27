"""Standup report generation service."""

from datetime import datetime, timedelta
from pathlib import Path

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogEntry, StandupReport
from shiplog.db.repository import LogRepository


class StandupService:
    """Service for generating standup reports from log entries."""

    def __init__(self, db_path: Path | None = None) -> None:
        self.repo = LogRepository(db_path)

    def generate(
        self,
        from_date: datetime | None = None,
        to_date: datetime | None = None,
        project: str | None = None,
    ) -> StandupReport:
        """Generate a standup report for the given time window."""
        if to_date is None:
            to_date = datetime.now()
        if from_date is None:
            from_date = to_date - timedelta(hours=24)

        logs = self.repo.list_logs(
            from_date=from_date,
            to_date=to_date,
            project=project,
            limit=1000,
        )

        done: list[LogEntry] = []
        doing: list[LogEntry] = []
        blockers: list[LogEntry] = []

        for log in logs:
            if log.status == LogStatus.DONE:
                done.append(log)
            elif log.status == LogStatus.DOING:
                doing.append(log)
            elif log.status == LogStatus.BLOCKER:
                blockers.append(log)

        # Sort each group ascending by timestamp
        done.sort(key=lambda x: x.timestamp)
        doing.sort(key=lambda x: x.timestamp)
        blockers.sort(key=lambda x: x.timestamp)

        total_duration = sum(
            log.duration_minutes for log in logs if log.duration_minutes
        )

        return StandupReport(
            date_from=from_date,
            date_to=to_date,
            done=done,
            doing=doing,
            blockers=blockers,
            total_duration_minutes=total_duration,
        )

    def render_markdown(self, report: StandupReport) -> str:
        """Render a StandupReport as a Markdown string."""
        date_str = report.date_to.strftime("%b %d, %Y")
        lines: list[str] = []

        lines.append(f"# Standup — {date_str}")
        lines.append("")

        # Done section
        lines.append("## Done")
        if report.done:
            for log in report.done:
                lines.append(self._format_log_line(log))
        else:
            lines.append("- _No completed tasks_")
        lines.append("")

        # Doing section
        lines.append("## In Progress")
        if report.doing:
            for log in report.doing:
                lines.append(self._format_log_line(log))
        else:
            lines.append("- _No tasks in progress_")
        lines.append("")

        # Blockers section
        lines.append("## Blockers")
        if report.blockers:
            for log in report.blockers:
                line = self._format_log_line(log)
                if log.error_snippet:
                    line += f"\n  ```\n  {log.error_snippet}\n  ```"
                lines.append(line)
        else:
            lines.append("- _No blockers_")
        lines.append("")

        # Footer
        if report.total_duration_minutes > 0:
            hours = report.total_duration_minutes // 60
            mins = report.total_duration_minutes % 60
            if hours > 0:
                lines.append(f"**Total tracked time: {hours}h {mins}m**")
            else:
                lines.append(f"**Total tracked time: {mins} min**")
        lines.append("")

        return "\n".join(lines)

    @staticmethod
    def _format_log_line(log: LogEntry) -> str:
        """Format a single log entry as a Markdown list item."""
        time_str = log.timestamp.strftime("%H:%M")
        parts = [f"- [{time_str}] {log.description}"]

        if log.project:
            parts.append(f"(#{log.project})")

        if log.duration_minutes:
            if log.duration_minutes >= 60:
                h = log.duration_minutes // 60
                m = log.duration_minutes % 60
                parts.append(f"— {h}h {m}m")
            else:
                parts.append(f"— {log.duration_minutes} min")

        return " ".join(parts)
