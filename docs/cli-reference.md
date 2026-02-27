# Shiplog CLI Reference

## Base Command

```
shiplog [command] [options]
```

## Commands

### `shiplog init`

Initialize Shiplog database and configuration.

```bash
shiplog init
```

Creates `~/.shiplog/shiplog.db` if it doesn't exist.

---

### `shiplog add <description>`

Log a new task.

```bash
shiplog add "Fixed JWT token refresh bug" --done --project auth --duration 30
```

**Options:**

| Flag | Short | Type | Default | Description |
|------|-------|------|---------|-------------|
| `--done` | `-d` | flag | - | Set status to `done` |
| `--doing` | `-g` | flag | yes | Set status to `doing` |
| `--blocker` | `-b` | flag | - | Set status to `blocker` |
| `--project` | `-p` | text | - | Project tag |
| `--duration` | `-t` | int | - | Duration in minutes |
| `--error` | `-e` | text | - | Error snippet (for blockers) |

---

### `shiplog list`

List recent log entries.

```bash
shiplog list --today --project auth --status done
```

**Options:**

| Flag | Short | Type | Default | Description |
|------|-------|------|---------|-------------|
| `--today` | - | flag | false | Show only today's logs |
| `--from` | `-f` | date | - | Start date (YYYY-MM-DD) |
| `--to` | `-t` | date | - | End date (YYYY-MM-DD) |
| `--project` | `-p` | text | all | Filter by project |
| `--status` | `-s` | text | all | Filter by status |
| `--limit` | `-l` | int | 50 | Max entries to show |

---

### `shiplog edit <id>`

Edit an existing log entry.

```bash
shiplog edit 42 --done --desc "Updated description"
```

**Options:**

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--desc` | - | text | New description |
| `--done` | `-d` | flag | Set status to done |
| `--doing` | `-g` | flag | Set status to doing |
| `--blocker` | `-b` | flag | Set status to blocker |
| `--project` | `-p` | text | Project tag |
| `--duration` | `-t` | int | Duration in minutes |
| `--error` | `-e` | text | Error snippet |

---

### `shiplog delete <id>`

Delete a log entry.

```bash
shiplog delete 42
shiplog delete 42 --force  # skip confirmation
```

**Options:**

| Flag | Short | Description |
|------|-------|-------------|
| `--force` | `-f` | Skip confirmation prompt |

---

### `shiplog standup`

Generate a standup report.

```bash
shiplog standup
shiplog standup --from 2026-02-25 --copy
shiplog standup --project auth --output standup.md
```

**Options:**

| Flag | Short | Type | Default | Description |
|------|-------|------|---------|-------------|
| `--from` | `-f` | date | 24h ago | Start date |
| `--to` | `-t` | date | now | End date |
| `--project` | `-p` | text | all | Filter by project |
| `--copy` | `-c` | flag | false | Copy to clipboard |
| `--output` | `-o` | path | - | Save to file |
| `--raw` | - | flag | false | Output raw Markdown |

---

### `shiplog dashboard`

Open the interactive TUI dashboard.

```bash
shiplog dashboard
```

**Keyboard shortcuts:**

| Key | Action |
|-----|--------|
| `j` / `k` | Navigate down / up |
| `e` | Edit selected (cycle status) |
| `d` | Delete selected |
| `s` | Generate standup |
| `f` | Toggle filters |
| `a` | Add log |
| `r` | Refresh |
| `q` | Quit |

---

### `shiplog export`

Export logs to a file.

```bash
shiplog export --format md --output report
shiplog export --format json
shiplog export --format csv --from 2026-02-01
```

**Options:**

| Flag | Short | Type | Default | Description |
|------|-------|------|---------|-------------|
| `--output` | `-o` | text | shiplog_export | File name (no extension) |
| `--format` | `-f` | text | md | Format: md, json, csv |
| `--from` | - | date | - | Start date |
| `--to` | - | date | - | End date |
| `--project` | `-p` | text | all | Filter by project |

---

### `shiplog sync` (Phase 2)

Sync with remote server. Not yet implemented.

---

## Global Options

| Flag | Short | Description |
|------|-------|-------------|
| `--version` | `-v` | Show version |
| `--help` | `-h` | Show help |
