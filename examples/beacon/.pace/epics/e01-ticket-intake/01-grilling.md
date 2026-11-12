---
step: 01-grilling
epic: e01-ticket-intake
status: done
human_check: done
---

# 01 — Grilling

## Context and sources
- `docs/product.md` (the result and the non-goals).
- The owner's statement: "a support agent should not need a spreadsheet to know what is open."

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | The first slice is an HTTP API with three routes. | owner, grilling | the proof is a real request/response |
| 2 | The first slice keeps tickets in memory. | owner, grilling | a restart loses data; stated in the spec |
| 3 | Validation returns 400 with a message. | owner, grilling | the client can correct the request |
| 4 | The smoke script is part of the delivery. | owner, grilling | a human can replay the flow |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |
| 1 | A UI for the first slice | the API is enough to prove the flow |
| 2 | PostgreSQL now | adds a service before the flow is proven (D003) |
| 3 | Authentication | no real user data in the example |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |
| 1 | Which persistence mechanism for the next slice? | a new decision after this slice | the owner |
| 2 | Should the queue be paginated? | a measured list size | the owner |

## Non-goals
- Attachments, notifications, search.
- A frontend.
- A deployment pipeline.
