# AGENTS.md — Quarry

Synthetic example. It exists to show the method, not a real procurement dataset.

## What this is
A reproducible reconciliation report: row counts, amount sums, duplicate ids, missing keys and amount
mismatches between an extract and a reference list.

## Where each fact lives
- Status: `.pace/` (frontmatter and folder).
- Product: `docs/product.md`
- Decisions: `docs/decisions/` — the folder is the status.
- Process: `docs/PROCESS.md`
- Evidence: `.pace/epics/e01-reconciliation/sprints/s01-baseline/05-implementation.md`
- Code: `quarry.py`, `tests/`, `data/`

## What an agent may do
- Read the repository and propose artifacts.
- Implement only authorized tickets, inside the files the ticket names.
- Run the declared verification and record the command and observed result.

## What an agent may not do
- Write `human_check: done`, `status: done`, `state: delivered` or close an issue.
- Edit `.pace/`, accepted decisions, the decision log, `AGENTS.md` or `docs/product.md`.
- Invent a decision, requirement, path or candidate.
- Commit, push, tag or release.
- Switch runtime or toolchain when something is missing. Block and name what is missing.
- Declare a criterion proven from reading only.

## Evidence
A count, a sum or a set difference is code. Do not ask a model to do arithmetic. Every claim about the report
carries the command and the observed result.

## Privacy
The data is synthetic. Do not add a real supplier extract to the repository.

## State of the work
```sh
python3 ../../tools/icm_status.py --root . status
```
