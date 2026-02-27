"""Rich terminal formatting helpers for Shiplog CLI output."""

from rich.console import Console
from rich.table import Table
from rich.text import Text

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogEntry

console = Console()

STATUS_STYLES = {
    LogStatus.DONE: ("DONE", "green"),
    LogStatus.DOING: ("DOING", "yellow"),
    LogStatus.BLOCKER: ("BLOCKER", "red"),
}


def print_log_confirmation(log: LogEntry) -> None:
    """Print a confirmation message after logging a task."""
    emoji, color = STATUS_STYLES.get(log.status, ("", "white"))
    time_str = log.timestamp.strftime("%I:%M %p")
    project_str = f" [dim]#{log.project}[/dim]" if log.project else ""
    duration_str = (
        f" [dim]— {log.duration_minutes} min[/dim]" if log.duration_minutes else ""
    )

    console.print(
        f"{emoji} Logged: [bold]{log.description}[/bold] "
        f"[{color}][{log.status.value}][/{color}]"
        f"{project_str}{duration_str} "
        f"[dim]({time_str})[/dim]"
    )


def print_log_table(logs: list[LogEntry]) -> None:
    """Print a table of log entries."""
    if not logs:
        console.print("[dim]No logs found.[/dim]")
        return

    table = Table(show_header=True, header_style="bold cyan", show_lines=False)
    table.add_column("ID", style="dim", width=5, justify="right")
    table.add_column("Time", width=8)
    table.add_column("Status", width=8)
    table.add_column("Description", min_width=30)
    table.add_column("Project", width=12)
    table.add_column("Duration", width=10, justify="right")

    for log in logs:
        emoji, color = STATUS_STYLES.get(log.status, ("", "white"))
        time_str = log.timestamp.strftime("%H:%M")
        duration_str = f"{log.duration_minutes}m" if log.duration_minutes else ""
        project_str = log.project or ""

        table.add_row(
            str(log.id),
            time_str,
            Text(f"{emoji} {log.status.value}", style=color),
            log.description,
            project_str,
            duration_str,
        )

    console.print(table)


def print_success(message: str) -> None:
    """Print a success message."""
    console.print(f"[green]OK[/green] {message}")


def print_error(message: str) -> None:
    """Print an error message."""
    console.print(f"[red]ERROR[/red] {message}")


def print_warning(message: str) -> None:
    """Print a warning message."""
    console.print(f"[yellow]WARN[/yellow] {message}")
