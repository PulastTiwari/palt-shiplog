"""Shared test fixtures for Shiplog tests."""

from pathlib import Path

import pytest

from shiplog.db.connection import init_db


@pytest.fixture
def tmp_db_path(tmp_path: Path) -> Path:
    """Create a temporary database path."""
    db_path = tmp_path / "test_shiplog.db"
    init_db(db_path)
    return db_path


@pytest.fixture
def db_path(tmp_db_path: Path) -> Path:
    """Alias for tmp_db_path for convenience."""
    return tmp_db_path


@pytest.fixture
def output_dir(tmp_path: Path) -> Path:
    """Directory for files created by export and report tests."""
    path = tmp_path / "outputs"
    path.mkdir(parents=True, exist_ok=True)
    return path
