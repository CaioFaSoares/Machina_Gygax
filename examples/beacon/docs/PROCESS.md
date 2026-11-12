# PROCESS — Beacon

Synthetic example. The normative grammar is `../../../methodology/05-icm.md`.

## Steps

| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the owner recognizes the decisions as theirs | the owner |
| 02-domain | ADRs + glossary | terms and consequences | the owner |
| 03-spec | numbered criteria + implementation target | scope, proof, forbidden fallbacks | the owner |
| 04-tickets | vertical slices + owners + edges | granularity and blocks | the owner |
| 05-implementation | code + evidence per criterion | the real path was exercised | the owner |
| 06-review | verdicts + handling | accepts the handling of findings | the owner |
| 07-handoff | passage without the conversation | resumable | the owner |

## Status
- epic: `proposed → in-progress → delivered`
- sprint: `conditional → open → in-progress → review → closed`
- step: `open → in-progress → review → done`, with `human_check: pending → done`
- issue: `open → in-progress → review → closed`

Only the owner turns `delivered`, `open|closed`, `human_check: done` and `closed`. The agent may move a step
to `review`.

## Decisions
`docs/decisions/_proposed/` → `accepted/` or `_rejected/`; the folder is the status. One decision per file.
A rejected decision keeps a `## Reason`; an accepted decision is superseded, never edited in its merit.

## Evidence
`python3 -m unittest discover -s app/tests -v` and `python3 app/scripts/smoke.py`.

A criterion is proven by an executed command and its observed result, or by a user action and its observed
outcome. Reading is not execution.

## Status home
`.pace/` only. Do not mirror status in a second tracker.

## Escalation
If a tool, credential or decision is missing, block and name it. Do not substitute a different runtime or
widen the scope.
