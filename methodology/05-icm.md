# 5. The ICM folder grammar

This is the structural layer under everything else: how work is laid out on disk so that **the tree itself is
the state machine**. It is the one definition the rest of the methodology assumes.

**Reference implementation: Beacon.** It is the clearest instance in this repository because all levels
exist with gates, the epic/sprint split is explicit, the edition rules are validated by code, and the guard
knows which *fields* belong to the owner. Quarry, Pocket and Relay appear below as deltas.

Sources: [`../examples/beacon/.pace/`](../examples/beacon/.pace/), [`../examples/quarry/.pace/`](../examples/quarry/.pace/),
[`../examples/pocket/.pace/`](../examples/pocket/.pace/), [`../examples/relay/.pace/`](../examples/relay/.pace/),
and the gate layer in [`gates/`](gates/README.md).

## 5.1 What ICM is, in one paragraph

Interpretable Context Methodology: a numbered folder tree carries the sequence, the file's own frontmatter
carries its state, and every transition that matters stops at a human gate. Nothing declares another file's
status; the current position is **derived** by reading the tree. The consequence is that an agent can be
dropped into the project with no conversation history and still know where the work is, what it may do, and
what it may not.

Four axioms, unchanged since the first generation:

| # | Axiom | How the tree enforces it |
| --- | --- | --- |
| A1 | The structure is the orchestration | a decision's folder is its status; a step's file name is its order |
| A2 | One fact, one home | the card points to the spec; it does not repeat the criteria |
| A3 | Nothing advances without a human reading it | `human_check: pending` blocks handover, whatever the agent claims |
| A4 | State is derived, not declared | no status table; validation fails closed on an inconsistent tree |

## 5.2 The levels and their ids

| Level | Id | Lives at | Unit of meaning |
| --- | --- | --- | --- |
| Project | — | repo root | the whole delivery |
| **Epic** | `eNN-slug` | `.pace/epics/eNN-slug/` | a durable front with one observable result |
| **Sprint** | `sNN-slug` | `.pace/epics/eNN-slug/sprints/sNN-slug/` | one execution of the cycle |
| **Step** | `NN-slug` | epic root (`01`, `02`) or sprint root (`03`–`07`) | one artifact + one gate; **the unit of the method** |
| **Ticket** | `sNN-tNN` | inside the sprint's `04-tickets.md` | a vertical slice with one owner |
| **Decision** | `D###` | `docs/decisions/{_proposed,accepted,_rejected}/` | one decision per file; folder = status |
| **Issue** | `P##` | `.pace/issues/` | work outside a sprint |
| **Handover** | date + subject | `.pace/handovers/` | one session's passage to the next |
| **Receipt** | hash | `receipts.jsonl` beside the scope it judges | verdict + owner decision, append-only |

Rules that make the ids useful: lowercase, hyphens, no accents; zero-padded numbers; **sprints are numbered
across the whole project**, not per epic; a step is never renumbered; an epic id never changes after its
first sprint exists.

## 5.3 The tree

```text
.pace/
  epics/eNN-slug/
    README.md                 epic card: goal, proof of delivery, non-goals, sprint roadmap
    01-grilling.md            once per epic — closes the scope into decisions
    02-domain.md              once per epic — decisions become proposals + glossary terms
    receipts.jsonl                 receipts for 01–02
    sprints/sNN-slug/
      CONTEXT.md              sprint card: outcome, condition, status, dates
      03-spec.md              numbered acceptance criteria + implementation target
      04-tickets.md           slices, one owner per file, blocking edges
      05-implementation.md    evidence per criterion: command, observed result
      06-review.md            verdicts and how each finding was handled
      07-handoff.md           what the next run must know
      receipts.jsonl               receipts for 03–07
  issues/Pnn-slug.md          outside a sprint: bug, chore, security, decision
  handovers/YYYY-MM-DD-subject.md
  agents/                     the roster (one source; the harness links to it)
  _templates/                 one template per artifact level
  gate/                        the runner, the gates JSON, the guard
docs/decisions/{_proposed,accepted,_rejected}/ + log.md
```

