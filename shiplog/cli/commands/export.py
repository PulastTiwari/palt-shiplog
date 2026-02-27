"""CLI command: export logs to file."""

import csv
import json
from datetime import datetime
from typing import Annotated

import typer
from rich.console import Console

from shiplog.cli.formatters import print_error, print_success
from shiplog.core.enums import ExportFormat
from shiplog.services.log_service import LogService
from shiplog.services.standup_service import StandupService

export_app = typer.Typer()
console = Console()


@export_app.callback(invoke_without_command=True)
def export(
    output: str = typer.Option(
        "shiplog_export", "--output", "-o", help="Output file path (without extension)"
    ),
    fmt: Annotated[
        ExportFormat,
        typer.Option("--format", "-f", help="Export format: md, json, csv"),
    ] = ExportFormat.MARKDOWN,
    from_date: str | None = typer.Option(
        None, "--from", help="Start date (YYYY-MM-DD)"
    ),
    to_date: str | None = typer.Option(None, "--to", help="End date (YYYY-MM-DD)"),
    project: str | None = typer.Option(
        None, "--project", "-p", help="Filter by project"
    ),
) -> None:
    """Export logs to a file in the specified format."""
    try:
        parsed_from: datetime | None = None
        parsed_to: datetime | None = None

        if from_date:
            parsed_from = datetime.fromisoformat(from_date)
        if to_date:
            parsed_to = datetime.fromisoformat(to_date)

        file_path = f"{output}.{fmt.value}"

        if fmt == ExportFormat.MARKDOWN:
            standup_service = StandupService()
            report = standup_service.generate(
                from_date=parsed_from,
                to_date=parsed_to,
                project=project,
            )
            content = standup_service.render_markdown(report)
            with open(file_path, "w") as f:
                f.write(content)

        elif fmt == ExportFormat.JSON:
            log_service = LogService()
            logs = log_service.list_logs(
                from_date=parsed_from,
                to_date=parsed_to,
                project=project,
                limit=10000,
            )
            data = [
                {
                    "id": log.id,
                    "timestamp": log.timestamp.isoformat(),
                    "description": log.description,
                    "status": log.status.value,
                    "project": log.project,
                    "duration_minutes": log.duration_minutes,
                    "error_snippet": log.error_snippet,
                }
                for log in logs
            ]
            with open(file_path, "w") as f:
                json.dump(data, f, indent=2)

        elif fmt == ExportFormat.CSV:
            log_service = LogService()
            logs = log_service.list_logs(
                from_date=parsed_from,
                to_date=parsed_to,
                project=project,
                limit=10000,
            )
            with open(file_path, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(
                    [
                        "id",
                        "timestamp",
                        "description",
                        "status",
                        "project",
                        "duration_minutes",
                        "error_snippet",
                    ]
                )
                for log in logs:
                    writer.writerow(
                        [
                            log.id,
                            log.timestamp.isoformat(),
                            log.description,
                            log.status.value,
                            log.project,
                            log.duration_minutes,
                            log.error_snippet,
                        ]
                    )

        print_success(f"Exported to {file_path}")

    except Exception as e:
        print_error(f"Failed to export: {e}")
        raise typer.Exit(code=1) from e
