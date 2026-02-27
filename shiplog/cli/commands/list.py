"""CLI command: list log entries."""

from datetime import datetime

import typer

from shiplog.cli.formatters import print_error, print_log_table
from shiplog.core.enums import LogStatus
from shiplog.services.log_service import LogService

list_app = typer.Typer()


@list_app.callback(invoke_without_command=True)
def list_logs(
    today: bool = typer.Option(False, "--today", help="Show only today's logs"),
    from_date: str | None = typer.Option(
        None, "--from", "-f", help="Start date (YYYY-MM-DD)"
    ),
    to_date: str | None = typer.Option(
        None, "--to", "-t", help="End date (YYYY-MM-DD)"
    ),
    project: str | None = typer.Option(
        None, "--project", "-p", help="Filter by project"
    ),
    status: str | None = typer.Option(
        None, "--status", "-s", help="Filter by status (done/doing/blocker)"
    ),
    limit: int = typer.Option(50, "--limit", "-l", help="Max entries to show"),
) -> None:
    """List recent log entries with optional filters."""
    try:
        parsed_from: datetime | None = None
        parsed_to: datetime | None = None
        parsed_status: LogStatus | None = None

        if today:
            now = datetime.now()
            parsed_from = now.replace(hour=0, minute=0, second=0, microsecond=0)
            parsed_to = now

        if from_date:
            parsed_from = datetime.fromisoformat(from_date)
        if to_date:
            parsed_to = datetime.fromisoformat(to_date)

        if status:
            try:
                parsed_status = LogStatus(status.lower())
            except ValueError as e:
                print_error(f"Invalid status: {status}. Use: done, doing, blocker")
                raise typer.Exit(code=1) from e

        service = LogService()
        logs = service.list_logs(
            from_date=parsed_from,
            to_date=parsed_to,
            project=project,
            status=parsed_status,
            limit=limit,
        )
        print_log_table(logs)

    except typer.Exit:
        raise
    except Exception as e:
        print_error(f"Failed to list logs: {e}")
        raise typer.Exit(code=1) from e
