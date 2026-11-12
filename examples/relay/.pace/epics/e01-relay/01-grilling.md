---
step: 01-grilling
epic: e01-relay
status: done
human_check: done
---

# 01 — Grilling

## Context and sources
- `docs/product.md`
- The owner's statement: "If it restarts mid-question, it must not do the side effect twice."

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | Use one JSON state file with atomic writes. | owner, grilling | D001; one process owns the state |
| 2 | Declare replay safety per sub-step. | owner, grilling | D002; resume checks `processed` |
| 3 | Two sub-steps: collect and synthesize. | owner, grilling | the checkpoint is testable |
| 4 | The owner decides; the teammate proposes and executes. | owner, grilling | no approval in the worker |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |
| 1 | A real model call | the pattern is the subject, not the model |
| 2 | A queue broker | a JSON inbox is enough for the simulation |
| 3 | Blind retry | it duplicates the effect |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |
| 1 | What is the restart limit? | a measured crash loop | the owner |
| 2 | Which external effects need an idempotency key? | a real integration | the owner |

## Non-goals
- A production runtime.
- Multi-user access.
