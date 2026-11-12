---
step: 07-handoff
sprint: s01-durable-inbox
status: done
human_check: done
---

# 07 — Handoff

## Where it stopped
The durable inbox simulation is closed. The CLI can enqueue, step, reload, resume and report status without a
duplicate effect.

## What is proven
| Criterion | Evidence | Date |
| --- | --- | --- |
| 1 | `enqueue` printed `q001`; status showed one item | 2026-11-09 |
| 2 | `step` recorded `collect`; status showed `processed: 1` | 2026-11-09 |
| 3 | reload/resume: each effect id appeared once | 2026-11-09 |
| 4 | status JSON has `inbox`, `next`, `processed`, `effects` | 2026-11-09 |
| 5 | `python3 -m unittest discover -s tests -v` → 5 passed | 2026-11-09 |

## What is open
| Item | What would close it | Who |
| --- | --- | --- |
| Restart limit | a real crash loop or a policy decision | the owner |
| Idempotency for an external effect | a real integration with a key | the owner |
| Concurrent writers | a lease or a single-writer service | the owner |

## Decisions
- `docs/decisions/accepted/D001-json-state.md`
- `docs/decisions/accepted/D002-replay-safety.md`

## Traps
- The effect is recorded after it is applied; a crash in between is the documented boundary.
- The state file is read and written by one process. Two writers can lose an update.
- `resume` and `step` share the same path; a resume after a completed item is idle, not a duplicate.

## Next concrete act
Write a decision for the restart limit and for the idempotency key of the first real external effect. Do not
add a scheduler to this sprint.

## What not to do
- Do not claim the simulation is a production durable runtime.
- Do not add a network call and call it "the effect"; the idempotency key is the hard part.
- Do not mark the next epic delivered from the implementation alone.
