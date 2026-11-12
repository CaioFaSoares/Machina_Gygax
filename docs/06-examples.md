# 6. Four examples, one method

> **Synthetic.** Beacon, Quarry, Pocket and Relay are invented for this repository. They are not client
> deliveries, and they do not describe a private system. They exist to show how the same grammar bends to
> different delivery types, risks and team sizes.

The method is one thing; the examples are four answers to "where does the unit of work live, and what
enforces the check?" The differences are instructive because they show which parts are invariant and which
are local choices.

## 6.1 At a glance

| | **Beacon** | **Quarry** | **Pocket** | **Relay** |
| --- | --- | --- | --- | --- |
| What it is | customer support portal | procurement data reconciliation | personal bookmark CLI | durable research assistant |
| Delivery | web service | data pipeline | command-line tool | agent product |
| Rigor | standard | high | light | high |
| Unit of work | ticket inside `04-tickets.md` | ticket inside `04-tickets.md` | one slice | ticket inside `04-tickets.md` |
| State home | `.pace/` frontmatter | `.pace/` frontmatter | `.pace/` frontmatter | `.pace/` frontmatter |
| Machine gate | deterministic checks + optional judge | deterministic checks + optional judge | deterministic checks | deterministic checks + optional judge |
| Evidence | HTTP flow + unit tests | counts, sums, reconciliation, idempotency | CLI command + exit code | state machine + restart test |
| Roles | 3 (lead, reviewer, implementer) | 5 (lead, decision reviewer, architecture, data, delivery reviewer) | 2 (owner, implementer) | 4 (lead, reviewer, implementer, verifier) |
| What it teaches | the full cycle with a runnable surface | data evidence is not "the job ran" | how little structure a small project needs | durability does not grant authority |

The invariant across all four: **a unit, a state home, and a check**. The shape of each varies; none of the
rows relies on a conversation as the state.

## 6.2 Beacon — the full cycle on a web surface

Beacon is a small support portal: open a ticket, list tickets, check health. It is deliberately small
enough to read in one sitting and real enough to run:

```sh
python3 -m unittest discover -s examples/beacon/app/tests -v
python3 examples/beacon/app/scripts/smoke.py
```

What the example demonstrates:

- **An epic that asks once.** `01-grilling` and `02-domain` sit at the epic root; the sprint inherits the
  decisions and spends its run on the slice.
- **A spec whose criteria name proofs.** Each numbered criterion names a command or a user action and the
  expected result. The `spec` gate can check the mechanical part; the judge, if present, checks the meaning.
- **Tickets as vertical slices.** `Owner`, `Covers`, `Done when`, `Blocked by`, `Files`. One file per
  ticket.
- **Evidence that is an execution, not a narrative.** `05-implementation.md` records the command and the
  observed result; the review reads both.
- **A handoff that survives the conversation.** `07-handoff.md` says where it stopped, what is open, what
  not to do and the next concrete act.

The web surface matters because the proof is a real request/response, not a screenshot of a static page. A
screenshot is not evidence that the interaction works. Beacon's `smoke.py` starts the server on an ephemeral
port and exercises the three routes; that is the model for any UI or API deliverable.

## 6.3 Quarry — data evidence

Quarry reconciles a procurement extract against a reference list: row counts, sums, duplicate keys, missing
keys, and an idempotent report. The verification is:

```sh
python3 examples/quarry/quarry.py \
  --input examples/quarry/data/input.csv \
  --reference examples/quarry/data/reference.csv \
  --out /tmp/quarry-report.json
python3 -m unittest discover -s examples/quarry/tests -v
```

What the example demonstrates:

- **"The job ran" is not evidence.** The proof is the observed counts, the sample of mismatches and the
  reconciliation arithmetic. A pipeline that exits 0 while dropping rows has not passed.
- **Idempotency is a criterion.** Running the same input twice produces the same report hash. That is a code
  check, not a matter of opinion.
- **A high-rigor tree.** More roles, more decisions, a data contract, a stricter review. The extra weight
  is justified by the failure mode: a silent data error lands on someone's desk weeks later.
- **A bounded scope.** The example does not build a scheduler, a warehouse or a UI. The method is not an
  excuse to widen the slice.

Data projects also show why the judge must not do arithmetic. Counts, sums and set differences are code.
The judge can read whether the report explains a mismatch; it cannot count the rows.

## 6.4 Pocket — light rigor, same gate

Pocket is a personal bookmark CLI backed by SQLite: add, list, search, remove. It is a one-afternoon
project, and the method shrinks to fit:

```sh
python3 -m unittest discover -s examples/pocket/tests -v
python3 examples/pocket/pocket.py add https://example.com --title "Example" --tag reading
python3 examples/pocket/pocket.py list
```

What the example demonstrates:

- **`02-domain`, `04-tickets` and `06-review` can be `not-applicable`**, with a one-line reason. The files
  stay; the work does not disappear.
- **The human gate remains.** The owner still accepts the spec and the evidence. The gate is not a function
  of the number of roles.
- **A small verification is enough.** A CLI command with a real input and an exit code is stronger than a
  large suite of mocks.
- **The structure is proportional.** Three roles would be theater here; two are honest.

The anti-pattern the example avoids: copying the high-rigor tree into a small project and calling the
result "process". The cost is real, and a gate nobody reads is worse than no gate.

## 6.5 Relay — durability without autonomy

Relay is a durable research assistant: it receives a question, plans a small set of steps, writes a
checkpoint after each step, and resumes after a restart without duplicating effects. The example is a
simulation, not a production runtime, but the state machine is real:

```sh
python3 -m unittest discover -s examples/relay/tests -v
python3 examples/relay/relay.py --state /tmp/relay.json enqueue "compare two sources"
python3 examples/relay/relay.py --state /tmp/relay.json step
python3 examples/relay/relay.py --state /tmp/relay.json status
```

What the example demonstrates:

- **Commit before showing.** A turn that is displayed but not stored lies about its state.
- **Checkpoint per step, resume on reopen.** A crash mid-turn must not lose the turn or repeat it blindly.
- **A restart limit.** A deterministic crash loop ends as a failure, not as a spin.
- **Replay safety per action.** A side-effecting action declares whether re-running it after a crash is
  safe; the default is not.
- **The gate is still the owner's.** Uptime grants nothing. A durable teammate can propose, execute inside
  its paths and report; it cannot approve.

Relay also shows the escalation path: a durable agent that cannot proceed must put a guided question in its
inbox owner's queue, with the state, options, default and consequence. Silence is not a status.

## 6.6 What the four prove

- **The method is executable at different scales.** The same seven steps and the same gate vocabulary work
  for a web service, a data pipeline, a CLI and a durable agent.
- **The executors are replaceable; the artifacts are not.** When a command, skill or runtime is missing, the
  step can still run under the contract and human conduction, and the card records it.
- **The enforcement moves; the artifact shape stays.** A deterministic checker, a judge and a hook are
  different answers to the same boundary. The spec, the evidence and the handoff do not change.
- **The rigor level is a risk decision, not a virtue.** Beacon and Quarry pay for more structure because
  their failures are expensive and invisible; Pocket does not, because its failures are immediate and
  local.

## 6.7 What the examples are not

- Not a benchmark. They are small, deterministic and chosen to be readable, not representative of a
  production load.
- Not a template to copy wholesale. Copy the shape and the discipline; the size belongs to your risk.
- Not a substitute for the grammar. The normative definition is
  [`../methodology/05-icm.md`](../methodology/05-icm.md); the examples instantiate it.

**Next:** [`07-lessons.md`](07-lessons.md) for the failures that produced these rules.
