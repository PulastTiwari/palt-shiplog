"""CLI command: generate standup report."""

from datetime import datetime

import typer
from rich.console import Console
from rich.markdown import Markdown

from shiplog.cli.formatters import print_error
from shiplog.services.standup_service import StandupService

standup_app = typer.Typer()
console = Console()


@standup_app.callback(invoke_without_command=True)
def standup(
    from_date: str | None = typer.Option(
        None, "--from", "-f", help="Start date (YYYY-MM-DD)"
    ),
    to_date: str | None = typer.Option(
        None, "--to", "-t", help="End date (YYYY-MM-DD)"
    ),
    project: str | None = typer.Option(
        None, "--project", "-p", help="Filter by project"
    ),
    copy: bool = typer.Option(False, "--copy", "-c", help="Copy to clipboard"),
    output: str | None = typer.Option(None, "--output", "-o", help="Save to file path"),
    raw: bool = typer.Option(
        False, "--raw", help="Output raw Markdown (no Rich rendering)"
    ),
) -> None:
    """Generate a standup report from recent logs."""
    try:
        parsed_from: datetime | None = None
        parsed_to: datetime | None = None

        if from_date:
            parsed_from = datetime.fromisoformat(from_date)
        if to_date:
            parsed_to = datetime.fromisoformat(to_date)

        service = StandupService()
        report = service.generate(
            from_date=parsed_from,
            to_date=parsed_to,
            project=project,
        )
        markdown_text = service.render_markdown(report)

        # Print to terminal
        if raw:
            console.print(markdown_text)
        else:
            console.print(Markdown(markdown_text))

        # Copy to clipboard
        if copy:
            try:
                import pyperclip  # type: ignore[import-untyped]

                pyperclip.copy(markdown_text)
                console.print("[dim]Copied to clipboard.[/dim]")
            except ImportError:
                print_error(
                    "pyperclip not installed. Install with: pip install pyperclip"
                )

        # Save to file
        if output:
            with open(output, "w") as f:
                f.write(markdown_text)
            console.print(f"[dim]Saved to {output}[/dim]")

    except Exception as e:
        print_error(f"Failed to generate standup: {e}")
        raise typer.Exit(code=1) from e
