# 5. The process

## 5.1 The seven steps

One cycle, seven steps, one artifact per step and one human gate per step. A sprint is one complete
execution of the cycle; an epic is the durable front that groups sprints toward one observable result.

| Step | Work | Output | Human gate |
| --- | --- | --- | --- |
| `01-grilling` | interrogate the need until decisions, discards and open questions separate | decisions, with each one's origin | the owner recognizes the decisions as their own; no hypothesis becomes a decision by inference |
| `02-domain` | record architectural decisions and domain terms | ADRs/proposals, glossary | reads context and consequences of each; approves the terms |
| `03-spec` | turn decisions into a verifiable specification | acceptance criteria, implementation target | scope, criteria, target, forbidden fallbacks |
| `04-tickets` | split the spec into vertical slices ordered by dependency | tickets with owner, `Done when`, edges | granularity and blocks, **before** publishing |
| `05-implementation` | execute one authorized slice at a time | code + evidence per criterion | the real path was exercised |
| `06-review` | compare delivery against criteria, spec, contracts | verdicts + how each finding was handled | accepts the handling of findings |
| `07-handoff` | pass the context on without the conversation | handoff: where it stopped, what is open, traps | resumable without the chat |

The epic asks once (`01`, `02`); its sprints inherit the answers and spend their run on the slice. A step
that does not apply keeps its file with `status: not-applicable` and one line of reason — **never
deleted**. Absence without a reason is indistinguishable from "nobody did it".

## 5.2 The tree and its grammar

The folder layout, ids, frontmatter and status machines are defined once, in
[`../methodology/05-icm.md`](../methodology/05-icm.md). The cycle needs three levels:

| Level | Card | Steps it owns |
| --- | --- | --- |
| Epic | `README.md` | `01-grilling`, `02-domain` — asked once per epic |
| Sprint | `CONTEXT.md` | `03-spec` … `07-handoff` |
| Step | one file per step | one artifact and one gate |

Receipts sit beside the scope they judge (`receipts.jsonl`); session handovers live at project level; a
decision's folder is its status. The current position is derived, never declared.

## 5.3 Status, in what the cycle depends on

Two properties matter for the cycle; the full vocabulary and who may turn each crank are in
[`../methodology/05-icm.md`](../methodology/05-icm.md) §5.5.

- **A step with `human_check: pending` does not hand over**, however ready it looks.
- **`in-progress` is the authorization**: a sprint or issue in that state lets an agent touch product code,
  and only inside the files its tickets assign.

A step that does not apply keeps its file with `status: not-applicable` and one line of reason — never
deleted.

## 5.4 Decisions

```
proposal in docs/decisions/_proposed/ → owner reads → accepted/ or _rejected/ → one line in log.md
```

- **One decision per file.** The folder is the status; the file has no status field.
- **A rejected decision gains a `## Reason` section at the end.** Nothing is deleted.
- **An accepted decision is never edited in its merit.** A new one supersedes it; the old gains
  `**Superseded by:** D00N`.
- **Only the owner** moves a file out of `_proposed/` and writes `log.md`. The guard enforces it at the file
  level.
- The decision is recorded with what the owner had in front of them when they decided — that is why receipts
  carry the artifacts they read.

A lighter variant records decisions as rows inside one canonical document: each row carries the owner's
literal quote and a state (`Proposed|Open|Decided|Superseded|Deferred`). Ids are renumbered rather than
reused when they ship. Both variants satisfy A1; pick one and write it down.

## 5.5 Evidence

The single most repeated rule in the method. Three parts:

1. **Every claim about what exists carries a path.** Paths relative to the repo root, as code:
   `app/server.py:44`.
2. **Every claim about what works says how it was obtained**: `reading` or `execution`.
3. **Execution brings the exact command and the observed result.** Nothing that was only read is called
   verified; a partial result is never presented as complete.

Direct consequences in code:

- The `implementation` gate is **two** questions per criterion: "does the target record an executed command
  or performed user action with the observed result?" and "is the only proof that someone read a
  document?" — the second one, if high, is the failure.
- The loop records verification on a `verification` line with exit code and output tail; the subagent's
  prose about the criterion is **not** proof.
- A missing tool produces a `blocked` step or issue that names what is missing. No toolchain fallback: no
  language swap, no second runtime, no approximation in another directory.
- A command declared in `verification` whose prerequisite file does not exist yet is recorded as
  **`skipped`**, not passed.

## 5.6 Tickets

A ticket is a **vertical slice** with five required parts:

| Part | Rule |
| --- | --- |
| `Owner:` | a role id from the roster |
| `Covers:` | the spec criterion numbers it delivers (context for the subagent; the *whole* criterion is proven by the integrated verification) |
| `Done when:` | the observable condition the loop judges |
| `Blocked by:` | ticket ids or a decision; the graph must be acyclic and every target must exist |
| `Files:` | the paths the owner may touch; one file, one ticket |

Rules that came out of running it:

- **One file, one ticket.** The `tickets` gate checks `tickets_one_writer`; a file listed in two tickets is a
  finding, because two writers is the failure mode.
- **No estimate without an anchor.** If a project uses points, allow them only with an anchor table, a hard
  cap, and the rule that points are never converted to days; velocity is a learning signal.
- **Granularity is a human gate**, not an agent decision — `04-tickets` is approved before publication.

