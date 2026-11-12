---
epic: e01-reconciliation
title: a deterministic procurement reconciliation report
state: delivered
---

# e01 — reconciliation

## Observable result
A person can run one command and get a JSON report that explains the difference between the extract and the
reference: counts, sums, duplicate ids, missing keys and amount mismatches.

## Proof of delivery
`python3 quarry.py --input data/input.csv --reference data/reference.csv --out /tmp/report.json` writes a
report with the expected counts; `python3 -m unittest discover -s tests -v` passes.

## Non-goals
- A scheduler, a warehouse or a UI.
- Fuzzy matching.
- Automatic correction of the source.

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-baseline | the reconciliation engine and its fixtures | 01 and 02 approved |

## Open questions
| Question | What would close it | Who decides |
| --- | --- | --- |
| Which tolerance for an amount mismatch? | a product decision on rounding | the owner |
