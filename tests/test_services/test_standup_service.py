"""Tests for standup report generation."""

from pathlib import Path

from shiplog.core.enums import LogStatus
from shiplog.services.log_service import LogService
from shiplog.services.standup_service import StandupService


def _seed_logs(db_path: Path) -> None:
    log_service = LogService(db_path)
    log_service.add_log(
        description="Merged onboarding PR",
        status=LogStatus.DONE,
        project="web",
        duration_minutes=45,
    )
    log_service.add_log(
        description="Implementing search filters",
        status=LogStatus.DOING,
        project="web",
    )
    log_service.add_log(
        description="Waiting on staging creds",
        status=LogStatus.BLOCKER,
        project="infra",
        error_snippet="Missing API token",
    )


def test_generate_groups_and_duration(db_path: Path) -> None:
    _seed_logs(db_path)
    service = StandupService(db_path)

    report = service.generate()
    assert len(report.done) == 1
    assert len(report.doing) == 1
    assert len(report.blockers) == 1
    assert report.total_duration_minutes == 45


def test_generate_with_project_filter(db_path: Path) -> None:
    _seed_logs(db_path)
    service = StandupService(db_path)

    report = service.generate(project="web")
    assert len(report.done) == 1
    assert len(report.doing) == 1
    assert len(report.blockers) == 0


def test_render_markdown_includes_sections_and_content(db_path: Path) -> None:
    _seed_logs(db_path)
    service = StandupService(db_path)

    markdown = service.render_markdown(service.generate())
    assert "# Standup" in markdown
    assert "## Done" in markdown
    assert "## In Progress" in markdown
    assert "## Blockers" in markdown
    assert "Merged onboarding PR" in markdown
    assert "Missing API token" in markdown
    assert "Total tracked time" in markdown


def test_render_markdown_empty_report(db_path: Path) -> None:
    service = StandupService(db_path)
    markdown = service.render_markdown(service.generate())

    assert "No completed tasks" in markdown
    assert "No tasks in progress" in markdown
    assert "No blockers" in markdown
