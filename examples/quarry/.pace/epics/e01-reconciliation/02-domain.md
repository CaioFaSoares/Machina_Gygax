---
step: 02-domain
epic: e01-reconciliation
status: done
human_check: done
---

# 02 — Domain

## Decisions proposed
| Id | Title | Path | Status |
| --- | --- | --- | --- |
| D001 | Reconcile with the Python standard library | `docs/decisions/accepted/D001-stdlib.md` | accepted |
| D002 | Treat a mismatch as a report, not a failure by default | `docs/decisions/accepted/D002-report-not-fail.md` | accepted |

## Glossary
| Term | Definition | Not this |
| --- | --- | --- |
| Extract | The CSV produced by the procurement process. | The reference list. |
| Reference | The expected list used for comparison. | A second extract. |
| Mismatch | A difference in count, key or amount between the two. | A data-entry error. |
| Report hash | A SHA-256 of the canonical report body. | A hash of the source files. |

## Data contracts
Both CSVs have `id`, `supplier` and `amount`. `id` is the join key. `amount` is parsed as a decimal with two
places; a difference greater than `0.01` is a mismatch. Duplicate ids are reported, not collapsed.

## Consequences
- The report is deterministic: the same inputs produce the same hash.
- A malformed CSV fails with a named missing column, not a silent zero.
