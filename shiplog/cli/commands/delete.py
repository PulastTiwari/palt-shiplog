"""CLI command: delete a log entry."""

import typer

from shiplog.cli.formatters import print_error, print_success
from shiplog.services.log_service import LogService

delete_app = typer.Typer()


@delete_app.callback(invoke_without_command=True)
def delete(
    log_id: int = typer.Argument(..., help="ID of the log entry to delete"),
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation"),
) -> None:
    """Delete a log entry by ID."""
    service = LogService()

    if not force:
        # Show the log entry before deleting
        entry = service.get_log(log_id)
        if entry is None:
            print_error(f"Log entry #{log_id} not found.")
            raise typer.Exit(code=1)

        confirm = typer.confirm(
            f'Delete log #{log_id}: "{entry.description}" [{entry.status.value}]?'
        )
        if not confirm:
            raise typer.Exit(code=0)

    try:
        deleted = service.delete_log(log_id)
        if deleted:
            print_success(f"Deleted log #{log_id}.")
        else:
            print_error(f"Log entry #{log_id} not found.")
            raise typer.Exit(code=1)
    except Exception as e:
        print_error(f"Failed to delete log: {e}")
        raise typer.Exit(code=1) from e
