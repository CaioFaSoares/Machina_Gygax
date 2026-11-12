# 4. Agents with specialties

## 4.1 Why roles instead of one agent

Three reasons, all structural:

1. **Context isolation.** A reviewer that reads only the spec, the diff and the evidence sees defects an
   implementer who has been inside the code for an hour cannot see. The role contract limits what it may
   read (`tools: ["read","grep","glob"]`).
2. **Declared authority.** "Who may write this file" is a property of the roster, not of the moment. The
   split happens *before* the work, and the ticket names the owner id.
3. **Reviewable verdicts.** A role returns a verdict with a vocabulary (`agree|challenge|block`,
   `correct|incorrect|inconclusive` + confidence, `ok|retry|blocked`). Prose from a generalist is not
   reviewable in the same way.

The structure carries the context, so the agent layer cannot be decorative. A roster of eighteen roles
that nobody dispatches is worse than three roles that map to real authority.

## 4.2 Anatomy of a role

Every role file has the same skeleton, whether the harness is omp or another agent:

```yaml
---
name: 42-implementation-backend        # stable id == file name; this is what appears as Owner:
description: one line, third person, verb + object
tools: ["read", "grep", "glob", "bash", "edit", "write"]   # closed list
spawns: "*"                            # only coordinators may spawn
blocking: true                         # inline (wait for the return) vs background
---
```

Body, always in this order:

1. **Anchor.** First line: read `AGENTS.md` and the project process doc first; the shared rules apply in
   full. The role never overrides the project's rules; it inherits them.
2. **Position and scope.** Who it reports to, what input it receives.
3. **Prohibitions.** The longest part of every file. It says what the role *cannot* do.
4. **Evidence obligations.** What proof it must return, and what is not proof.
5. **Return format.** A structured object or a named section, not a free-form essay.

Deliberately absent: **the model**. A `model` in a role's frontmatter is a design error, not a
convenience. The role is a contract; the model is an environment decision resolved from the harness's
configuration. This is what lets an owner switch the model group in one operation without rewriting the
contracts.

## 4.3 The families

Ids are stable across projects, so a ticket's `Owner:` is verifiable by text search.

| Family | Ids | One-line specialty | Write access |
| --- | --- | --- | --- |
| **Orchestration** | `00-orchestration` | owner-facing entry; routes work, integrates results, only one that writes a proposal | proposals only |
| | `01-reviewer` | independent review of decision packets: `agree` / `challenge` / `block` | none |
| | `02-status` | derives real state and blockers from the cards | none |
| **Discovery** | `10-discovery` | sweeps for opportunity still outside the spec | none |
| | `11-rubberduck` | evidence for **one** delimited doubt, with `file:line` anchors | none |
| **Architecture** | `20-architecture` | coherence between epic, spec, ADRs, glossary and tickets | none |
| | `21-data` | data contracts, append-only history, migrations, second source of truth | none |
| **Ticketing** | `30-slicer` | vertical slices + blocking edges; estimates forbidden | none |
| **Implementation** | `40-loop` | coordinator: one owner per file, dispatch, final validation | none (product) |
| | `41-captain` | seam fixes only, under an admission test | code |
| | `42` / `43` / `44` | backend / frontend / integration owners | code |
| | `45-troubleshooter` | delimited failures, never silences a symptom | code |
| **Product reading** | `52-poc` | one disposable experiment that reduces one uncertainty | code |
| | `53-doubt` | answers a user doubt with cited sources, no recommendations | none |
| | `54-code-reader` | explains code with anchors; no patches, no judgment | none |
| **Closing** | `60-sprint-review` | delivery verdict against criteria, spec and recorded evidence | none |

Two readings that are commonly wrong:

- **The roster is a capability list, not an activation list.** A sprint can run with `00`, one reviewer and
  one implementer.
- **Neighbor roles are not substitutes.** `60` reviews the delivery, `01` reviews the decision, `20`
  reviews documentary coherence. One finding may need all three axes, and each gives its own verdict.

## 4.4 Invariants

| # | Invariant | How it is enforced |
| --- | --- | --- |
| 1 | **Read-only means `read`, `grep`, `glob`.** No shell, no write, no code execution. | frontmatter `tools` |
| 2 | **One writer per file**, declared before the split. | the coordinator assigns owners; the loop blocks writes outside owned files |
| 3 | **A coordinator does not write product.** | `00` routes, `40` coordinates, `30` proposes; 4x writes |
| 4 | **The human gate is not delegated.** | every role file repeats "does not approve a human gate" |
| 5 | **Evidence or silence** — `reading` vs `execution`, with command and observed result. | role contracts + `AGENTS.md` + the implementation gate |
| 6 | **The reply goes back to whoever asked**, naming the recipient. | return format |
| 7 | **A reviewer does not fix.** Finding a defect does not authorize patching it. | `60`: "It does not correct what it judges" |
| 8 | **No scope amplification.** | report `requirement ceiling exceeded`; never treat added work as progress |
| 9 | **On divergence, stop and ask.** Code vs ADR vs decision → present the divergence with evidence. | repeated verbatim in role contracts |

