# 4. In practice: four implementations, one method

The method is one thing; the implementations are four answers to "where does the unit of work live, and what
enforces the check?" The differences are informative because they show which parts are invariant and which
are local choices.

## 4.1 The four at a glance

| Example | Root | Form | Unit | State home | Machine gate |
| --- | --- | --- | --- | --- | --- |
| **Beacon** | `examples/beacon/` | Pipeline, epic → sprint | step file; ticket inside `04-tickets.md` | `.pace/epics/.../README.md`, `sprints/.../CONTEXT.md`, step frontmatter | deterministic checks + optional judge |
| **Quarry** | `examples/quarry/` | Pipeline, one sprint | step file; ticket inside `04-tickets.md` | same | deterministic checks + optional judge |
| **Pocket** | `examples/pocket/` | Pipeline, light | step file; one declared slice | same; `not-applicable` where the step does not pay | deterministic checks |
| **Relay** | `examples/relay/` | Pipeline + durable inbox | step file; ticket inside `04-tickets.md` | same, plus a checkpoint file | deterministic checks + optional judge |

The table already shows the invariant: every row has a **unit**, a **state home**, and a **check**. The shape
of each varies; none of the rows relies on a conversation as the state.

## 4.2 Beacon — the reference implementation

- **Epic asks once.** `01-grilling` and `02-domain` sit at the epic root; `03`–`07` sit at the sprint root. A
  sprint inherits the epic's decisions and spends its run on the slice.
- **Sprint `conditional` is a promise to an artifact, not a date.** The condition names something that must
  exist; `open` is the owner's act.
- **Steps are flat files.** No per-step directory when the step is one artifact.
- **Receipts live beside the scope** (`receipts.jsonl` at epic or sprint level), not in a global log.
- **The guard is field-level.** An agent can write the step card; it cannot write `human_check: done`.
- **The ticket loop measures the disk and runs the declared verification**, then asks the judge whether each
  criterion has observed execution. The judge never decides order or ownership.
- **The gate is advisory.** `no_findings` maps to "take the receipt to the owner", not to "done".

## 4.3 Quarry — data evidence

- **The unit is still a step file**, but the evidence is a reconciliation report: counts, sums, duplicate
  keys, missing keys, and an idempotency hash.
- **A data contract lives in `02-domain`.** Schema, key, null policy, retention and the forbidden fallbacks
  are decisions, not implementation details.
- **The review reads the report, not the code.** A pipeline that exits 0 while dropping rows has not passed.
- **The high rigor is a risk decision.** The failure mode is silent and delayed; the extra roles and the
  stricter evidence are justified by it.

## 4.4 Pocket — light rigor

- **The same grammar, smaller.** `02-domain`, `04-tickets` and `06-review` are `not-applicable` with a
  reason. The files stay; the work does not disappear.
- **The human gate remains.** The owner accepts the spec and the evidence. The gate is not a function of the
  number of roles.
- **A CLI command is the surface.** A real input and an exit code are stronger evidence than a suite of
  mocks.
- **The structure is proportional.** Three roles would be theater; two are honest.

The anti-pattern the example avoids: copying the high-rigor tree into a small project and calling the result
"process".

## 4.5 Relay — durability without autonomy

- **The state machine is the artifact.** An inbox, a checkpoint per step, a restart limit, and a replay-safety
  declaration per action.
- **The step cards do not change.** A durable teammate still produces the same artifacts and still stops at
  the same gates.
- **The gate is still the owner's.** Uptime grants nothing. A durable teammate can propose, execute inside its
  paths and report; it cannot approve.
- **Escalation is a guided question.** A teammate that cannot proceed puts state, options, default and
  consequence in its inbox owner's queue. Silence is not a status.

## 4.6 What is invariant, and what is local

| Element | Invariant? | Evidence |
| --- | --- | --- |
| Numbered sequence and one artifact per step | yes | all four examples |
| Contract with inputs/process/outputs/check | yes | Beacon, Quarry, Pocket, Relay |
| State derived from files | yes | the four `.pace/` trees |
| Human authority over the gated transition | yes | all; the tracker variant moves the gate, not the authority |
| Machine judge before the human | no | Beacon/Quarry/Relay; Pocket uses deterministic checks only |
| Receipts | no | Beacon/Quarry/Relay; Pocket records in the card |
| Epic/sprint split | no | Beacon/Quarry; Pocket is one slice; Relay is one sprint |
| Field-level write guard | no | Beacon; earlier generations rely on the contract |
| Ticket loop with measured verification | no | Beacon/Quarry/Relay; Pocket is a single slice |

The invariant core is smaller than any single implementation. Porting Beacon wholesale imports choices that
belong to Beacon's scale (web, multi-sprint, protected paths), not to the method.

## 4.7 What the implementations prove

- **The method is executable by people who did not invent it.** The examples are written as if a new
  maintainer had to continue them; the handoffs and receipts are the evidence.
- **The executors are replaceable; the artifacts are not.** When a CLI or a skill is missing, the step can
  still run under the contract and human conduction, and the card records it.
- **The gate is the part that changes generation to generation.** A deterministic checker, a judge and a hook
  are different answers to the same boundary. The artifact shape stayed stable while the enforcement moved.

**Next:** [`05-limits.md`](05-limits.md).
