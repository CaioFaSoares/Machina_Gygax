# Pocket — light rigor, same gate

**Synthetic example.** It exists to show the method, not a real product.

Pocket is a personal bookmark CLI: `add`, `list`, `search` and `remove`, backed by SQLite. It is the light
example: one owner, one slice, no judge, no receipts, no independent reviewer — and the human gate remains.

## Run

From `examples/pocket/`:

```sh
python3 -m unittest discover -s tests -v
python3 pocket.py --db /tmp/pocket.db add https://example.com --title Example --tag reading
python3 pocket.py --db /tmp/pocket.db list
python3 pocket.py --db /tmp/pocket.db search reading
python3 pocket.py --db /tmp/pocket.db remove 1
```

## What to notice

| Artifact | What it demonstrates |
| --- | --- |
| `AGENTS.md` | a short routing file; the same permissions at a smaller scale |
| `docs/PROCESS.md` | `02`, `04` and `06` are `not-applicable` with a reason |
| `01-grilling.md` | three decisions, two discards, one open question |
| `03-spec.md` | four criteria, each with a command and an expected result |
| `05-implementation.md` | four evidence rows; a real CLI sequence |
| `07-handoff.md` | the next act and the traps |
| no `receipts.jsonl` | light rigor does not pay for a judge or receipts |

## The lesson

The structure is proportional. Three roles would be theater here; two are honest. `not-applicable` is not a
skip: the file stays and says why. The gate that matters — the owner's read of the spec and the evidence — is
still there.

## Status

The sprint is closed and the epic is delivered. Validate:

```sh
python3 ../../tools/icm_status.py --root . validate
python3 ../../tools/icm_gate.py --root . --step 05
```

## What is intentionally missing

- A judge and receipts (light rigor).
- An independent reviewer.
- Multiple tags, import/export and sync.
- A schema migration path.
