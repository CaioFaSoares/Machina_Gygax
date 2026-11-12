---
epic: e01-relay
title: a durable inbox that resumes without duplicating an effect
state: delivered
---

# e01 — relay

## Observable result
A worker can enqueue a question, process it in sub-steps, restart, resume and show that each effect was applied
once.

## Proof of delivery
`python3 -m unittest discover -s tests -v` passes; a CLI sequence enqueues, steps, saves, reloads and resumes
without a duplicate effect.

## Non-goals
- A real model call or a network service.
- A scheduler, a queue broker or a database.
- Multi-user access and credentials.
- A UI.

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-durable-inbox | the inbox, checkpoint, resume and status | D001 and D002 accepted |
