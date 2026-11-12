---
step: 05-implementation
sprint: s01-baseline
status: done
human_check: done
---

# 05 — Implementation

## Summary
`quarry.py` reads two CSVs with `csv.DictReader`, normalizes the three required columns, computes counts,
sums, duplicate ids, missing keys and amount mismatches, and writes a deterministic JSON report.
`tests/test_quarry.py` covers the counts, the differences, the hash and the CLI.

## Evidence
| Criterion | Command or action | Observed result | Date |
| --- | --- | --- | --- |
| 1 | `python3 quarry.py --input data/input.csv --reference data/reference.csv --out /tmp/quarry-report.json` | `input.rows 5`, `input.amount_sum 1025.75` | 2026-11-06 |
| 2 | `python3 -c 'import json; d=json.load(open("/tmp/quarry-report.json")); print(d["input"]["duplicate_ids"], d["missing_in_reference"], d["missing_in_input"])'` | `['A-4'] ['A-4'] ['A-5']` | 2026-11-06 |
| 3 | `python3 -c 'import json; d=json.load(open("/tmp/quarry-report.json")); print(d["mismatched_amounts"])'` | `[{'id': 'A-3', 'input': 75.25, 'reference': 70.0}]` | 2026-11-06 |
| 4 | run the CLI twice and compare `report_hash` | identical hashes (`0bfdaa688f7ac0dc…`) | 2026-11-06 |
| 5 | `python3 -m unittest discover -s tests -v` | 5 tests passed | 2026-11-06 |

## Files changed
- `quarry.py`
- `tests/test_quarry.py`
- `data/input.csv`
- `data/reference.csv`

## Left out
- Fuzzy supplier matching.
- Supplier-level totals.
- A scheduler or a UI.

## Blockers
None.
