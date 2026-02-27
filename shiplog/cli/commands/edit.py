"""CLI command: edit a log entry."""

import typer

from shiplog.cli.formatters import print_error, print_log_confirmation, print_warning
from shiplog.core.enums import LogStatus
from shiplog.services.log_service import LogService

edit_app = typer.Typer()


@edit_app.callback(invoke_without_command=True)
def edit(
    log_id: int = typer.Argument(..., help="ID of the log entry to edit"),
    description: str | None = typer.Option(None, "--desc", help="New description"),
    done: bool = typer.Option(False, "--done", "-d", help="Set status to done"),
    doing: bool = typer.Option(False, "--doing", "-g", help="Set status to doing"),
    blocker: bool = typer.Option(
        False, "--blocker", "-b", help="Set status to blocker"
    ),
    project: str | None = typer.Option(None, "--project", "-p", help="Project tag"),
    duration: int | None = typer.Option(
        None, "--duration", "-t", help="Duration in minutes"
    ),
    error: str | None = typer.Option(None, "--error", "-e", help="Error snippet"),
) -> None:
    """Edit an existing log entry by ID."""
    status: LogStatus | None = None
    if done:
        status = LogStatus.DONE
    elif blocker:
        status = LogStatus.BLOCKER
    elif doing:
        status = LogStatus.DOING

    if not any([description, status, project, duration, error]):
        print_warning("No fields specified to update. Use --help for options.")
        raise typer.Exit(code=0)

    try:
        service = LogService()
        entry = service.edit_log(
            log_id=log_id,
            description=description,
            status=status,
            project=project,
            duration_minutes=duration,
            error_snippet=error,
        )
        print_log_confirmation(entry)
    except ValueError as e:
        print_error(str(e))
        raise typer.Exit(code=1) from e
    except Exception as e:
        print_error(f"Failed to edit log: {e}")
        raise typer.Exit(code=1) from e
