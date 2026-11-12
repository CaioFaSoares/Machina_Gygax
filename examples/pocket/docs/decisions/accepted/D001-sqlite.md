# D001 — Use SQLite for local bookmarks

- **Date:** 2026-11-07
- **Origin:** grilling decision 2; the tool is local and single-user.
- **Status:** proposed (the folder is the status)

## Context
The bookmarks must survive a process restart and support a simple search. The project is a personal CLI with
no server.

## Options considered
1. **SQLite** — standard library, a single file, real queries.
2. **JSON file** — simple, but concurrent writes and corruption on interruption.
3. **A hosted database** — a service and credentials for a personal CLI.

## Decision
Use SQLite via `sqlite3`, with a `--db` path that defaults to `pocket.db`.

## Consequences
- The database is one file the user can copy or delete.
- A schema change needs a migration; out of scope for this slice.
