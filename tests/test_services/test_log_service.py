"""Tests for log service layer."""

from pathlib import Path

from shiplog.core.enums import LogStatus
from shiplog.services.log_service import LogService


def test_add_log_with_defaults(db_path: Path) -> None:
    service = LogService(db_path)
    log = service.add_log(description="Ship feature")

    assert log.description == "Ship feature"
    assert log.status == LogStatus.DOING


def test_add_edit_get_delete_flow(db_path: Path) -> None:
    service = LogService(db_path)
    created = service.add_log(description="Original", project="api")

    edited = service.edit_log(
        created.id,
        description="Edited",
        status=LogStatus.DONE,
        duration_minutes=35,
    )
    assert edited.description == "Edited"
    assert edited.status == LogStatus.DONE
    assert edited.duration_minutes == 35

    fetched = service.get_log(created.id)
    assert fetched is not None
    assert fetched.description == "Edited"

    assert service.delete_log(created.id) is True
    assert service.get_log(created.id) is None


def test_list_logs_applies_filters(db_path: Path) -> None:
    service = LogService(db_path)
    service.add_log(description="Done auth", status=LogStatus.DONE, project="auth")
    service.add_log(description="Doing auth", status=LogStatus.DOING, project="auth")
    service.add_log(description="Doing core", status=LogStatus.DOING, project="core")

    auth_logs = service.list_logs(project="auth")
    assert len(auth_logs) == 2

    doing_logs = service.list_logs(status=LogStatus.DOING)
    assert len(doing_logs) == 2
