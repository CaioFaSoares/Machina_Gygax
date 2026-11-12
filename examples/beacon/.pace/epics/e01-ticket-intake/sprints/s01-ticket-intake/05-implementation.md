---
step: 05-implementation
sprint: s01-ticket-intake
status: done
human_check: done
---

# 05 — Implementation

## Summary
`app/server.py` implements the three routes and the validation path with a standard-library
`ThreadingHTTPServer`. `app/tests/test_api.py` exercises the routes against an ephemeral server.
`app/scripts/smoke.py` starts a cold server and checks the flow from the outside.

## Evidence
| Criterion | Command or action | Observed result | Date |
| --- | --- | --- | --- |
| 1 | `python3 -m unittest discover -s app/tests -v` | 4 tests passed, including `test_health` | 2026-11-10 |
| 1 | `python3 app/scripts/smoke.py` | `ok   health: 200 ok` | 2026-11-10 |
| 2 | `python3 app/scripts/smoke.py` | `ok   create: 201 T-001` | 2026-11-10 |
| 3 | `python3 app/scripts/smoke.py` | `ok   list: contains the created ticket` | 2026-11-10 |
| 4 | `python3 -m unittest discover -s app/tests -v` | `test_invalid_payload` passed; `ok   invalid: 400` | 2026-11-10 |
| 5 | `python3 app/scripts/smoke.py` | `4 passed, 0 failed`; exit code 0 | 2026-11-10 |

## Files changed
- `app/server.py`
- `app/tests/test_api.py`
- `app/scripts/smoke.py`
- `app/README.md`

## Left out
- A durable store; D003 is deferred to the next slice.
- Authentication and pagination.

## Blockers
None.

## Notes
The server uses an ephemeral port in tests and in the smoke script, so the verification does not depend on a
free fixed port.
