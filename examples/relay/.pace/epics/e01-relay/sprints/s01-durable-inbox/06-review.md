---
step: 06-review
sprint: s01-durable-inbox
status: done
human_check: done
---

# 06 — Review

## Verdict
`agree` — the restart path is exercised, the effect count is stable, and the open items are production
concerns, not defects.

## Findings
| # | Finding | Evidence (`file:line`, command or observation) | Outcome |
| --- | --- | --- | --- |
| 1 | A crash between an external effect and the state write can still duplicate that effect. | `relay.py:43` (`_apply` writes after the effect) | Accepted; the simulation documents the boundary. A real effect needs an idempotency key. |
| 2 | There is no restart limit. | `relay.py` has no counter | Accepted; no crash loop exists in the simulation. The durable-teammate doc says a real runtime needs one. |
| 3 | One process owns the state; two writers would race. | `relay.py:29` (`save` temp + rename) | Accepted; one authority is a stated invariant. |

## Criteria check
| Criterion | Proven? | Evidence |
| --- | --- | --- |
| 1 | yes | `enqueue` printed `q001`; status showed one item |
| 2 | yes | `step` recorded `collect`; status showed `processed: 1` |
| 3 | yes | reload/resume kept each effect once |
| 4 | yes | status JSON has the four fields |
| 5 | yes | 5 tests passed |

## What the reviewer did not do
The reviewer did not add a restart limit or an idempotency key. Both are recorded as production concerns; the
simulation's boundary is explicit.
