---
step: 06-review
sprint: s01-ticket-intake
status: done
human_check: done
---

# 06 — Review

## Verdict
`agree` — all five criteria have an executed command and an observed result; the only findings are scope notes,
not defects.

## Findings
| # | Finding | Evidence (`file:line`, command or observation) | Outcome |
| --- | --- | --- | --- |
| 1 | The store is in memory, so the list resets on restart. | `app/server.py:22` (`TicketStore`) | Accepted; D002. The smoke script creates its own ticket. |
| 2 | `POST /tickets` accepts extra fields silently. | `app/server.py:77` | Accepted for the example; no criterion asks for rejection of unknown fields. |
| 3 | There is no authentication. | `app/server.py` has no auth check | Accepted; out of scope in `03-spec.md`. |
| 4 | The test suite uses one server per class, so tests share state. | `app/tests/test_api.py:12` | Fixed by making each test tolerant of prior tickets; no test depends on an empty store. |

## Criteria check
| Criterion | Proven? | Evidence |
| --- | --- | --- |
| 1 | yes | `test_health` and smoke `health: 200 ok` |
| 2 | yes | smoke `create: 201 T-001` |
| 3 | yes | smoke `list: contains the created ticket` |
| 4 | yes | `test_invalid_payload` and smoke `invalid: 400` |
| 5 | yes | smoke `4 passed, 0 failed`, exit 0 |

## What the reviewer did not do
The reviewer did not patch the code. Finding 4 was handled by the implementer; the reviewer re-ran the
verification after the change.
