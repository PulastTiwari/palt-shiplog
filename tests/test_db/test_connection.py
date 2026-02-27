"""Tests for database connection and initialization."""

from pathlib import Path

from shiplog.db.connection import get_connection, get_db, init_db


def test_init_db_creates_expected_tables(tmp_path: Path) -> None:
    db_path = tmp_path / "shiplog.db"
    init_db(db_path)

    with get_db(db_path) as conn:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

    table_names = {row["name"] for row in rows}
    assert "logs" in table_names
    assert "migrations" in table_names


def test_init_db_is_idempotent(tmp_path: Path) -> None:
    db_path = tmp_path / "shiplog.db"
    init_db(db_path)
    init_db(db_path)

    with get_db(db_path) as conn:
        count = conn.execute("SELECT COUNT(*) FROM sqlite_master").fetchone()[0]
    assert count > 0


def test_connection_sets_sqlite_pragmas(tmp_path: Path) -> None:
    db_path = tmp_path / "shiplog.db"
    init_db(db_path)

    conn = get_connection(db_path)
    try:
        journal_mode = conn.execute("PRAGMA journal_mode").fetchone()[0]
        foreign_keys = conn.execute("PRAGMA foreign_keys").fetchone()[0]
        assert str(journal_mode).lower() == "wal"
        assert int(foreign_keys) == 1
    finally:
        conn.close()
