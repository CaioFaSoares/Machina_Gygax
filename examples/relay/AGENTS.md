# AGENTS.md — Relay

Synthetic example. It exists to show the durable-teammate pattern, not a production runtime.

## What this is
A durable inbox simulation: enqueue a question, process it in sub-steps, checkpoint after each step, survive a
restart, and resume without duplicating an effect.

## Where each fact lives
- Status: `.pace/` (frontmatter and folder).
- Product: `docs/product.md`
- Decisions: `docs/decisions/` — the folder is the status.
- Process: `docs/PROCESS.md`
- Evidence: `.pace/epics/e01-relay/sprints/s01-durable-inbox/05-implementation.md`
- Code: `relay.py`, `tests/`

## What an agent may do
- Implement only authorized tickets, inside the files the ticket names.
- Run the declared verification and record the command and observed result.

## What an agent may not do
- Write `human_check: done`, `status: done`, `state: delivered`.
- Edit `.pace/`, accepted decisions, the decision log, `AGENTS.md` or `docs/product.md`.
- Add a scheduler, a network service or a database.
- Commit, push or release.
- Declare a criterion proven from reading only.

## Evidence
`python3 -m unittest discover -s tests -v` and the CLI sequence. A restart test is the proof for resume; a
prose description is not.

## Privacy
The state file is synthetic. Do not put a real question or a real research note in the example.

## State of the work
```sh
python3 ../../tools/icm_status.py --root . status
```
