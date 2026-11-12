# D001 — Use one JSON state file with atomic writes

- **Date:** 2026-11-08
- **Origin:** grilling decision 1; the simulation must survive a restart on one machine.
- **Status:** proposed (the folder is the status)

## Context
The durable pattern needs a state that survives a process exit. A database is unnecessary for a simulation,
but a partial write is a real failure to avoid.

## Options considered
1. **One JSON file with temp + rename** — readable, portable, atomic enough for the example.
2. **SQLite** — durable, but a schema and a transaction model for a toy.
3. **Append-only JSONL** — good for a journal, more code for the current state.

## Decision
Use a JSON object written to a temp file and renamed into place.

## Consequences
- The file is human-readable.
- Concurrent writers are out of scope; one process owns the state.
