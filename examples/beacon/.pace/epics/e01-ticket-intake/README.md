---
epic: e01-ticket-intake
title: a support agent can create and list tickets
state: delivered
---

# e01 — ticket intake

## Observable result
A support agent can create a ticket with a title and a body, list the queue, and see that the service is
healthy.

## Proof of delivery
`python3 app/scripts/smoke.py` exits 0 and prints four checks; `python3 -m unittest discover -s app/tests -v`
passes.

## Non-goals
- Authentication, roles, multi-tenant isolation.
- Attachments, notifications, search, pagination.
- A durable database or a UI.
- A deployment pipeline.

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-ticket-intake | one working API slice with a smoke script | 01 and 02 approved |

## Open questions
| Question | What would close it | Who decides |
| --- | --- | --- |
| Which persistence mechanism for the next slice? | a new decision after the flow is proven | the owner |
