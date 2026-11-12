---
step: 07-handoff
sprint: s01-baseline
status: done
human_check: done
---

# 07 — Handoff

## Where it stopped
The baseline report is closed. The CLI produces a deterministic JSON report from the two fixtures in `data/`.

## What is proven
| Criterion | Evidence | Date |
| --- | --- | --- |
| 1 | `quarry.py` output: rows 5, sum 1025.75 | 2026-11-06 |
| 2 | output: duplicate `A-4`, missing `A-5` | 2026-11-06 |
| 3 | output: A-3 75.25 vs 70.0 | 2026-11-06 |
| 4 | two runs, same `report_hash` | 2026-11-06 |
| 5 | `python3 -m unittest discover -s tests -v` → 5 passed | 2026-11-06 |

## What is open
| Item | What would close it | Who |
| --- | --- | --- |
| Amount tolerance | a product decision on rounding | the owner |
| Supplier-level totals | a real reporting need | the owner |
| Atomic report write | a scheduled-job requirement | the owner |

## Decisions
- `docs/decisions/accepted/D001-stdlib.md`
- `docs/decisions/accepted/D002-report-not-fail.md`

## Traps
- The `amount` is parsed as a float with two places. A value with more decimals is rounded; do not compare
  against an unrounded source.
- The report hash covers the canonical report body, not the raw CSV bytes. The same rows in a different order
  produce the same counts but a different hash only if the body differs.
- The fixtures are intentionally dirty: A-4 is duplicated, A-5 is missing, A-3 differs. Do not "clean" them
  without updating the evidence.

## Next concrete act
Decide the amount tolerance and write a new spec for supplier-level totals. Do not add a scheduler to this
sprint.

## What not to do
- Do not replace the fixtures with clean data; the example would stop exercising the difference paths.
- Do not weaken `--fail-on-mismatch` or the tests to make a new change pass.
- Do not mark the next epic delivered from the implementation alone.