Three placement rules that are easy to get wrong:

1. **A step file sits at the level that owns the step.** Epic-level steps (`01`, `02`) sit at the epic root
   because the epic asks once; sprint steps (`03`–`07`) sit at the sprint root and run once per sprint. The
   sprint card lists them; it does not contain them.
2. **Receipts live beside the scope they judge**, in the same `receipts.jsonl` the reviewer reads — not in a
   global log and not inside the artifact.
3. **Handovers are project-level**, not step-level. They carry what the *session* learned (traps, gates
   waiting, next prompt), which no single step owns.

## 5.4 Frontmatter per level

Minimal on purpose: only what the derivation and the guard need.

**Epic** (`README.md`)

```yaml
epic: e01-ticket-intake
title: a client can open and track a ticket
state: delivered            # proposed · in-progress · delivered
```

**Sprint** (`CONTEXT.md`)

```yaml
sprint: s01-ticket-intake
title: one vertical slice with a real surface
epic: e01-ticket-intake
status: closed              # conditional · open · in-progress · review · closed · blocked
condition: D001–D004 in docs/decisions/accepted/   # artifact, never a date; — if nothing
blocked_by: —
opened_on: 2026-11-03
closed_on: 2026-11-10
```

**Step** (`01-grilling.md` … `07-handoff.md`)

```yaml
step: 03-spec
sprint: s01-ticket-intake    # `epic: eNN-slug` for 01 and 02
status: done                 # open · in-progress · review · done · not-applicable
human_check: done            # pending · done
```

**Issue** (`Pnn-slug.md`)

```yaml
id: P01
title: short phrase
status: open                # open · in-progress · review · closed · blocked
type: bug                   # bug · chore · security · decision
blocked_by: —
opened_on: 2026-11-03
```

**Decision** has no frontmatter and no status field: the folder is the status. Shape: title with id, date,
origin, context, considered options, decision, non-goals, consequences. A rejected one gains `## Reason`; a
superseded one gains `**Superseded by:** D00N`; `log.md` gets one line per verdict.

## 5.5 Status machines and who may turn the crank

```
epic    proposed → in-progress → delivered
sprint  conditional → open → in-progress → review → closed
step    open → in-progress → review → done          (human_check: pending → done)
issue   open → in-progress → review → closed
                     ↘ blocked (blocked_by)
```

| Transition | Who may do it | Why |
| --- | --- | --- |
| epic `delivered` | owner only | it is a claim about the whole front |
| sprint `open` / `closed` | owner only | opening authorizes code; closing admits the result |
| step → `review` | agent | the artifact and evidence are complete |
| step `done` + `human_check: done` | **owner only** | the gate |
| issue `closed` | owner only | same gate, smaller scope |
| move out of `_proposed/`, any line in `log.md` | owner only | decision authority |
| write a receipt | code only | a hand-written receipt is invalid by definition |

Two rules the vocabulary encodes:

- **`conditional` is a promise to a fact, not a date.** The condition names an artifact that must exist.
- **`in-progress` is the authorization.** A sprint or issue in that state is what lets an agent touch
  product code, and only inside the files its tickets assign.

## 5.6 Derivation, and the validation that makes it trustworthy

The current position is resolved in one pass:

```
first non-delivered epic
  → its first unfinished step (01 or 02)
  → its first unclosed sprint
  → that sprint's first unfinished step (03 … 07)
```

Validation runs before derivation and fails closed:

- statuses are members of their enum;
- `done` requires `human_check: done`;
- no step is `done` after an unfinished one;
- a `closed` sprint has every step finished;
- the step's `sprint:`/`epic:` parent exists;
- a decision file lives in exactly one of `_proposed/`, `accepted/`, `_rejected/`;
- a step id matches its file name.

That is what turns the tree into a state machine rather than a folder convention.
[`../tools/icm_status.py`](../tools/icm_status.py) is a working implementation.

