# Assembly — from answers to a mounted project

This chapter turns the questionnaire into a working tree. The rule that organizes everything:

> **Build the smallest set that makes the next step verifiable.** You do not need all seven steps at once, a
> roster of eighteen roles, or a judge. You need what the next reader needs to act without guessing.

The guide uses three levels (light, standard, high). They are an onboarding adaptation; the normative grammar is
[`../methodology/05-icm.md`](../methodology/05-icm.md). If there is a conflict, the grammar wins.

## 1. Five decisions before the tree

Before creating a folder, close five decisions. If one is open, it is the first question of the grilling.

| Decision | Question | Safe default |
| --- | --- | --- |
| Result | what exists in the world when it ends? | one sentence with a subject, an action and an observation |
| Gate owner | who can say "passed"? | one named person, not "the team" |
| Status home | `.pace/` or tracker issues? | `.pace/` for a new project; issues if the team already lives in the tracker |
| Verification | which command/action proves the first slice? | declare it before implementing; if it does not exist, the first act is to create it |
| Non-goals | what will not be done in this cycle? | three to five items |

If the answer is "it depends", write the dependency. "It depends on the client" is an open question; "the
client approves the flow by Friday" is a condition.

## 2. Decision matrix

### 2.1 Delivery type → first proof

| Type | What is usually the proof | What is **not** proof |
| --- | --- | --- |
| `web` | the real browser flow + an e2e test of the critical journey + accessibility | a static screenshot |
| `api` | an observed request/response, the contract, an error and an authorization case | "the endpoint exists" |
| `cli` | a command with a real input and its exit code | the help text |
| `data` | counts, a sample, a reconciliation, idempotency | "the job ran without error" |
| `automation` | a real event → an observed effect; failure and retry | "the integration is configured" |
| `desktop` | the installed app, the real flow, IPC/persistence | the build compiles |
| `game` | someone plays the main loop; save and resume | the menu opens |
| `other` | a command or user action and an observed result | a plausible description |

### 2.2 Rigor → what to create

| Piece | Light | Standard | High |
| --- | --- | --- | --- |
| `AGENTS.md` | yes | yes | yes |
| `docs/PROCESS.md` | yes | yes | yes |
| `.pace/` or issues | one home | one home | one home |
| `01-grilling` | yes | yes | yes |
| `02-domain` | optional | yes (short) | yes |
| `03-spec` | yes | yes | yes |
| `04-tickets` | optional if one slice | yes | yes |
| `05-implementation` | yes | yes | yes + loop |
| `06-review` | optional | yes | yes + independent reviewer |
| `07-handoff` | yes | yes | yes |
| Roster | 3 roles | 5 roles | 8+ roles |
| Receipts/judge | no | optional | yes |
| Guard/hook | no | optional | yes |
| Decisions in `docs/decisions/` | only the ones that hurt | yes | yes, with a log |

**Conversion rule:** if you mark `04` as `not-applicable`, the sprint has **one** slice. The moment there are two,
the step becomes required. The same applies to `06` when there is a quality risk.

### 2.3 Existing project → adoption order

| Situation | First move | Do not |
| --- | --- | --- |
| `production` | inventory + baseline verification + `AGENTS.md` describing the real system | open a "refactor everything" sprint |
| `prototype` | inventory + decide what to keep + the first change | pretend it is greenfield |
| `new` | `AGENTS.md` + epic + `01-grilling` | start with the code scaffold |

## 3. The assembly in nine acts

Each act has an output and a "done when". Do not advance without the output.

> The templates below assume the `.pace/` home. In the tracker variant, the equivalent is `docs/epics/` for the
> epic's why, `docs/specs/SPnn-*.md` for the spec, one issue per slice instead of `04-tickets`, and
> `docs/handovers/` for the handoff. The gate and the authority are the same; only the status home changes.

### Act 1 — Create the skeleton (10 min)

With the generator:

```sh
python3 onboarding/generate_reference.py --answers answers.json --scaffold ./my-project
```

By hand:

```text
my-project/
  AGENTS.md
  docs/
    PROCESS.md
    decisions/{_proposed,accepted,_rejected}/
  .pace/
    epics/
    issues/
    handovers/
    agents/
```

For the tracker variant, replace `.pace/` with `docs/` + issues and do not create `.pace/`. **Do not keep both
homes.**

**Done when:** the tree exists and `AGENTS.md` already says which home is the status.