## 5.7 The implementation loop

The loop is the part that makes "the work happened" mechanical.

```mermaid
flowchart TB
  P["plan<br/>(read-only)"] --> GO["owner's go<br/>role + owned files per ticket"]
  GO --> S1["snapshot disk<br/>hash + mtime + git HEAD"]
  S1 --> D["dispatch one subagent<br/>structured REPORT"]
  D --> S2["snapshot disk again"]
  S2 --> B{"outside owned files?<br/>protected path? commit?<br/>declared blocker?"}
  B -->|yes| X["blocked<br/>no negotiation"]
  B -->|no| V["run declared verification"]
  V --> J["judge: per criterion,<br/>is there observed execution?"]
  J -->|all clean + exit 0| OK["ok → next ticket"]
  J -->|otherwise| R["retry with feedback assembled in code<br/>≤ max_iterations"]
  R --> D
  R -->|exhausted| X
  OK --> C["close: generated block<br/>+ step gate"]
```

- **Where:** the sprint must be `in-progress` and its current step `05` (tickets of `04`) or `06` (fix
  tickets, same format under `## Fix tickets`).
- **The go is a human act**: `registerGo` requires the role to exist, at least one owned file, and no
  protected path.
- **Measured files** exclude build outputs and caches (`ignored_names` at any depth, `ignored_paths`
  exact), so the ownership check does not trip on `node_modules`.
- **The loop never** commits, closes an issue, changes a `status:`, edits what is protected or switches
  tools.
- **Resumption is derived** from the receipt log; a new session continues at the next ticket.
- **`close`** writes only inside its own markers (`<!-- loop:start … -->` / `<!-- loop:end -->`), never
  touching the rest of the step file, and refuses to overwrite a hand-written record.

The repository's `tools/icm_gate.py` implements the deterministic half of the loop gate. It does not call a
model; it reads the artifact, checks the mechanical properties and can append a receipt.

## 5.8 Tests policy, and why it changed

| Project scale | Policy |
| --- | --- |
| Prototype / personal | smoke run is the proof; tests only where they buy confidence |
| Product / client | smoke per change; one e2e test per critical journey; no small tests unless the owner asks in writing |
| Production / sensitive | the above plus the release pipeline itself as the gate; a failing e2e blocks delivery and is never weakened to go green |

The reasoning: proof comes from running the real thing, not from a large suite. A unit test of a mapper
proves the mapper, not the journey. A new e2e test requires a spec criterion that asks for it.

The gate must agree with the policy. The `spec` gate **fails a criterion that asks for unit tests of a
function, helper, mapper, component, configuration or wiring**. When the test policy changes, the judge's
questions change in the same commit. A policy the gate contradicts will be violated by the next agent,
correctly.

## 5.9 Human-invoked skills

A cheap human gate: mark the step skill so **the agent cannot invoke it**. The owner types the command; the
agent prepares inputs and stops. No hook, no code — the capability is simply not granted.

Its weakness is that it is only as strong as the skill list. In practice, a card may record "skills called:
—" plus a process-debt section stating that the human authorized publication in conversation but the record
was born outside the skill. The gate was honored in substance and bypassed in form — and it was written
down instead of hidden, which is the behavior the method actually wants. A bypass that is recorded is
information; a silent one is corruption.

## 5.10 The lighter variant: requirement gate instead of stage gating

A project whose surface is a desktop window you can look at can run the same axioms without the full
pipeline:

1. **Nothing is code before an approved requirement.** A canonical document holds numbered requirements with
   observable acceptance; `AGENTS.md` forbids product code without an approved requirement.
2. **Epic → points → issue.** The epic document says why; the block document holds points, anchors and the
   issue map; **status lives only in the tracker**.
3. **Byte-level specs.** Schemas, routes and wire encodings "to the byte", with `[INFERENCE]` marking
   guesses.
4. **One handover per slice** with files touched, acceptance item → evidence, commands run, what was left
   out.
5. **Spikes that can cancel a capability.** If the spike fails on a platform, the capability is not offered
   there, and that is recorded as the cause — not as a bug to fix.

This is a valid generation of the method, not a lesser one: the gate moved from "which step" to "which
approved requirement", and the evidence moved from a step card to the handover plus the issue.

## 5.11 Choosing the weight

| Situation | Use |
| --- | --- |
| One-line change, typo, version bump | no ceremony; commit and move |
| Personal prototype, low risk | light: 3 roles, `01`/`03`/`05`/`07`, no judge, smoke |
| Client or small team, real product | standard: 5 roles, all 7 steps, evidence per criterion, one gate |
| Production, sensitive data, external client | high: 8+ roles, receipts, judge, guard, measured loop |

The rigor level changes how much artifact you write and how many transitions have a gate. It does not change
the axioms. High rigor without need becomes theater; low rigor in production becomes debt.

## What this does not cover

The exact frontmatter and status machines are in [`../methodology/05-icm.md`](../methodology/05-icm.md).
The gate's code half is in [`../methodology/gates/README.md`](../methodology/gates/README.md). The
interaction contract that makes the owner's read cheap is in
[`../methodology/01-guiding.md`](../methodology/01-guiding.md).

**Next:** [`06-examples.md`](06-examples.md) for the four synthetic projects, or
[`07-lessons.md`](07-lessons.md) for what went wrong and what changed.
