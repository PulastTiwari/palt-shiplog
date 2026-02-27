"""SQLite connection manager for Shiplog."""

import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from shiplog.core.config import ensure_data_dir, get_db_path


def get_connection(db_path: Path | None = None) -> sqlite3.Connection:
    """Create a new SQLite connection with optimized settings."""
    if db_path is None:
        ensure_data_dir()
        db_path = get_db_path()

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=5000")
    return conn


@contextmanager
def get_db(db_path: Path | None = None) -> Generator[sqlite3.Connection, None, None]:
    """Context manager for database connections with auto-commit/rollback."""
    conn = get_connection(db_path)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Path | None = None) -> None:
    """Initialize the database with the required schema."""
    with get_db(db_path) as conn:
        conn.executescript(SCHEMA_SQL)


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL DEFAULT 'local',
    timestamp DATETIME NOT NULL DEFAULT (datetime('now', 'localtime')),
    description TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('done', 'doing', 'blocker')),
    project TEXT,
    duration_minutes INTEGER,
    error_snippet TEXT,
    created_at DATETIME NOT NULL DEFAULT (datetime('now', 'localtime')),
    updated_at DATETIME NOT NULL DEFAULT (datetime('now', 'localtime'))
);

CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON logs(timestamp);
CREATE INDEX IF NOT EXISTS idx_logs_project ON logs(project);
CREATE INDEX IF NOT EXISTS idx_logs_status ON logs(status);
CREATE INDEX IF NOT EXISTS idx_logs_composite ON logs(timestamp, status);

CREATE TABLE IF NOT EXISTS migrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    version TEXT NOT NULL UNIQUE,
    applied_at DATETIME NOT NULL DEFAULT (datetime('now', 'localtime'))
);
"""
