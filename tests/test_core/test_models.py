"""Tests for core Pydantic models."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogCreate, LogEntry, LogUpdate, StandupReport


def test_log_create_defaults_to_doing() -> None:
    model = LogCreate(
        description="Implement login",
        project=None,
        duration_minutes=None,
        error_snippet=None,
    )
    assert model.status == LogStatus.DOING
    assert model.project is None


def test_log_create_rejects_empty_description() -> None:
    with pytest.raises(ValidationError):
        LogCreate(
            description="",
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )


def test_log_create_rejects_out_of_range_duration() -> None:
    with pytest.raises(ValidationError):
        LogCreate(
            description="Task",
            project=None,
            duration_minutes=-1,
            error_snippet=None,
        )

    with pytest.raises(ValidationError):
        LogCreate(
            description="Task",
            project=None,
            duration_minutes=1441,
            error_snippet=None,
        )


def test_log_update_accepts_partial_fields() -> None:
    update = LogUpdate(
        description=None,
        project="backend",
        duration_minutes=15,
        error_snippet=None,
    )
    assert update.project == "backend"
    assert update.duration_minutes == 15
    assert update.description is None


def test_log_entry_round_trip() -> None:
    now = datetime.now()
    entry = LogEntry(
        id=42,
        user_id="local",
        timestamp=now,
        description="Fix API timeout",
        status=LogStatus.DONE,
        project="api",
        duration_minutes=30,
        error_snippet=None,
        created_at=now,
        updated_at=now,
    )
    assert entry.id == 42
    assert entry.status.value == "done"
    assert entry.project == "api"


def test_standup_report_defaults_are_empty() -> None:
    now = datetime.now()
    report = StandupReport(date_from=now, date_to=now)
    assert report.done == []
    assert report.doing == []
    assert report.blockers == []
    assert report.total_duration_minutes == 0
