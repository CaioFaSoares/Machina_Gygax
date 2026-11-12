# Quarry — data evidence

**Synthetic example.** It exists to show the method, not a real procurement dataset.

Quarry reconciles a procurement extract against a reference list. It is the data example: the proof is a
count, a sum, a set difference and a hash, not "the job ran".

## Run

From `examples/quarry/`:

```sh
python3 -m unittest discover -s tests -v
python3 quarry.py --input data/input.csv --reference data/reference.csv --out /tmp/quarry-report.json
python3 -c 'import json; d=json.load(open("/tmp/quarry-report.json")); print(json.dumps(d, indent=2))'
```

The fixtures are intentionally dirty:

- `A-4` appears twice in the input;
- `A-5` exists only in the reference;
- `A-3` has a different amount in each file.

## What to notice

| Artifact | What it demonstrates |
| --- | --- |
| `data/input.csv`, `data/reference.csv` | a fixture that exercises the difference paths |
| `quarry.py` | arithmetic in code; no model guess |
| `tests/test_quarry.py` | counts, sums, duplicates, missing keys, mismatches and hash stability |
| `03-spec.md` | each criterion names a command and an expected observation |
| `05-implementation.md` | evidence per criterion, including the observed counts |
| `06-review.md` | findings with a `file:line` and an outcome |
| `07-handoff.md` | the next act and the traps of the fixtures |

## The lesson

A pipeline that exits 0 while dropping rows has not passed. The report is the evidence: row counts, amount
sums, duplicate ids, missing keys, mismatched amounts and a deterministic hash. A model can read whether the
report explains a mismatch; it cannot count the rows.

## Status

The sprint is closed and the epic is delivered. Validate:

```sh
python3 ../../tools/icm_status.py --root . validate
python3 ../../tools/icm_gate.py --root . --step 05
```

## Receipts

`receipts.jsonl` is illustrative: it shows the verdict + owner decision shape with plausible hashes. Run
`python3 ../../tools/icm_gate.py --root . --step 05 --write` to append a real deterministic receipt.

## What is intentionally missing

- A scheduler, a warehouse and a UI.
- Fuzzy supplier matching.
- Automatic correction of the source.
- A production deployment.
