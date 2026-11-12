---
step: 03-spec
sprint: s01-durable-inbox
status: done
human_check: done
---

# 03 — Spec

## Implementation target
- Root: `relay.py`, `tests/`
- Runtime: `python3 3.10+`
- Persistence: `one JSON state file with atomic writes`
- Toolchain: `python3 -m unittest discover -s tests -v`
- Forbidden fallbacks: `no network, no database, no scheduler`
- Verification: `python3 -m unittest discover -s tests -v`

## Acceptance criteria
1. `enqueue` persists a question and prints its id. Proof: `python3 relay.py --state /tmp/r.json enqueue "compare two sources"` → `q001`; a reload shows one inbox item.
2. `step` applies one sub-step and records a checkpoint. Proof: `python3 relay.py --state /tmp/r.json step` → an item with `done: ["collect"]`; `status` shows `processed: 1`.
3. A resume after a reload does not duplicate an effect. Proof: save after one step, reload, `resume`, and compare the effect ids; each appears once.
4. `status` reports the inbox size, the next id, the processed count and the effects count. Proof: `python3 relay.py --state /tmp/r.json status` → a JSON object with `inbox`, `next`, `processed` and `effects`.
5. The test module passes. Proof: `python3 -m unittest discover -s tests -v` → 5 tests passed.

## Decisions cited
- `docs/decisions/accepted/D001-json-state.md`
- `docs/decisions/accepted/D002-replay-safety.md`

## Out of scope
- A real model call, a network service or a scheduler.
- Multi-user access and credentials.
- A UI.
