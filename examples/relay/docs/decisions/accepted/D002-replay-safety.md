# D002 — Replay safety is declared per sub-step

- **Date:** 2026-11-08
- **Origin:** grilling decision 2; resume must not duplicate an effect.
- **Status:** proposed (the folder is the status)

## Context
A restart can happen between an effect and the write that records it. The simulation needs a rule that makes a
resume safe without a distributed transaction.

## Options considered
1. **A processed set keyed by `question:step`** — a sub-step runs at most once.
2. **An append-only effect log read on resume** — more general, more code.
3. **Blind retry** — simple, but duplicates the effect.

## Decision
A `processed` map keyed by `question:step`; `_apply` is a no-op when the key exists.

## Consequences
- A resume after a reload does not duplicate an effect.
- The guarantee is per sub-step, not per external call; a real side effect needs its own idempotency key.
