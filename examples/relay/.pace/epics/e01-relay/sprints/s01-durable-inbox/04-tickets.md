---
step: 04-tickets
sprint: s01-durable-inbox
status: done
human_check: done
---

# 04 — Tickets

## s01-t01 — inbox, checkpoint, resume and status

- **Owner:** 42-durable
- **Covers:** 1, 2, 3, 4
- **Done when:** the CLI persists the inbox, checkpoints each sub-step, resumes without duplication and reports status.
- **Blocked by:** —
- **Files:**
  - `relay.py`

## s01-t02 — restart and replay regression proof

- **Owner:** 42-durable
- **Covers:** 5
- **Done when:** `python3 -m unittest discover -s tests -v` passes with five tests, including the reload/resume case.
- **Blocked by:** s01-t01
- **Files:**
  - `tests/test_relay.py`

## Coverage check
| Criterion | Ticket |
| --- | --- |
| 1 | s01-t01 |
| 2 | s01-t01 |
| 3 | s01-t01 |
| 4 | s01-t01 |
| 5 | s01-t02 |
