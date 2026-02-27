# Shiplog Architecture

## Overview

Shiplog follows a **layered architecture** with clear separation of concerns:

```
CLI Layer (Typer)    →    Service Layer    →    Repository Layer    →    SQLite
TUI Layer (Textual)  ↗
```

## Layers

### 1. CLI Layer (`shiplog/cli/`)

- **Framework:** Typer
- **Responsibility:** Parse user input, dispatch to services, format output
- **Key files:**
  - `app.py` — Main Typer app, command registration
  - `commands/` — One file per command (add, edit, delete, list, standup, export, sync)
  - `formatters.py` — Rich-based output formatting

### 2. TUI Layer (`shiplog/tui/`)

- **Framework:** Textual
- **Responsibility:** Interactive terminal dashboard
- **Key files:**
  - `app.py` — Main Textual app
  - `screens/dashboard.py` — Main dashboard screen
  - `screens/standup_view.py` — Standup report view
  - `widgets/log_table.py` — DataTable for logs
  - `widgets/filter_bar.py` — Filter controls

### 3. Service Layer (`shiplog/services/`)

- **Responsibility:** Business logic, orchestration
- **Key files:**
  - `log_service.py` — CRUD operations on logs
  - `standup_service.py` — Report generation and Markdown rendering
  - `sync_service.py` — Remote sync (Phase 2 stub)

### 4. Core Layer (`shiplog/core/`)

- **Responsibility:** Data models, enums, configuration
- **Key files:**
  - `models.py` — Pydantic models (LogCreate, LogUpdate, LogEntry, StandupReport)
  - `enums.py` — LogStatus, ExportFormat
  - `config.py` — Data directory and DB path configuration

### 5. Database Layer (`shiplog/db/`)

- **Responsibility:** SQLite connection management, CRUD queries
- **Key files:**
  - `connection.py` — Connection manager, schema initialization
  - `repository.py` — LogRepository with typed query methods
  - `migrations/` — Versioned schema migrations

## Data Flow

```
User Input → Typer CLI → Pydantic Validation → LogService → LogRepository → SQLite
                                                    ↓
                                            StandupService
                                                    ↓
                                            Markdown Output
```

## Key Design Decisions

1. **Local-first:** SQLite is always the source of truth
2. **Layered architecture:** CLI/TUI never access DB directly
3. **Pydantic validation:** All input validated before reaching DB
4. **Context managers:** DB connections are auto-committed/rolled-back
5. **WAL mode:** SQLite journal mode set to WAL for concurrent reads
