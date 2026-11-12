---
step: 01-grilling
epic: e01-bookmarks
status: done
human_check: done
---

# 01 — Grilling

## Context and sources
- `docs/product.md`
- The owner's statement: "I want my reading list in one command, on this machine."

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | The surface is a CLI. | owner, grilling | no UI, no server |
| 2 | Store bookmarks in SQLite. | owner, grilling | D001; one local file |
| 3 | Four commands: add, list, search, remove. | owner, grilling | the first slice is explicit |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |
| 1 | A browser extension | a second surface before the CLI works |
| 2 | Cloud sync | accounts and conflict resolution are out of scope |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |
| 1 | Should tags be a separate table? | a real multi-tag need | the owner |

## Non-goals
- Sync, accounts, sharing.
- Full-text ranking.
