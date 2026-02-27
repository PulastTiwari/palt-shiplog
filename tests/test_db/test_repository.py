"""Tests for the database repository layer."""

from datetime import datetime, timedelta
from pathlib import Path

import pytest

from shiplog.core.enums import LogStatus
from shiplog.core.models import LogCreate, LogUpdate
from shiplog.db.repository import LogRepository


def test_create_and_get_log(db_path: Path) -> None:
    repo = LogRepository(db_path)
    created = repo.create(
        LogCreate(
            description="Write unit tests",
            status=LogStatus.DOING,
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )
    )

    fetched = repo.get_by_id(created.id)
    assert fetched is not None
    assert fetched.description == "Write unit tests"
    assert fetched.status == LogStatus.DOING


def test_get_by_id_missing_raises(db_path: Path) -> None:
    repo = LogRepository(db_path)
    with pytest.raises(ValueError):
        repo.get_by_id(999)


def test_update_log_fields(db_path: Path) -> None:
    repo = LogRepository(db_path)
    created = repo.create(
        LogCreate(
            description="Initial",
            status=LogStatus.DOING,
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )
    )

    updated = repo.update(
        created.id,
        LogUpdate(
            description="Updated",
            status=LogStatus.DONE,
            project=None,
            duration_minutes=20,
            error_snippet=None,
        ),
    )
    assert updated.description == "Updated"
    assert updated.status == LogStatus.DONE
    assert updated.duration_minutes == 20


def test_update_without_fields_raises(db_path: Path) -> None:
    repo = LogRepository(db_path)
    created = repo.create(
        LogCreate(
            description="No-op",
            status=LogStatus.DOING,
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )
    )

    with pytest.raises(ValueError, match="No fields"):
        repo.update(
            created.id,
            LogUpdate(
                description=None,
                status=None,
                project=None,
                duration_minutes=None,
                error_snippet=None,
            ),
        )


def test_delete_log(db_path: Path) -> None:
    repo = LogRepository(db_path)
    created = repo.create(
        LogCreate(
            description="Delete me",
            status=LogStatus.DOING,
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )
    )

    assert repo.delete(created.id) is True
    assert repo.delete(created.id) is False


def test_list_logs_filters_by_status_project_and_dates(db_path: Path) -> None:
    repo = LogRepository(db_path)
    repo.create(
        LogCreate(
            description="Done auth",
            status=LogStatus.DONE,
            project="auth",
            duration_minutes=None,
            error_snippet=None,
        )
    )
    repo.create(
        LogCreate(
            description="Doing core",
            status=LogStatus.DOING,
            project="core",
            duration_minutes=None,
            error_snippet=None,
        )
    )
    repo.create(
        LogCreate(
            description="Blocker auth",
            status=LogStatus.BLOCKER,
            project="auth",
            duration_minutes=None,
            error_snippet=None,
        )
    )

    auth_logs = repo.list_logs(project="auth")
    assert len(auth_logs) == 2
    assert all(log.project == "auth" for log in auth_logs)

    done_logs = repo.list_logs(status=LogStatus.DONE)
    assert len(done_logs) == 1
    assert done_logs[0].description == "Done auth"

    now = datetime.now()
    future = now + timedelta(days=1)
    no_future_logs = repo.list_logs(from_date=future)
    assert no_future_logs == []


def test_list_logs_respects_limit_and_order(db_path: Path) -> None:
    repo = LogRepository(db_path)
    for idx in range(5):
        repo.create(
            LogCreate(
                description=f"Task {idx}",
                status=LogStatus.DOING,
                project=None,
                duration_minutes=None,
                error_snippet=None,
            )
        )

    limited = repo.list_logs(limit=2)
    assert len(limited) == 2
    assert limited[0].timestamp >= limited[1].timestamp


def test_list_logs_same_day_datetime_window_includes_entries(db_path: Path) -> None:
    repo = LogRepository(db_path)
    created = repo.create(
        LogCreate(
            description="Today entry",
            status=LogStatus.DOING,
            project=None,
            duration_minutes=None,
            error_snippet=None,
        )
    )

    start_of_day = created.timestamp.replace(hour=0, minute=0, second=0, microsecond=0)
    end_of_day = created.timestamp.replace(hour=23, minute=59, second=59, microsecond=0)

    logs = repo.list_logs(from_date=start_of_day, to_date=end_of_day)
    assert any(log.id == created.id for log in logs)
