# 4. Durable teammates, the team lead, and a knowledge base that grows

This is the connecting document: what changes when agents stop being one-shot subagents, how a durable
**lead** plans sprints the way the main chats do today, and how a knowledge base can keep accumulating tools,
methodologies and lessons without turning into noise.

It depends on three facts: the subagent contract in [`../docs/04-agents.md`](../docs/04-agents.md), what
durable runtimes actually guarantee (the research cards in [`../research/durable-agents.md`](../research/durable-agents.md)),
and the interaction rules in [`01-guiding.md`](01-guiding.md).

## 4.1 Two clocks

| | **Task** (today's subagent) | **Teammate** (durable) |
| --- | --- | --- |
| Lifetime | one dispatch | days to months |
| Identity | an id in a transcript | a name, an inbox, a role, credentials |
| State | the prompt | checkpointed state that survives restarts |
| Memory | none (returns prose or a structured report) | its own notes, plus the team's knowledge base |
| Trigger | the lead's dispatch | dispatch, message, schedule, or an event |
| Failure | the slice is blocked | it can be *resumed*, or it can be *stuck* — and both must be visible |
| Cost | per run | always-on or scheduled; needs a budget, not a price |
| Authority | what the slice says | what the charter says, with approval boundaries |

The distinction is not "more capable agent". It is **who owns the continuity**. A task is remembered by the
transcript; a teammate is remembered by itself.

## 4.2 What a durable runtime actually has to provide

From the durable-agent cards, the mechanical minimum:

| Requirement | Why | Seen in |
| --- | --- | --- |
| **Commit before showing** | a conversation that is displayed but not stored lies about its state | pi-durable |
| **Checkpoint per step, resume on reopen** | a crash mid-turn must not lose the turn or repeat it blindly | pi-durable |
| **Restart limit** | a deterministic crash loop must end as a failure, not spin forever | pi-durable (`restartLimit`, default 5) |
| **Sleep / wake** | waiting for a schedule or a dependency must not hold a process | pi-durable (`sleepUntil`, `onWake` for evictable hosts) |
| **Replay safety declared per tool** | re-running a side-effecting call after a crash is worse than an error | pi-durable (`replay: "safe"` opt-in) |
| **Own inbox; queues while busy** | a teammate receives work while it works | pi-durable (`pi.inbox`), Dots, Grok Bot |
| **Own computer / workspace** | it must operate tools the way a person does | Dots, Grok Bot (shared per user, not per bot) |
| **Approval boundaries as data** | allow / require approval / block, per action class | Dots Custom Rules + auto-review; Grok Bot Auto Review |
| **Observable task graph** | the human must see what is live, waiting, or stuck | pi-durable (`watchTaskGraph`) |

Two honest limits, both stated by the sources: durability does **not** solve context (long-running
conversations still need compaction), and idempotency of an external action is the tool author's job, not the
runtime's.

## 4.3 What does not change from the subagent model

Durable does not mean autonomous in the sense that matters. Four invariants survive intact:

1. **One writer per file.** A teammate owns paths, not code in general.
2. **The gate is not delegated.** A durable teammate never passes a human gate, whatever its uptime.
3. **Evidence or silence.** Uptime is not proof; the verification command still decides.
4. **The lead does not write product.** A teammate that plans is a coordinator, and coordinators coordinate.

What *does* change: the escalation path. A task that cannot proceed returns `blocked`; a teammate that cannot
proceed must not silently idle — it must put the question in its inbox owner's queue, with the guided question
shape from [`01-guiding.md`](01-guiding.md).

## 4.4 The org chart, with lifetimes

```mermaid
flowchart TB
  O["owner<br/>decides · approves gates"] --> L["lead<br/>durable · plans · integrates · holds the map"]
  L --> R1["region owner<br/>durable identity · owns paths"]
  L --> R2["region owner"]
  L --> RV["reviewer<br/>read-only · verdict"]
  L --> V["verifier<br/>code · exit code + output"]
  R1 --> T1["task<br/>ephemeral · one slice"]
  R2 --> T2["task"]
  L -.->|"messages, not shared memory"| KB[("knowledge base<br/>decisions · receipts · lessons · tools")]
  R1 -.-> KB
  RV -.-> KB
```

| Role | Lifetime | Persistent state | Authority |
| --- | --- | --- | --- |
| **Owner** | forever | the decisions log, the canon | every gate |
| **Lead** | project-long | the plan, the open questions, the map | propose, dispatch, integrate |
| **Region owner** | project-long | its paths, its conventions, its engine | execute inside paths |
| **Reviewer / verifier** | per sprint or long-lived | verdicts, measured output | reject, never approve |
| **Task** | minutes to hours | none | the slice |

The hierarchy is not a chain of command for decisions. It is a chain of **custody**: who holds the state
between sessions. Decisions always terminate at the owner.

## 4.5 The lead, concretely

Today the lead is the main chat: the role that routes work, integrates results and is the only one that
writes a proposal. It works because the owner is present; it fails at the two moments the owner is not:

- **resuming after a break** — the plan lives in the conversation, so it is re-derived from the tree;
- **planning the next sprint** — the candidate slices and edges are rebuilt by hand.

A durable lead changes exactly those two things, and nothing else:

| Lead does | Lead does not |
| --- | --- |
| derive state, propose the next sprint as a plan artifact | choose the sprint, or open it |
| split criteria into slices, assign regions, name edges | invent a region or a path |
| dispatch tasks, collect reports, run the integrated verification | write product code |
| keep the open-questions list current, per artifact | mark anything done |
| ask the owner **one** guided question at the gate | batch the owner's decisions |

Two mechanics make it trustworthy rather than another dashboard:

1. **The plan is regenerable.** It is a projection over spec criteria, the region table and receipts; hand
   edits are findings, not input.
2. **The inbox is the only channel.** A teammate's work arrives as a message with a receipt, not as a shared
   mutable context. Copies of state are how two truths are born.

Sprint planning becomes: `derive → propose slices → assign regions → compute order → show the plan → one go`.
The owner's role is the one they already have: accept, adjust, or reject.

## 4.6 The knowledge base that keeps growing

Four stores, each with a different owner and a different gate. They must not merge, and none of them is a
chat log:

| Store | Holds | Written by | Admission gate |
| --- | --- | --- | --- |
| **Decisions** | what was chosen, by the owner, with the alternatives | owner only | folder = status; one decision per file |
| **Receipts** | verdict + human decision pairs, with the engine named | code | append-only; idempotent by hash |
| **Method** | lessons about *how we work* — failed gates, reworded questions, traps | lead/agent, reviewed by owner | evidence-backed; contradicts an existing lesson → supersede, not append |
| **Tool & methodology research** | what other systems do, and what is abstractable | research region | a card must state a tension; status changes only on observed use |

Three properties turn accumulation into growth:

1. **Classification before storage.** Extract, then classify by **scope** (user / thread / project),
   **durability** (lasting / one-off) and **authority** (descriptive / permission), and let a deterministic
   gate write only durable, descriptive, in-scope items. A lesson about a provider incident is durable; "the
   build is red right now" is not.
2. **Contradiction and staleness are first-class.** A new lesson that contradicts an old one supersedes it
   with a pointer; a lesson tied to a pinned version or a file path becomes `stale` when the pin or the path
   changes.
3. **The base is read, not merged.** The planner reads lessons and open questions; a region owner reads its
   conventions and the decisions that govern its paths; the reviewer reads criteria and prior findings.
   Nobody pastes the base into a prompt wholesale — the same rule as "one fact, one home", applied to memory.

Harness² adds the missing loop on top: a **persistent improvement store** for the harness itself — adopted
changes plus evidence-supported lessons — so that refining the method is a measured activity rather than a
rewrite every six months.

## 4.7 Failure modes

| Failure | Why it happens | Guard |
| --- | --- | --- |
| **Identity drift** | a teammate's charter slowly absorbs responsibilities nobody assigned | charter is a file; changes are decisions |
| **Memory poisoning** | a wrong lesson is admitted once and read forever | evidence requirement + supersession + named source |
| **Stale authority** | a lesson from an old engine or version keeps steering | pin the artifact the lesson depends on; mark stale |
| **Autonomy without gates** | "it is always on, so it can decide" | the gate is the owner's; a teammate's uptime grants nothing |
| **Always-on cost** | durable teammates run on schedules and on events | budget per region, per teammate; idle is a state, not a default |
| **Duplicate work** | two teammates own overlapping interests | one path per region; inbox before action |
| **The team becomes the excuse** | "the team agreed" replaces a receipt | every consequential action leaves one |

## 4.8 Open questions

1. **Where does the lead's plan live** — a file in the tree (regenerable) or in its durable state? A file is
   auditable and can drift; durable state is authoritative and invisible. The current bias is: the file is
   the artifact, the state is a cache.
2. **How many durable agents before the owner loses the map?** The orchestrator tools converge on "few, with
   a board"; the region table converges on "one per region that has work".
3. **Does a region owner remember across projects?** Today's roster is per project. Cross-project memory is
   exactly where noise and leakage live.
4. **What is the unit of a lesson** — a sentence, a file, a diff to the harness? Harness² suggests "an adopted
   harness change plus its evidence"; receipts suggest "a finding plus a decision".
5. **Who reviews the knowledge base?** A base with no reviewer is a rumor aggregator; a base reviewed by the
   lead alone is a monoculture.

**Next:** [`durable_flows/README.md`](durable_flows/README.md) for the generic workflow version of these
ideas.
