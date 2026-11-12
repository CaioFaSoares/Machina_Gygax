# PROCESS — Quarry

Synthetic example. The normative grammar is `../../../methodology/05-icm.md`.

## Steps

| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the owner recognizes the decisions as theirs | the owner |
| 02-domain | ADRs + glossary + data contract | terms and consequences | the owner |
| 03-spec | numbered criteria + implementation target | scope, proof, forbidden fallbacks | the owner |
| 04-tickets | vertical slices + owners + edges | granularity and blocks | the owner |
| 05-implementation | code + evidence per criterion | the real data path was exercised | the owner |
| 06-review | verdicts + handling | accepts the handling of findings | the owner |
| 07-handoff | passage without the conversation | resumable | the owner |

## Status
The enums and the owner-only transitions are the same as in `../../../methodology/05-icm.md` §5.5.

## Decisions
`docs/decisions/_proposed/` → `accepted/` or `_rejected/`; the folder is the status. One decision per file.

## Evidence
`python3 -m unittest discover -s tests -v` and the reconciliation CLI. A count is evidence only when the
command that produced it and the observed output are recorded.

## Status home
`.pace/` only. Do not mirror status in a second tracker.

## Escalation
If a column, a fixture or a decision is missing, block and name it. Do not guess a schema.
