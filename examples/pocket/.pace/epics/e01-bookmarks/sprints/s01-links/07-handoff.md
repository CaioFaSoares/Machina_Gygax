---
step: 07-handoff
sprint: s01-links
status: done
human_check: done
---

# 07 — Handoff

## Where it stopped
The four commands and their tests are done. The sprint is closed; the epic is delivered.

## What is proven
| Criterion | Evidence | Date |
| --- | --- | --- |
| 1 | `add` printed `1` | 2026-11-07 |
| 2 | `list` printed the Example row | 2026-11-07 |
| 3 | `search reading` returned the row; `search missing` returned none | 2026-11-07 |
| 4 | `remove 1` printed `removed`; the second run exited 1 | 2026-11-07 |

## What is open
| Item | What would close it | Who |
| --- | --- | --- |
| Multiple tags | a real multi-tag need | the owner |
| Import/export | a migration need | the owner |
| Schema migration | a second schema change | the owner |

## Decisions
- `docs/decisions/accepted/D001-sqlite.md`

## Traps
- The default database is `pocket.db` in the current directory. Use `--db` in tests and scripts.
- `remove` is destructive and has no confirmation. Do not point it at a real database by accident.
- The schema is created on connect; a future column needs a migration, not a silent `ALTER`.

## Next concrete act
Add one real bookmark to a scratch database and use the CLI for a week. If multiple tags are needed, write a
new decision and a new sprint.

## What not to do
- Do not add sync or accounts to this sprint; it is closed.
- Do not weaken the tests to make a new feature pass.
