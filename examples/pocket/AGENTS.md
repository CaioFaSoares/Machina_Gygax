# AGENTS.md — Pocket

Synthetic example. It exists to show the method at light rigor, not a real product.

## What this is
A person can save a bookmark, list bookmarks, search them and remove one, from a local CLI.

## Where each fact lives
- Status: `.pace/` (frontmatter and folder).
- Product: `docs/product.md`
- Decision: `docs/decisions/accepted/D001-sqlite.md`
- Process: `docs/PROCESS.md`
- Evidence: `.pace/epics/e01-bookmarks/sprints/s01-links/05-implementation.md`
- Code: `pocket.py`, `tests/`

## What an agent may do
- Implement the single declared slice inside `pocket.py` and `tests/test_pocket.py`.
- Run the declared verification and record the command and observed result.

## What an agent may not do
- Write `human_check: done`, `status: done`, `state: delivered`.
- Edit `.pace/`, the accepted decision, `AGENTS.md` or `docs/product.md`.
- Add a feature outside the spec.
- Commit, push or release.
- Declare a criterion proven from reading only.

## Evidence
`python3 -m unittest discover -s tests -v` and a real CLI invocation. A passing test is not proof of a
different criterion.

## Privacy
The database is local. Do not add a real browsing history to the repository.

## State of the work
```sh
python3 ../../tools/icm_status.py --root . status
```
