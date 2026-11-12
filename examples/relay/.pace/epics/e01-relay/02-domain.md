---
step: 02-domain
epic: e01-relay
status: done
human_check: done
---

# 02 — Domain

## Decisions proposed
| Id | Title | Path | Status |
| --- | --- | --- | --- |
| D001 | Use one JSON state file with atomic writes | `docs/decisions/accepted/D001-json-state.md` | accepted |
| D002 | Replay safety is declared per sub-step | `docs/decisions/accepted/D002-replay-safety.md` | accepted |

## Glossary
| Term | Definition | Not this |
| --- | --- | --- |
| Inbox | The ordered list of questions waiting for the worker. | A chat history. |
| Checkpoint | The record that a sub-step was applied. | A model summary. |
| Effect | A side effect that must happen once. | A log line. |
| Resume | Continue from the checkpoints after a reload. | Start over. |

## Data contracts
The state is a JSON object:

| Field | Shape | Meaning |
| --- | --- | --- |
| `inbox` | list of items with `id`, `question`, `done[]` | pending questions |
| `processed` | map `question:step -> effect_id` | applied sub-steps |
| `effects` | list of effect ids | the observable side effects |
| `next_id` | integer | the next question id |

## Consequences
- A resume is a read of `processed`, not a guess.
- A real external effect needs its own idempotency key; the simulation cannot provide it.
