"""CLI integration tests for Shiplog commands."""

from pathlib import Path

from click.testing import Result
from typer.testing import CliRunner

from shiplog.cli.app import app

runner = CliRunner()


def _invoke(args: list[str], db_path: Path) -> Result:
    return runner.invoke(app, args, env={"SHIPLOG_DB_PATH": str(db_path)})


def test_init_command_creates_db(db_path: Path) -> None:
    result = _invoke(["init"], db_path)
    assert result.exit_code == 0
    assert "initialized" in result.output.lower() or "ready" in result.output.lower()


def test_add_and_list_commands(db_path: Path) -> None:
    add_result = _invoke(["add", "Implement auth guard", "--project", "api"], db_path)
    assert add_result.exit_code == 0
    assert "Logged" in add_result.output

    list_result = _invoke(["list"], db_path)
    assert list_result.exit_code == 0
    assert "Implement auth guard" in list_result.output


def test_edit_and_delete_commands(db_path: Path) -> None:
    _invoke(["add", "Temporary task"], db_path)

    edit_result = _invoke(["edit", "1", "--desc", "Updated task", "--done"], db_path)
    assert edit_result.exit_code == 0
    assert "Updated task" in edit_result.output

    delete_result = _invoke(["delete", "1", "--force"], db_path)
    assert delete_result.exit_code == 0
    assert "Deleted" in delete_result.output


def test_standup_raw_output(db_path: Path) -> None:
    _invoke(["add", "Shipped endpoint", "--done", "--duration", "25"], db_path)
    _invoke(
        ["add", "Investigating flaky test", "--blocker", "--error", "TimeoutError"],
        db_path,
    )

    standup_result = _invoke(["standup", "--raw"], db_path)
    assert standup_result.exit_code == 0
    assert "# Standup" in standup_result.output
    assert "Shipped endpoint" in standup_result.output
    assert "Investigating flaky test" in standup_result.output


def test_export_json_and_csv(output_dir: Path, db_path: Path) -> None:
    _invoke(["add", "Export me", "--done", "--project", "docs"], db_path)

    json_base = output_dir / "logs_json"
    json_result = _invoke(
        ["export", "--format", "json", "--output", str(json_base)],
        db_path,
    )
    assert json_result.exit_code == 0
    assert (output_dir / "logs_json.json").exists()

    csv_base = output_dir / "logs_csv"
    csv_result = _invoke(
        ["export", "--format", "csv", "--output", str(csv_base)],
        db_path,
    )
    assert csv_result.exit_code == 0
    assert (output_dir / "logs_csv.csv").exists()


def test_sync_stub_exits_cleanly(db_path: Path) -> None:
    result = _invoke(["sync"], db_path)
    assert result.exit_code == 0
    assert "not yet implemented" in result.output.lower()


def test_version_flag(db_path: Path) -> None:
    result = _invoke(["--version"], db_path)
    assert result.exit_code == 0
    assert "shiplog" in result.output.lower()
