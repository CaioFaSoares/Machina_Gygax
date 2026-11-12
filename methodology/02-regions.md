# 2. Regions, not agents

## 2.1 Why the unit is wrong today

"Agent" is an **instance**: a process, a model, a session, a context. Everything that matters for organizing
work is a property of something longer-lived:

- which files a piece of work may touch;
- what it is allowed to do without asking;
- which model group executes it;
- what proves it is done.

When the instance is the unit, those four properties get re-attached to every new instance, and they drift.
The evidence is easy to find: one project carries 18 concrete model selectors keyed by role; another carries
`model:` in the role file; a third says the model is *not* part of the role contract. Three answers to the
same question, because the unit was a persona rather than a piece of the development surface.

## 2.2 Definition

A **region** is a durable slice of the development surface with four declared fields:

| Field | Question it answers | Example |
| --- | --- | --- |
| **Paths** | what it owns | `server/internal/domain/**`, `app/web/src/**`, `docs/**` |
| **Contract** | what it may do, and what it must refuse | tools, prohibitions, evidence obligations, what it must escalate |
| **Engine** | what executes it | a model group + budget + fallback policy |
| **Gate** | what proves it | the verification command and the acceptance criteria |

A region outlives any particular agent run, and the four fields are independent: you can change the engine
without touching the contract, split a region without changing who owns which path, or tighten a gate
without renegotiating the charter.

This is the same instinct as a `roles_by_step` map, taken one step further: instead of "which of 18 personas
acts in this step", the question becomes "which region owns this work, and what is its engine right now".

## 2.3 The region table

Seven regions cover most software work. The table is a starting frame, not a canonical list.

| Region | Owns | Typical gate | Notes |
| --- | --- | --- | --- |
| **Core / backend** | domain, application, persistence adapters | build + the spec's verification command | the region that most often needs a stronger (expensive) engine |
| **Interface / frontend** | routes, components, design-system usage | build + smoke of the real surface | UI proof is visual; the gate must name the surface, not a unit test |
| **Data** | schema, migrations, contracts, import/export | migration check + a real read/write against a copy | migrations are the classic "one writer" case |
| **Infra / release** | compose files, CI, packaging, deploy | the release pipeline itself, dry-run where possible | the region where "it works locally" is worth least |
| **Docs / canon** | `docs/`, ADRs, glossary, process files | coherence check + the owner's read | write access is the narrowest here, and the guard matters most |
| **Review / verification** | no paths | a verdict with evidence | read-only by contract; never fixes what it finds |
| **Research** | `_research/`, spikes, comparisons | a written artifact with sources | the only region where "no code" is the normal output |

Two rules make the table useful:

1. **A path belongs to exactly one region.** Overlap is the failure mode; a shared file is transferred whole,
   never co-owned.
2. **A region can be empty.** A project with no frontend simply has no interface region, rather than a
   frontend role that never acts.

## 2.4 Engines and model groups

The user-facing requirement is: *swap the model group of a region in one operation, without rewriting
contracts and without restarting the work.*

Three layers must stay separate for that to work:

| Layer | Lives in | Changes when |
| --- | --- | --- |
| **Contract** (paths, tools, prohibitions, gate) | the region file | the work changes |
| **Engine** (alias → model group, budget, fallback) | environment config, keyed by region | cost, quality, or a provider incident |
| **Account / provider** | machine-level routing | credentials or plan changes |

Why the alias indirection is mandatory: the harness's model presets snapshot the role table (`modelRoles`) but
not the per-agent override table (`task.agentModelOverrides`). A concrete selector in the override table
therefore makes a "switch the group" operation impossible. With an alias in the override and the concrete
selector only in `modelRoles`, a preset switches every region that points at it in one move.

The swap contract, stated as behavior:

- **New work uses the new engine immediately; in-flight work finishes on the old one.** Otherwise a swap
  mid-iteration invalidates the verification that is running.
- **The swap is recorded.** A receipt from before the swap carries the engine that produced it; a comparison
  across engines is only meaningful if both are named.
- **Fallback is part of the engine, not of the contract.** A judge that falls back to a chat model is a
  different engine, and must be visible as such.
- **Budget belongs to the engine.** A region with a cheap engine and a region with an expensive one should not
  share a per-turn ceiling by accident.

## 2.5 Working like a team

The minimum viable team is four functions, not eighteen personas:

| Function | Contract | Never does |
| --- | --- | --- |
| **Lead** | plans the sprint from derived state, splits into regions, integrates results, keeps the map | write product code, pass a gate, own a file |
| **Region owner** | executes inside its paths, returns structured evidence | touch another region's path, widen scope, declare unobserved verification |
| **Reviewer** | independent read-only verdict (`agree / challenge / block`, or `correct / incorrect`) | fix what it reviews, approve |
| **Verifier** | runs the declared command and records exit code and output | interpret, rephrase, or accept a claim |

Two supporting functions appear when the team grows: a **clerk** (derives state, never decides) and a
**researcher** (produces artifacts, never code). Both are cheap engines.

The team's protocol is document-shaped, not conversation-shaped:

- the lead dispatches a **slice** (paths, criterion, owner region, expected evidence);
- the owner returns a **structured report** (files touched, per-criterion evidence, what was left out,
  blockers);
- the verifier returns **measured output**;
- the reviewer returns a **verdict with `file:line`**;
- the lead integrates and writes the **record** (what changed, what is proven, what is open).

That is the shape already used in the ticket loop and in the examples; the only new element is that the
*dispatcher* is a durable role rather than the current chat session.

## 2.6 Sprint planning with regions

The plan is a projection, not a document that stores its own truth:

```
state (derived) → candidate slices (from the spec) → regions + owners + edges → plan → owner's single go
```

| Step | Produced by | Owner's input |
| --- | --- | --- |
| what exists, what is blocked | code, from the tree | — |
| candidate slices | lead, from spec criteria | — |
| region assignment and edges | code, over the declared region table | confirms or reassigns |
| order and parallelism | code, from the dependency graph | — |
| the plan itself | lead | **one** go/no-go, or a change |

The important property: the owner is never asked "what should the sprint be". They are asked to accept or
adjust a plan whose slices, owners and edges already exist as facts.

## 2.7 Failure modes

| Failure | Symptom | Guard |
| --- | --- | --- |
| **Region sprawl** | 12 regions, each with a charter, none with work | cap the table at what has files; an empty region is deleted, not documented |
| **Ownership drift** | a path appears in two regions | one path, one region; the dispatch refuses an unowned or doubly-owned path |
| **Engine swap mid-flight** | verification passes under one engine and the receipt names another | swap applies to new work; the receipt names the engine that produced it |
| **Region as an excuse** | "the data region decided" replaces a gate | a region has no authority; only the gate and the owner do |
| **Persona creep** | roles re-created per region with personalities | the contract is about permissions, tools and refusals, not character |
| **Lead becomes a second tracker** | the plan is edited by hand and drifts | the plan is regenerated; the only persistent record is the receipt/decision log |

## 2.8 Open questions

1. Does a region own its **conventions** (naming, test stance, error style) or does one project-wide contract
   own them?
2. Is the **gate** per region or per criterion? A criterion that spans backend and UI has no single region to
   own it; today it is proven by integrated verification.
3. What is the smallest viable **lead** — a durable agent, or a command plus a plan artifact?
4. When a region's engine is swapped, should its past receipts be re-judged? Re-judging rewrites history; not
   re-judging leaves a mixed record. The current answer is: don't re-judge, do name the engine.

**Next:** [`04-durable-teams.md`](04-durable-teams.md) for the long-lived version of these regions.
