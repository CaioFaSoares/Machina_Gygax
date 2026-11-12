# AGENTS.md — Beacon

Synthetic example. It exists to show the method, not a real delivery.

## What this is
A client can open a support ticket, list tickets and see the service is healthy.

## Where each fact lives
- Status: `.pace/` (frontmatter and folder). Never a status table.
- Product: `docs/product.md`
- Decisions: `docs/decisions/` — the folder is the status.
- Process: `docs/PROCESS.md`
- Evidence: `.pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/05-implementation.md`
- Handoff: `.pace/handovers/2026-11-10-ticket-intake.md`
- Code: `app/`

## What an agent may do
- Read the repository and propose artifacts.
- Implement only authorized tickets, inside the files the ticket names.
- Run the declared verification and record the command and observed result.
- Ask one bounded question when a decision is missing.

## What an agent may not do
- Write `human_check: done`, `status: done`, `state: delivered` or close an issue.
- Edit `.pace/`, `.omp/`, accepted decisions, the decision log, `AGENTS.md`, `docs/product.md` or
  `docs/glossary.md`.
- Invent a decision, requirement, path or candidate.
- Commit, push, tag or release.
- Switch runtime or toolchain when something is missing. Block and name what is missing.
- Declare a criterion proven from reading only.

## Evidence
`reading` is not `execution`. Every claim that something works carries the exact command and the observed
result, or a user action with the observed outcome.

## Privacy
The example handles no real data. Do not add a real customer record to the repository.

## State of the work
The position is derived from the tree. Run:

```sh
python3 ../../tools/icm_status.py --root . status
```
