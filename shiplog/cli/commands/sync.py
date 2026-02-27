"""CLI command: sync logs with remote server (Phase 2 stub)."""

import typer

from shiplog.cli.formatters import print_warning

sync_app = typer.Typer()


@sync_app.callback(invoke_without_command=True)
def sync(
    push: bool = typer.Option(False, "--push", help="Push local logs to remote"),
    pull: bool = typer.Option(False, "--pull", help="Pull remote logs to local"),
) -> None:
    """Sync logs with a remote server (not yet implemented)."""
    print_warning("Remote sync is not yet implemented. Coming in a future release.")
    raise typer.Exit(code=0)
