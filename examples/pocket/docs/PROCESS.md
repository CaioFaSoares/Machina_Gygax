# PROCESS — Pocket

Synthetic example at **light** rigor. The normative grammar is `../../../methodology/05-icm.md`.

At this level, `02-domain`, `04-tickets` and `06-review` are `not-applicable` with a one-line reason. The files
stay; the work does not disappear. The human gate remains.

## Steps

| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the owner recognizes the decisions | the owner |
| 02-domain | `not-applicable`: one decision, recorded in `01` | — | — |
| 03-spec | criteria + target | scope and proof | the owner |
| 04-tickets | `not-applicable`: one declared slice | — | — |
| 05-implementation | code + evidence | the CLI path was exercised | the owner |
| 06-review | `not-applicable`: the owner re-ran the tests; no independent reviewer | — | — |
| 07-handoff | the next act and the traps | resumable | the owner |

## Status
The enums and the owner-only transitions are the same as in `../../../methodology/05-icm.md` §5.5.

## Evidence
`python3 -m unittest discover -s tests -v` and a real CLI command with a temp database.

## Status home
`.pace/` only.

## Escalation
If a dependency is missing, block and name it. Do not add a second runtime.
