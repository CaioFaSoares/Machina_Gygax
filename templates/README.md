# templates — blank artifacts

Copy a template, fill it, and keep the result in the project tree. A template is a factory artifact: it is
blank, lives with other templates, and is never cited as evidence. A filled-in artifact is a product.

| Template | Destination | Notes |
| --- | --- | --- |
| [`AGENTS.md`](AGENTS.md) | project root | the routing file; keep it under ~60 lines |
| [`PROCESS.md`](PROCESS.md) | `docs/PROCESS.md` | the seven steps, owners and gates |
| [`agent-role.md`](agent-role.md) | `.pace/agents/<id>.md` or `.omp/agents/<id>.md` | a contract, not a persona |
| [`gates.json`](gates.json) | `.pace/gate/gates.json` | the declaration the runner and guard read |
| [`epic.md`](epic.md) | `.pace/epics/eNN-slug/README.md` | one observable result |
| [`sprint.md`](sprint.md) | `.pace/epics/eNN-slug/sprints/sNN-slug/CONTEXT.md` | one execution of the cycle |
| [`step-grilling.md`](step-grilling.md) | `01-grilling.md` | decisions, discards, open questions |
| [`step-domain.md`](step-domain.md) | `02-domain.md` | ADRs and glossary |
| [`step-spec.md`](step-spec.md) | `03-spec.md` | criteria + implementation target |
| [`step-tickets.md`](step-tickets.md) | `04-tickets.md` | vertical slices with owners and edges |
| [`step-implementation.md`](step-implementation.md) | `05-implementation.md` | evidence per criterion |
| [`step-review.md`](step-review.md) | `06-review.md` | findings and outcomes |
| [`step-handoff.md`](step-handoff.md) | `07-handoff.md` | resumable without the conversation |
| [`decision.md`](decision.md) | `docs/decisions/_proposed/DNNN-slug.md` | one decision per file |
| [`handoff.md`](handoff.md) | `.pace/handovers/YYYY-MM-DD-subject.md` | session passage |

## Rules

- A template that still contains `{placeholder}` is not an artifact. The gate's placeholder check exists for
  this.
- Do not copy a template's instructions into the filled artifact. The template is the schema; the artifact
  carries values.
- Do not delete a step that does not apply. Keep its file with `status: not-applicable` and one line of reason.
- Do not put a model, a provider or a credential in a role template. The model is environment.
- Do not put a status table in `AGENTS.md` or `PROCESS.md`. Status is derived from the tree.

## The smallest useful set

For a light project (Pocket): `AGENTS.md`, `PROCESS.md`, `epic.md`, `step-grilling.md`, `step-spec.md`,
`step-implementation.md`, `step-handoff.md`, `decision.md`.
For a standard project (Beacon): add `step-domain.md`, `step-tickets.md`, `step-review.md`, `agent-role.md`
and `gates.json`.
For a high-rigor project (Quarry): add the data contract to `step-domain.md` and a stricter `gates.json`.
