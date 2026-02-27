"""Pydantic models for Shiplog."""

from datetime import datetime

from pydantic import BaseModel, Field

from shiplog.core.enums import LogStatus


class LogCreate(BaseModel):
    """Schema for creating a new log entry."""

    description: str = Field(..., min_length=1, max_length=500)
    status: LogStatus = LogStatus.DOING
    project: str | None = Field(None, max_length=100)
    duration_minutes: int | None = Field(None, ge=0, le=1440)
    error_snippet: str | None = Field(None, max_length=2000)


class LogUpdate(BaseModel):
    """Schema for updating an existing log entry."""

    description: str | None = Field(None, min_length=1, max_length=500)
    status: LogStatus | None = None
    project: str | None = Field(None, max_length=100)
    duration_minutes: int | None = Field(None, ge=0, le=1440)
    error_snippet: str | None = Field(None, max_length=2000)


class LogEntry(BaseModel):
    """A complete log entry as stored in the database."""

    id: int
    user_id: str
    timestamp: datetime
    description: str
    status: LogStatus
    project: str | None = None
    duration_minutes: int | None = None
    error_snippet: str | None = None
    created_at: datetime
    updated_at: datetime


class StandupReport(BaseModel):
    """A generated standup report."""

    date_from: datetime
    date_to: datetime
    done: list[LogEntry] = Field(default_factory=list)
    doing: list[LogEntry] = Field(default_factory=list)
    blockers: list[LogEntry] = Field(default_factory=list)
    total_duration_minutes: int = 0
