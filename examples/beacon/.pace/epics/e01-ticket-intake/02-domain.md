---
step: 02-domain
epic: e01-ticket-intake
status: done
human_check: done
---

# 02 — Domain

## Decisions proposed
| Id | Title | Path | Status |
| --- | --- | --- | --- |
| D001 | Use a Python standard-library HTTP service | `docs/decisions/accepted/D001-http-service.md` | accepted |
| D002 | Keep the first slice in memory | `docs/decisions/accepted/D002-in-memory-store.md` | accepted |
| D003 | Use PostgreSQL for the first slice | `docs/decisions/_rejected/D003-postgres.md` | rejected |

## Glossary
| Term | Definition | Not this |
| --- | --- | --- |
| Ticket | One support request with an id, a title, a body and a status. | A chat message. |
| Queue | The list returned by `GET /tickets`. | A message broker. |
| Open | A ticket that is not resolved. | Any record in the store. |

## Data contracts
A ticket is a JSON object with `id` (string, `T-NNN`), `title` (non-empty string), `body` (non-empty string)
and `status` (string, `open` at creation). The store is in memory; there is no migration.

## Consequences
- The API is the surface; a UI is out of scope.
- A restart loses data; the smoke script creates its own ticket.
