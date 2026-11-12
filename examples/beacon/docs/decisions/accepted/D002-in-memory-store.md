# D002 — Keep the first slice in memory

- **Date:** 2026-11-03
- **Origin:** grilling decision 2; persistence is out of scope for the first slice.
- **Status:** proposed (the folder is the status)

## Context
The first slice must prove the create/list flow. A database would add a migration, a driver and a cleanup
step without changing the flow under test.

## Options considered
1. **In-memory store** — no dependency, resets on restart, enough for the flow.
2. **SQLite** — standard library, but adds schema and file lifecycle.
3. **A JSON file** — simple, but concurrent writes and partial files are a distraction.

## Decision
Use an in-memory `TicketStore` with a monotonic id.

## Non-goals
- Durability, recovery, migration.
- Multi-process access.

## Consequences
- The smoke script must create its own ticket.
- A restart loses data; that is acceptable for the example and is stated in the spec.
