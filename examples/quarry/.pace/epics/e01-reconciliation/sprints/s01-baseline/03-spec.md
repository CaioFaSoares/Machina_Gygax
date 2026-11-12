---
step: 03-spec
sprint: s01-baseline
status: done
human_check: done
---

# 03 — Spec

## Implementation target
- Root: `quarry.py`, `tests/`, `data/`
- Runtime: `python3 3.10+`
- Persistence: `JSON report file; no database`
- Toolchain: `python3 -m unittest discover -s tests -v`
- Forbidden fallbacks: `no pandas, no network, no database`
- Verification: `python3 -m unittest discover -s tests -v && python3 quarry.py --input data/input.csv --reference data/reference.csv --out /tmp/quarry-report.json`

## Acceptance criteria
1. The CLI writes a JSON report with the input and reference row counts and amount sums. Proof: `python3 quarry.py --input data/input.csv --reference data/reference.csv --out /tmp/quarry-report.json` → `input.rows == 5` and `input.amount_sum == 1025.75`.
2. Duplicate ids and missing keys are reported. Proof: the same command → `input.duplicate_ids == ["A-4"]`, `missing_in_reference == ["A-4"]`, `missing_in_input == ["A-5"]`.
3. Amount mismatches report the id and both values. Proof: the same command → `mismatched_amounts == [{"id":"A-3","input":75.25,"reference":70.0}]`.
4. Re-running the same inputs produces the same `report_hash`. Proof: run the command twice and compare the hashes.
5. The test module passes. Proof: `python3 -m unittest discover -s tests -v` → 5 tests passed.

## Decisions cited
- `docs/decisions/accepted/D001-stdlib.md`
- `docs/decisions/accepted/D002-report-not-fail.md`

## Out of scope
- A scheduler, a warehouse or a UI.
- Fuzzy matching and automatic correction.
- A production deployment.
