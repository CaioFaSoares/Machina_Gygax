---
step: 04-tickets
sprint: s01-ticket-intake
status: done
human_check: done
---

# 04 — Tickets

## s01-t01 — API routes and validation

- **Owner:** 42-implementation
- **Covers:** 1, 2, 3, 4
- **Done when:** the four API behaviors are exercised by the test module and the smoke script.
- **Blocked by:** —
- **Files:**
  - `app/server.py`
  - `app/tests/test_api.py`

## s01-t02 — cold-start smoke proof

- **Owner:** 42-implementation
- **Covers:** 5
- **Done when:** `python3 app/scripts/smoke.py` exits 0 and prints four passed checks.
- **Blocked by:** s01-t01
- **Files:**
  - `app/scripts/smoke.py`
  - `app/README.md`

## Coverage check
| Criterion | Ticket |
| --- | --- |
| 1 | s01-t01 |
| 2 | s01-t01 |
| 3 | s01-t01 |
| 4 | s01-t01 |
| 5 | s01-t02 |
