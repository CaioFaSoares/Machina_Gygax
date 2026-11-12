# 2026-11-10 — ticket intake

## Session
- **Scope:** close `s01-ticket-intake` after the API and smoke verification passed.
- **Result:** sprint closed; epic delivered.

## What changed
- `app/server.py` — three routes, validation, in-memory store.
- `app/tests/test_api.py` — four tests against an ephemeral server.
- `app/scripts/smoke.py` — cold-start proof.
- `.pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/` — spec, tickets, evidence, review, handoff.

## What was verified
| Claim | Command or action | Observed result |
| --- | --- | --- |
| API behavior | `python3 -m unittest discover -s app/tests -v` | 4 tests passed |
| Cold-start flow | `python3 app/scripts/smoke.py` | 4 passed, 0 failed |

## What is open
- Persistence for the next slice; the owner writes the decision.
- Pagination; wait for a measured list size.

## Traps
- Tests share the store; do not assume an empty queue.
- Use an ephemeral port in any new script.

## Next prompt
"Write a decision for the persistence mechanism, then a new sprint spec. Do not reopen s01."
