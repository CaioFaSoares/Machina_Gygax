---
step: 07-handoff
sprint: s01-ticket-intake
status: done
human_check: done
---

# 07 — Handoff

## Where it stopped
The sprint is closed. The API has three routes and a validation path; the smoke script proves the flow from a
cold start. The next decision is persistence, not more routes.

## What is proven
| Criterion | Evidence | Date |
| --- | --- | --- |
| 1 | `python3 -m unittest discover -s app/tests -v` → 4 passed; `python3 app/scripts/smoke.py` → `health: 200 ok` | 2026-11-10 |
| 2 | `python3 app/scripts/smoke.py` → `create: 201 T-001` | 2026-11-10 |
| 3 | `python3 app/scripts/smoke.py` → `list: contains the created ticket` | 2026-11-10 |
| 4 | `test_invalid_payload` passed; smoke `invalid: 400` | 2026-11-10 |
| 5 | smoke `4 passed, 0 failed`, exit 0 | 2026-11-10 |

## What is open
| Item | What would close it | Who |
| --- | --- | --- |
| Persistence for the next slice | a new decision, then a new spec | the owner |
| Pagination for the queue | a measured list size or a product decision | the owner |
| Authentication | a real deployment requirement | the owner |

## Decisions
- `docs/decisions/accepted/D001-http-service.md`
- `docs/decisions/accepted/D002-in-memory-store.md`
- `docs/decisions/_rejected/D003-postgres.md` (deferred, not forgotten)

## Traps
- The tests start a server per class; they share the store. A test that assumes an empty store will fail after
  another test creates a ticket.
- The smoke script must use an ephemeral port. A fixed port makes the verification flaky.
- `ThreadingHTTPServer` needs `daemon_threads = True` or a hung request can keep the process alive.

## Next concrete act
Write a new decision for the persistence mechanism, then a new sprint spec. Do not add a database to this
sprint; it is closed.

## What not to do
- Do not reopen this sprint to add persistence. Open a new one.
- Do not weaken the smoke script to make a future change pass.
- Do not mark the next epic delivered from the implementation alone; it needs its own gates.
