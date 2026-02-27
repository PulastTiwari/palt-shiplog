"""Shiplog CLI application entrypoint."""

import typer
from rich.console import Console

from shiplog import __version__
from shiplog.cli.commands.add import add
from shiplog.cli.commands.delete import delete
from shiplog.cli.commands.edit import edit
from shiplog.cli.commands.export import export_app
from shiplog.cli.commands.list import list_app
from shiplog.cli.commands.standup import standup_app
from shiplog.cli.commands.sync import sync_app
from shiplog.cli.formatters import print_success
from shiplog.db.connection import init_db

console = Console()

app = typer.Typer(
    name="shiplog",
    help="Shiplog — Terminal-native micro-task logging & standup generator",
    add_completion=True,
    no_args_is_help=True,
)

# Register sub-commands
app.command("add")(add)
app.command("edit")(edit)
app.command("delete")(delete)
app.add_typer(list_app, name="list", help="List recent log entries")
app.add_typer(standup_app, name="standup", help="Generate standup report")
app.add_typer(export_app, name="export", help="Export logs to file")
app.add_typer(sync_app, name="sync", help="Sync with remote server")


@app.command()
def init() -> None:
    """Initialize Shiplog database and configuration."""
    init_db()
    print_success("Shiplog initialized! Database ready at ~/.shiplog/shiplog.db")


@app.command()
def dashboard() -> None:
    """Open the interactive TUI dashboard."""
    from shiplog.tui.app import ShiplogApp

    tui_app = ShiplogApp()
    tui_app.run()


def version_callback(value: bool) -> None:
    """Print version and exit."""
    if value:
        console.print(f"shiplog {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        help="Show version and exit",
        callback=version_callback,
        is_eager=True,
    ),
) -> None:
    """Shiplog — Log tasks, generate standups, stay focused."""
    pass


if __name__ == "__main__":
    app()