### Act 2 — Write `AGENTS.md` (20 min)

It is L0: it routes, it does not store content. Maximum ~60 lines.

```markdown
# AGENTS.md — <project>

## What it is
<one sentence of observable result>

## Where each fact lives
- Status: <.pace/ | tracker issues>
- Product: `docs/product.md`
- Decisions: `docs/decisions/`
- Process: `docs/PROCESS.md`
- Evidence: `docs/evidence/` or the step's field

## What the agent may do
- read the repository and propose artifacts;
- implement only authorized tickets, inside the ticket's files;
- run the declared verification and record the result.

## What the agent may not do
- write `human_check: done`, `status: done`, `state: delivered` or close an issue;
- edit protected paths or owner-only fields;
- invent a decision, a requirement, a path or a candidate;
- commit, push or release without the owner;
- switch toolchain/runtime when something is missing — block and name what is missing.

## Evidence
`reading` ≠ `execution`. Every claim of working gives the command and the observed result.

## Privacy
<what may leave the machine; what must not appear in a spec, issue or receipt>

## State of the work
<the position is derived; do not declare it here. Point to the status command.>
```

**Done when:** a new person reads it and knows where to look for each thing and what they cannot do.

### Act 3 — Write `docs/PROCESS.md` (20 min)

One page. Do not copy the corpus; name the seven steps, the output, the gate and who closes.

```markdown
# PROCESS — <project>

## Steps
| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the decisions are the owner's | <name> |
| 02-domain | ADRs + glossary | terms and consequences | <name> |
| 03-spec | criteria + target | scope and proof | <name> |
| 04-tickets | slices + owners + edges | granularity | <name> |
| 05-implementation | code + evidence | the real path | <name> |
| 06-review | verdicts + handling | findings | <name> |
| 07-handoff | passage without the chat | resumable | <name> |

## Status
<enums and transitions; see methodology/05-icm.md §5.5>

## Decisions
`docs/decisions/_proposed/` → `accepted/` or `_rejected/`; the folder is the status.

## Evidence
<verification command; what counts as execution>
```

**Done when:** the owner can say "this step does not pass without me" and the agent knows which file to read.

### Act 4 — Create the first epic (10 min)

An epic is a durable front with **one** observable result. It is not a wish list.

```text
.pace/epics/e01-<slug>/
  README.md
  01-grilling.md
  02-domain.md
```

`README.md`:

```markdown
---
epic: e01-<slug>
title: <title>
state: proposed
---

# e01 — <title>

## Observable result
<what a person can do when this ends>

## Proof of delivery
<command, flow or artifact that demonstrates it>

## Non-goals
- <what is not included>

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-<slug> | <first slice> | 01 and 02 approved |
```

**Done when:** the result is observable and the non-goals exist.

### Act 5 — Write and conduct `01-grilling` (45–90 min)

The grilling is not a brainstorming meeting. It is an interrogation that ends with decisions, discards and open
questions separated. Use [`04-first-questions.md`](04-first-questions.md).

```markdown
---
step: 01-grilling
epic: e01-<slug>
status: open
human_check: pending
---

# 01 — Grilling

## Context and sources
<what was read, with paths>

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | ... | <quote/document/data> | ... |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |

## Non-goals
- ...
```

**Done when:** the owner recognizes each decision as theirs. Only then `status: done` and `human_check: done`
(owner acts).

### Act 6 — `02-domain` and the first sprint (30–60 min)

`02-domain` turns decisions into ADRs/proposals and glossary terms. One decision per file, no status field in the
file (the folder is the status).

Then create the sprint **conditional**:

```markdown
---
sprint: s01-<slug>
title: <slice result>
epic: e01-<slug>
status: conditional
condition: 01-grilling and 02-domain approved
blocked_by: —
opened_on: —
closed_on: —
---
```

**Done when:** the sprint exists but is not open. `conditional` is a promise to an artifact, not a date.

### Act 7 — Open the sprint and write `03-spec` (30 min)

Opening the sprint is the owner's act. Only after `01` and `02` have `human_check: done` (or `02` is
`not-applicable` with a reason).

The spec has numbered criteria and, for each, the proof:

```markdown
---
step: 03-spec
sprint: s01-<slug>
status: open
human_check: pending
---

# 03 — Spec

## Implementation target
- Root:
- Runtime:
- Persistence:
- Toolchain:
- Forbidden fallbacks:
- Verification:

## Acceptance criteria
1. <criterion>. Proof: `<command>` → <expected result>.
2. <criterion>. Proof: <user action> → <expected observation>.

## Out of scope
- ...
```

