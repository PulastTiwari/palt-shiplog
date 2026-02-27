"""Application configuration for Shiplog."""

import os
from pathlib import Path

# Default data directory
DEFAULT_DATA_DIR = Path.home() / ".shiplog"
DEFAULT_DB_PATH = DEFAULT_DATA_DIR / "shiplog.db"


def get_data_dir() -> Path:
    """Get the Shiplog data directory, respecting SHIPLOG_DATA_DIR env var."""
    env_dir = os.environ.get("SHIPLOG_DATA_DIR")
    if env_dir:
        return Path(env_dir)
    return DEFAULT_DATA_DIR


def get_db_path() -> Path:
    """Get the path to the SQLite database file."""
    env_db = os.environ.get("SHIPLOG_DB_PATH")
    if env_db:
        return Path(env_db)
    return get_data_dir() / "shiplog.db"


def ensure_data_dir() -> Path:
    """Ensure the data directory exists and return its path."""
    data_dir = get_data_dir()
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir
