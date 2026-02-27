<h1 align="center">Shiplog</h1>

<p align="center">
     Terminal-native micro-task logging & standup report generator
</p>

<p align="center">
     <a href="https://github.com/PulastTiwari/palt-shiplog/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/PulastTiwari/palt-shiplog/ci.yml?branch=main&label=build" alt="Build"></a>
     <a href="https://github.com/PulastTiwari/palt-shiplog/releases"><img src="https://img.shields.io/badge/version-0.1.0--alpha-blue" alt="Version"></a>
     <a href="https://github.com/PulastTiwari/palt-shiplog/blob/main/LICENSE"><img src="https://img.shields.io/github/license/PulastTiwari/palt-shiplog" alt="License"></a>
     <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.11--3.13-blue" alt="Python"></a>
</p>

---

## Table of Contents

- [What is Shiplog?](#what-is-shiplog)
- [Features](#features)
- [Who is this for?](#who-is-this-for)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Product Screenshots](#product-screenshots)
- [Standup Output](#standup-output)
- [CLI Reference](#cli-reference)
- [Architecture](#architecture)
- [Development](#development)

---

## What is Shiplog?

Shiplog is an **ultra-low-friction** micro-task logger that lives in your terminal. Log what you're working on in seconds, then generate structured standup reports automatically - no context switching, no browser tabs, no friction.

```bash
# Log a task
shiplog add "Fixed JWT token refresh bug" --done --project auth

# Generate today's standup
shiplog standup

# Open the interactive dashboard
shiplog dashboard
```

## Features

- **Fast logging** - log a task in under 3 seconds
- **Standup generation** - structured Markdown reports grouped by status
- **TUI dashboard** - interactive, keyboard-driven terminal UI
- **Local-first** - SQLite storage, works fully offline
- **Project tagging** - organize logs by project
- **Status tracking** - `done` / `doing` / `blocker`
- **Duration tracking** - optional time tracking per task
- **Cross-platform** - Linux, macOS, Windows
- **Zero cost** - no accounts, no servers, no subscriptions

## Who is this for?

- **Developers in daily standups** - quickly capture what was done, what is in progress, and blockers.
- **Remote and async teams** - generate structured updates without context switching.
- **Freelancers/consultants** - track task durations for personal reporting and invoicing context.
- **Open-source contributors** - keep project-scoped logs when juggling multiple repos.

## Installation

> Python compatibility: use Python 3.11–3.13. Python 3.14 is not supported yet.

```bash
# Recommended: install with pipx for isolated environment
pipx install shiplog

# Or with pip
pip install shiplog
```

## Quick Start

```bash
# Initialize Shiplog (creates ~/.shiplog/shiplog.db)
shiplog init

# Log some tasks
shiplog add "Set up CI pipeline" --done --project infra
shiplog add "Refactoring user service" --project backend
shiplog add "Waiting on DB credentials" --blocker --project infra

# View today's logs
shiplog list --today

# Generate standup report
shiplog standup

# Open interactive dashboard
shiplog dashboard
```

### Pro tip for practice/sandbox mode

Use a temporary data directory when exploring commands so your real logs stay untouched:

```bash
export SHIPLOG_DATA_DIR="$HOME/.shiplog-week-practice"
shiplog init
```

Then return to your normal log history with:

```bash
unset SHIPLOG_DATA_DIR
```

## Product Screenshots

### 1) Command discovery (`shiplog --help`)

<picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/dark/cli-help.png">
     <source media="(prefers-color-scheme: light)" srcset="docs/assets/screenshots/light/cli-help.png">
     <img alt="Shiplog help command screenshot" src="docs/assets/screenshots/dark/cli-help.png">
</picture>

### 2) Daily log listing (`shiplog list --today`)

<picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/dark/cli-list.png">
     <source media="(prefers-color-scheme: light)" srcset="docs/assets/screenshots/light/cli-list.png">
     <img alt="Shiplog list command screenshot" src="docs/assets/screenshots/dark/cli-list.png">
</picture>

### 3) Standup generation (`shiplog standup --raw`)

<picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/dark/standup-report.png">
     <source media="(prefers-color-scheme: light)" srcset="docs/assets/screenshots/light/standup-report.png">
     <img alt="Shiplog standup output screenshot" src="docs/assets/screenshots/dark/standup-report.png">
</picture>

## Standup Output

```markdown
# Standup - Feb 26, 2026

## Done
- [10:34] Set up CI pipeline (#infra) - 30 min

## In Progress
- [14:12] Refactoring user service (#backend)

## Blockers
- [11:45] Waiting on DB credentials (#infra)

**Total tracked time: 30 min**
```

## CLI Reference

| Command | Description |
|---------|-------------|
| `shiplog add <description>` | Log a new task |
| `shiplog standup` | Generate standup report |
| `shiplog dashboard` | Open TUI dashboard |
| `shiplog list` | List recent logs |
| `shiplog edit <id>` | Edit a log entry |
| `shiplog delete <id>` | Delete a log entry |
| `shiplog export` | Export logs to file |
| `shiplog init` | Initialize config/database |

### Add Options

| Flag | Short | Description |
|------|-------|-------------|
| `--done` | `-d` | Mark as done |
| `--doing` | `-g` | Mark as in progress (default) |
| `--blocker` | `-b` | Mark as blocker |
| `--project` | `-p` | Project tag |
| `--duration` | `-t` | Duration in minutes |
| `--error` | `-e` | Error snippet |

### Standup Options

| Flag | Description |
|------|-------------|
| `--from` | Start date (default: 24h ago) |
| `--to` | End date (default: now) |
| `--project` | Filter by project |
| `--copy` | Copy to clipboard |
| `--output` | Save to file |

## Architecture

```
User Terminal
     ↓
Typer CLI Router
     ↓
Pydantic Validation
     ↓
SQLite Database (~/.shiplog/shiplog.db)
     ↓
Standup Generator (query → group → aggregate → render)
     ↓
Rich Markdown Output
```

## Development

```bash
# Clone the repo
git clone https://github.com/shiplog/shiplog.git
cd shiplog

# Install dependencies
poetry install

# Run tests
poetry run pytest

# Run linting
poetry run ruff check .
poetry run black --check .
poetry run mypy .

# Run the CLI in development
poetry run shiplog --help
```

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT - see [LICENSE](LICENSE) for details.
