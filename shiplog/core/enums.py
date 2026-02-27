"""Enumerations for Shiplog."""

from enum import Enum


class LogStatus(str, Enum):
    """Status of a log entry."""

    DONE = "done"
    DOING = "doing"
    BLOCKER = "blocker"


class ExportFormat(str, Enum):
    """Supported export formats."""

    MARKDOWN = "md"
    JSON = "json"
    CSV = "csv"