## 5.7 The guard, and the fields that belong to the owner

The tree is also the permission model. Two classes:

| Class | Examples | Rule |
| --- | --- | --- |
| **Protected paths** | `.pace/gate/`, `.omp/hooks/`, `.omp/commands/`, `.omp/config.yml` | no agent writes; the enforcement itself is not editable by the enforced |
| **Owner-only fields** | step `human_check: done` and `status: done`; sprint `status: open` / `closed`; epic `state: delivered`; issue `status: closed`; `docs/decisions/accepted/`, `_rejected/`, `log.md` | the guardian blocks the write, or asks when a UI is present |

Field-level, not file-level: an agent may still write the rest of a card. That is what keeps the guard
usable. Without a guard, the discipline is textual; with a guard, the forbidden transition does not happen.

## 5.8 Deltas — the same grammar in the other examples

| Example | Difference | What it shows |
| --- | --- | --- |
| **Beacon** | epic-level `01`–`02`; sprint steps flat at the sprint root; conditional sprints; receipts per scope; field-level guard | the reference implementation |
| **Quarry** | the same shape, with a data contract and a heavier review; evidence is reconciliation, not HTTP | high rigor is a risk decision, not a different grammar |
| **Pocket** | the same shape at light rigor; `02`, `04`, `06` are `not-applicable` with a reason; two roles | how little structure a small project needs while keeping the gate |
| **Relay** | the state includes a durable inbox and checkpoint, but the step cards and gates are unchanged | durability does not change authority |
| **A tracker variant** | no `.pace/`; a canonical document holds requirements; **issues are the only status home** | the tracker can be the tree; the invariant is one home |

The delta that matters most: **the epic asks once.** A sprint inherits the epic's answers and spends its run
on the slice. That single move is what makes sprint 2 start from sprint 1's handoff instead of from another
grilling.

## 5.9 Reading the state

```sh
grep -H '^state:'  .pace/epics/*/README.md
grep -H '^status:' $(find .pace -name CONTEXT.md)
grep -H '^status:\|^human_check:' $(find .pace/epics -name '0*.md')
ls docs/decisions/_proposed/
```

Anything that answers "where are we" from a stored file instead of those commands (or a tool that runs
them) is a second source of truth — the defect A4 exists to prevent.

## 5.10 Anti-patterns

| Anti-pattern | Why it breaks the grammar |
| --- | --- |
| A status table, dashboard or index | drifts the moment a card changes; the kernel's `_index` is the recorded case |
| A card that copies the spec | two homes; the copy wins in practice because it is read first |
| Per-step directories when the step is one file | extra path depth with no artifact behind it |
| Renumbering or reusing ids | the id is the anchor in tickets, receipts and handovers |
| `not-applicable` without a reason | indistinguishable from "nobody did it" |
| A condition expressed as a date | unverifiable; the tree cannot tell whether it holds |
| Writing `human_check: done` to unblock | the only transition that has no agent path — by design |
| Asking the model what code can count | slower, more expensive and less correct than a `len()` |
| Letting the judge choose the next step | the judge judges; it does not conduct |
| Merging "check", "gate" and "receipt" | nobody can audit who authorized what |

## 5.11 Open questions

1. **Where do milestones go?** Add a level above epics only when the owner needs to group more than one epic
   under one observable delivery. It does not exist in the reference tree.
2. **Should `05` carry per-ticket state?** Today a ticket's state is derived from the loop's receipts and the
   generated block. A file per ticket would duplicate that.
3. **How does a step span two regions?** A criterion owned by backend and UI has no single step file; it is
   proven by the integrated verification in `05`.
4. **Is `docs/` part of the same grammar?** Decisions are (folder = status); `product.md` and the glossary
   are living documents with no status. The boundary is worth stating once.

**Next:** [`gates/README.md`](gates/README.md) for the machine half, or
[`icm/README.md`](icm/README.md) for the general method behind this grammar.
