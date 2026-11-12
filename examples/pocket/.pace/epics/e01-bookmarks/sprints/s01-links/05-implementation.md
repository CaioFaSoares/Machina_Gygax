---
step: 05-implementation
sprint: s01-links
status: done
human_check: done
---

# 05 — Implementation

## Summary
`pocket.py` implements `add`, `list`, `search` and `remove` over a local SQLite database.
`tests/test_pocket.py` covers the insert, the query, the removal, the invalid input and the CLI entry point.

## Evidence
| Criterion | Command or action | Observed result | Date |
| --- | --- | --- | --- |
| 1 | `python3 pocket.py --db /tmp/p.db add https://example.com --title Example --tag reading` | `1` | 2026-11-07 |
| 2 | `python3 pocket.py --db /tmp/p.db list` | `1	Example	https://example.com	reading` | 2026-11-07 |
| 3 | `python3 pocket.py --db /tmp/p.db search reading` | the Example row; `search missing` returned no rows | 2026-11-07 |
| 4 | `python3 pocket.py --db /tmp/p.db remove 1` | `removed`; the second run printed `not found` and exited 1 | 2026-11-07 |

## Files changed
- `pocket.py`
- `tests/test_pocket.py`

## Left out
- Multiple tags per bookmark.
- Import/export.
- A schema migration path.

## Blockers
None.
