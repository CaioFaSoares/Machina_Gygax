---
step: 04-tickets
sprint: s01-baseline
status: done
human_check: done
---

# 04 — Tickets

## s01-t01 — reconciliation engine and CLI

- **Owner:** 42-data
- **Covers:** 1, 2, 3, 4
- **Done when:** the CLI writes the report with the counts, sums, duplicates, missing keys, mismatches and hash.
- **Blocked by:** —
- **Files:**
  - `quarry.py`

## s01-t02 — fixtures and regression proof

- **Owner:** 42-data
- **Covers:** 5
- **Done when:** `python3 -m unittest discover -s tests -v` passes with five tests.
- **Blocked by:** s01-t01
- **Files:**
  - `tests/test_quarry.py`
  - `data/input.csv`
  - `data/reference.csv`

## Coverage check
| Criterion | Ticket |
| --- | --- |
| 1 | s01-t01 |
| 2 | s01-t01 |
| 3 | s01-t01 |
| 4 | s01-t01 |
| 5 | s01-t02 |