**Done when:** each criterion has a proof someone can run; no criterion depends on "looking right".

### Act 8 — `04-tickets` and the first implementation (1–3 h)

If there is more than one slice, each ticket is a vertical slice with five parts:

```markdown
## s01-t01 — <title>

- **Owner:** 42
- **Covers:** 1, 2
- **Done when:** <observable condition>
- **Blocked by:** —
- **Files:**
  - `<path>`
```

Rules: one file in a single ticket; acyclic graph; every criterion covered; granularity is the owner's gate
**before** publishing.

In the implementation, the evidence goes in `05-implementation.md`:

```markdown
| Criterion | Command | Observed result | Date |
| --- | --- | --- | --- |
| 1 | `<command>` | <exit code / output tail> | <date> |
```

**Done when:** the declared verification ran and the result is recorded, not narrated.

### Act 9 — Review, handoff and the next cycle (30 min)

`06-review` compares the delivery with the criteria and records how each finding was handled. `07-handoff`
answers: where it stopped, what is proven, what is open, the traps and the next act. The handoff is the
zero-context reader test.

**Done when:** a person who did not see the conversation can continue.

## 4. What the scaffold creates (and what it does not decide)

`--scaffold` creates:

```text
<project>/
  AGENTS.md                         # TODO: fill
  docs/PROCESS.md                   # TODO: owner, verification
  docs/decisions/{_proposed,accepted,_rejected}/
  .pace/epics/e01-<slug>/{README.md,01-grilling.md,02-domain.md}
  .pace/epics/e01-<slug>/sprints/s01-<slug>/{CONTEXT.md,03-spec.md,04-tickets.md,05-implementation.md,06-review.md,07-handoff.md}
```

It does **not**:

- choose the result, the non-goals or the stack;
- open a sprint (`status: conditional`);
- write `human_check: done`;
- create filled tickets, a judge, receipts or a guard;
- replace reading the generated reference.

If the folder is not empty, the script refuses. Use `--force` only when you know what you are overwriting.

## 5. Adopting an existing project

The order is different from a new project. Do not rewrite history.

1. **Inventory:** tree, stack, commands, environments, database, deploy, secrets, tests, known debt.
2. **Baseline:** run the verification that already exists and record the result (even if it fails).
3. **`AGENTS.md` of the real:** describe what exists, not what you wish existed.
4. **Freeze existing decisions:** list the decisions already made; do not "re-discuss" them without reason.
5. **Choose the next change:** a slice that fits in one sprint.
6. **Write the spec of the change:** it can be the first in the tree, with the past as context.
7. **Only then open the sprint.**

A sign that adoption is wrong: you spent more time creating retroactive cards than understanding the next
change.

## 6. Assembly checklist

- [ ] Observable result in one sentence.
- [ ] Gate owner named.
- [ ] One status home chosen.
- [ ] `AGENTS.md` with facts, permissions, evidence and privacy.
- [ ] `docs/PROCESS.md` with the seven steps and who closes.
- [ ] Epic with result, proof and non-goals.
- [ ] `01-grilling` with decisions/discards/questions.
- [ ] `02-domain` with terms and decisions (or `not-applicable` with a reason).
- [ ] Sprint `conditional`, not open.
- [ ] `03-spec` with criteria and proofs.
- [ ] Tickets with owner, coverage, done when and blocked by (or one declared slice).
- [ ] Verification declared before implementing.
- [ ] `05` with command + result, not prose.
- [ ] `07-handoff` resumable without the conversation.

## 7. Common assembly errors

| Error | Correction |
| --- | --- |
| Seven steps and no criterion with a proof | start with `03-spec` and let the others grow |
| A 300-line `AGENTS.md` | it routes; move content to docs and leave pointers |
| Opening a sprint before `01`/`02` | `conditional` exists for that; opening is the owner's act |
| Putting status in the README | status is the frontmatter; the README is a catalog |
| Using "done" because the agent said so | only the owner writes `done`/`human_check` |
| Mixing issue and tree | choose one home; the other becomes history, not status |
| Creating a judge before a gate | the judge is optional; the human gate is not |
| Copying the reference tree wholesale | copy the shape; the size belongs to your risk |

**Next:** conduct the first grilling with [`04-first-questions.md`](04-first-questions.md).