## 4.5 Dispatch

Dispatch is a **code decision with a visible result**, not an agent's choice.

A dispatch package contains:

- the shared context (project rules, contracts, language), injected into every subagent;
- **one task per issue/ticket** — the body is fetched, never copied;
- the slice's acceptance criterion and `Done when`;
- the cited paths that actually exist;
- the declared owner per file;
- the instruction to **skip build, lint, tests and formatters mid-flight**; verification runs once, by the
  coordinator, at the end.

Rules:

- **The candidate set comes from the profile**, never from the judge. The judge only orders declared
  candidates; below the minimum confidence, there is no suggestion and the owner chooses.
- **Eligibility is code**, checked before the judge: an item is "ready" only when the acceptance criterion
  and scope are clear and there is no pending block. Otherwise it is `UNCERTAIN` or `REFINE` and the action
  is to refine with the owner — **never dispatch**.
- **One writer per file across different worker types**, not only inside one. Two parallel workers that
  need the same file must transfer the whole file, never interleave edits.
- **`blocking` controls the mode, not the authority.** `blocking: true` runs inline and returns in the same
  turn.
- **A subagent that writes outside its scope, writes to a protected path, commits, or declares a blocker
  stops the loop** — no negotiation.

## 4.6 Model routing

Three layers, deliberately separated:

| Layer | Where | Example |
| --- | --- | --- |
| **Role** | `.omp/agents/*.md` or `.pace/agents/*.md` | `42-implementation-backend` — no model |
| **Environment** | project `.omp/config.yml`, `task.agentModelOverrides.<id>` | role → model alias |
| **Account / provider** | `~/.omp/agent/models.yml` | provider routing and credentials |

The observed split in healthy setups: a strong model only for the main session, a cheaper reviewer or
advisor, and a fast model for most implementation tasks. The cost per step becomes irrelevant; the
constraint is quality where it decides the outcome.

The correction every new project should adopt from day one:

> Keep an **alias** in `task.agentModelOverrides` and the **concrete selector only in `modelRoles`**.

Why: the harness's model presets snapshot `modelRoles` and *not* `agentModelOverrides`. Concrete selectors
in the overrides make switching the group a manual edit in every role — the exact "switch engine in one
operation" failure.

The `judge` role is special: its fallback chain **only** falls back to other compatible classifiers, and if
all fail the judgment fails rather than degrading to a chat model. That is invariant I5 (a missing tool is
`blocked`, never a fallback) implemented by the harness itself.

## 4.7 What a good role contract contains

Distilled from working rosters:

1. A one-line description with verb and object — it is what the harness shows when choosing a role.
2. The input it receives, named concretely ("a slice with an explicit owner, the acceptance criterion, and
   the `in-progress` issue that authorizes touching code").
3. **The boundary stated as a refusal**, with the return value: "without that, it returns `blocked` saying
   exactly what is missing."
4. Evidence obligations: what proof it must deliver, and that a unit test is not proof of the real path.
5. What it must never do to make progress: change runtime, swap toolchain, widen scope, silence a symptom,
   edit what it does not own, approve a gate.

Anti-pattern: a role whose prohibitions are shorter than its instructions. Every file that works has a
longer "cannot" section than "can".

## 4.8 A minimal dispatch brief

```markdown
# Slice s01-t02 — authenticated ticket creation

## Role
42-implementation-backend

## Owns
- app/server.py
- app/store.py
- app/tests/test_tickets.py

## Criterion
2. A client can create a ticket with a title and a body; the API returns 201 and the ticket id.

## Evidence required
- `python3 -m unittest discover -s app/tests -v` → observed result
- `python3 app/scripts/smoke.py` → observed result
- files touched, what was left out, blockers

## Cannot
- edit `app/scripts/smoke.py`, `AGENTS.md`, `.pace/`, or any accepted decision
- commit, push, open a PR, or change the verification command
- declare a criterion proven from reading only
```

The brief is short because the role file holds the standing rules. The brief holds only what is specific to
this slice.

## What this does not cover

The harness's exact subagent frontmatter and discovery rules; those are in
[`../omp/03-agents.md`](../omp/03-agents.md). The process that decides when to dispatch is in
[`05-process.md`](05-process.md). The durable version of these roles is in
[`../methodology/04-durable-teams.md`](../methodology/04-durable-teams.md).
