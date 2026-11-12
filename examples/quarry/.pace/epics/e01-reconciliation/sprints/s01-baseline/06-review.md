---
step: 06-review
sprint: s01-baseline
status: done
human_check: done
---

# 06 — Review

## Verdict
`agree` — every criterion has a command and an observed result; the open items are product decisions, not
defects.

## Findings
| # | Finding | Evidence (`file:line`, command or observation) | Outcome |
| --- | --- | --- | --- |
| 1 | Amounts are parsed as floats; a value with more than two decimals is rounded. | `quarry.py:53` (`parse_amount`) | Accepted; the data contract says two places. A future decision can move to `Decimal`. |
| 2 | A duplicate id is reported but the report does not say which row is canonical. | `quarry.py:58` (`duplicates`) | Accepted; the report is descriptive, not corrective. |
| 3 | The CLI creates the report file with `Path.write_text`, which is not atomic. | `quarry.py:99` | Accepted for a local report; a scheduled job should write to a temp file and rename. |

## Criteria check
| Criterion | Proven? | Evidence |
| --- | --- | --- |
| 1 | yes | CLI output: rows 5, sum 1025.75 |
| 2 | yes | CLI output: duplicates `['A-4']`, missing `['A-5']` |
| 3 | yes | CLI output: mismatch A-3 75.25 vs 70.0 |
| 4 | yes | two runs, same `report_hash` |
| 5 | yes | 5 tests passed |

## What the reviewer did not do
The reviewer did not change the rounding or the file write. Both are recorded as accepted for the example; a
production decision would supersede them.
