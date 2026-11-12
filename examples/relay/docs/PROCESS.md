# PROCESS — Relay

Synthetic example at **high** rigor. The normative grammar is `../../../methodology/05-icm.md`.

## Steps

| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the owner recognizes the decisions | the owner |
| 02-domain | ADRs + glossary + state contract | terms and consequences | the owner |
| 03-spec | numbered criteria + implementation target | scope and proof | the owner |
| 04-tickets | vertical slices + owners + edges | granularity and blocks | the owner |
| 05-implementation | code + evidence | the restart path was exercised | the owner |
| 06-review | verdicts + handling | accepts the handling of findings | the owner |
| 07-handoff | passage without the conversation | resumable | the owner |

## Status
The enums and the owner-only transitions are the same as in `../../../methodology/05-icm.md` §5.5.

## Decisions
`docs/decisions/_proposed/` → `accepted/` or `_rejected/`; the folder is the status.

## Evidence
`python3 -m unittest discover -s tests -v` and a CLI sequence that includes a save/reload/resume.

## Status home
`.pace/` only.

## Escalation
If a step cannot proceed, it returns to the inbox owner with the state, the options and the default. Silence is
not a status.
