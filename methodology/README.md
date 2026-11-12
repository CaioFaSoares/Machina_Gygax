# methodology — how the harness and the owner work together

This region studies the **interaction model**: what the harness brings, what the owner brings, how work is
divided into regions rather than agent personalities, and how a team of agents is led, planned and kept
current. It is design thinking grounded in the examples in this repository, plus research where an outside
system states the same thing better.

It is deliberately separate from `../docs/` (what the system is) and `../omp/` (how the harness works). Here
the subject is the *shape of the collaboration*.

## The questions in this region

| # | Question | Where |
| --- | --- | --- |
| 0 | **The structure everything sits on** — the ICM folder grammar: levels, ids, cards, status machines, derivation, and who may turn each crank | [`05-icm.md`](05-icm.md) |
| 0a | **The machine gate** — how the check runs, records a receipt and is enforced, with annotated code | [`gates/README.md`](gates/README.md) |
| 0b | **The method as published** — origin, invariants, primitives, forms, state, implementations and limits | [`icm/README.md`](icm/README.md) |
| 0c | **Durable flows** — editable definitions, published versions, evidence-backed instances, delegated gates and recovery | [`durable_flows/README.md`](durable_flows/README.md) |
| 1 | **Guiding instead of asking from a blank page** — derive the question, the options and the proposal before the owner is interrupted | [`01-guiding.md`](01-guiding.md) |
| 2 | **Regions, not agents** — partition work like a development team, and switch a whole model group for a region in one operation | [`02-regions.md`](02-regions.md) |
| 3 | **Durable teammates** — how long-lived agents change the subagent model, the team lead and the knowledge base | [`04-durable-teams.md`](04-durable-teams.md) |
| 4 | **Harness²** — the outside research that treats the harness itself as the thing being optimized | [`03-harness2.md`](03-harness2.md) |

The gate directory is the worked example; the ICM directory is the research. The first is code you can
port, the second is the method the code serves.

## What we already know, in one table

| Observation | Where it comes from |
| --- | --- |
| A blank "what do you want?" costs the owner a full re-derivation; a derived panel costs one read | `tools/icm_status.py`; the panel shows step, gate, receipt and blockers |
| A question with a written artifact and bounded options gets a decision; an open question gets a paragraph | `examples/beacon/.pace/epics/e01-ticket-intake/01-grilling.md` |
| The harness must refuse to proceed rather than ask the owner to remember the rule | `examples/beacon/AGENTS.md`; `human_check: pending` blocks the next step |
| Candidates must be declared, never invented by the model | `examples/beacon/.pace/agents/`; the conductor restricts roles by step |
| Model choice per role does not scale; the preset does not reach `agentModelOverrides` | `../omp/02-configuration.md` |
| A region's engine and a region's contract are separable | `02-regions.md`; role files carry no model |
| A planned sprint is a projection of facts, not a second tracker | `docs/05-process.md` §5.7; `examples/beacon` |

## Reading order

1. [`05-icm.md`](05-icm.md) — the folder grammar; everything else assumes it.
2. [`icm/`](icm/README.md) — the general method: where it comes from, what it guarantees, where it loses.
3. [`gates/`](gates/README.md) — the machine half in code: declaration, runner, checks, receipts, enforcement.
4. [`01-guiding.md`](01-guiding.md) — the interaction contract; this is the one that changes daily behavior.
5. [`02-regions.md`](02-regions.md) — the org chart; this is the one that changes configuration and dispatch.
6. [`04-durable-teams.md`](04-durable-teams.md) — the long-lived version of both, and the knowledge base.
7. [`03-harness2.md`](03-harness2.md) — the outside research, for when the loop needs to improve itself.
8. [`durable_flows/`](durable_flows/README.md) — the generic workflow methodology, separated from the
   software-delivery preset.

## Non-goals

- Not a product spec, not a proposal, not a decision record. Nothing here is adopted by virtue of being written.
- Not a vendor comparison. The `../research/` directory holds that, and it is explicitly not a plan.
- No new vocabulary where an existing word works. "Region", "engine", "gate", "lead" are used with the
  meanings defined in `02-regions.md` and nowhere else.
