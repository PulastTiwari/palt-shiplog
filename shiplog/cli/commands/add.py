"""CLI command: add a new log entry."""

import typer

from shiplog.cli.formatters import print_error, print_log_confirmation
from shiplog.core.enums import LogStatus
from shiplog.services.log_service import LogService

add_app = typer.Typer()


@add_app.callback(invoke_without_command=True)
def add(
    description: str = typer.Argument(..., help="Description of the task"),
    done: bool = typer.Option(False, "--done", "-d", help="Mark as done"),
    doing: bool = typer.Option(False, "--doing", "-g", help="Mark as in progress"),
    blocker: bool = typer.Option(False, "--blocker", "-b", help="Mark as blocker"),
    project: str | None = typer.Option(None, "--project", "-p", help="Project tag"),
    duration: int | None = typer.Option(
        None, "--duration", "-t", help="Duration in minutes"
    ),
    error: str | None = typer.Option(
        None, "--error", "-e", help="Error snippet (for blockers)"
    ),
) -> None:
    """Log a new task. Status defaults to 'doing' if not specified."""
    # Determine status from flags
    if done:
        status = LogStatus.DONE
    elif blocker:
        status = LogStatus.BLOCKER
    elif doing:
        status = LogStatus.DOING
    else:
        status = LogStatus.DOING

    try:
        service = LogService()
        entry = service.add_log(
            description=description,
            status=status,
            project=project,
            duration_minutes=duration,
            error_snippet=error,
        )
        print_log_confirmation(entry)
    except Exception as e:
        print_error(f"Failed to log: {e}")
        raise typer.Exit(code=1) from e
