# Durable flows — definitions, evidence, and execution

This directory is a **design proposal** for applying ICM to authored, versioned workflows. A flow may
describe software delivery, a campaign, research, an audit, or another domain; the seven-step software
sequence is only one preset. Nothing here is implemented in this repository, and nothing here authorizes
code.

The durable lifecycle:

> edit draft → validate → explicitly publish an immutable version → create an instance pinned to that
> version → execute → pause safely → resume from durable facts → complete, cancel, or require reconciliation.

A projection may show derived readiness, but original intake, published versions, checkpoints, reports,
verification evidence and owner decisions are durable facts. Delegated policy transitions never impersonate
owner decisions. One project authority coordinates writes at a time.

## Why this exists

The seven-step tree assumes the work is a sequence of documents. Some work is better described as a **flow**
that runs repeatedly: a content pipeline, an audit, a research loop, an approval process. The same invariants
apply, but the unit of state is an **instance** of a published definition, not a single sprint card.

## The model in one page

| Concept | Definition | Who may change it |
| --- | --- | --- |
| **Definition** | an editable graph of steps, artifacts, gates and edges | the author, in a draft |
| **Version** | an immutable snapshot of a definition, with a hash | the owner, by publishing |
| **Instance** | one run pinned to one version | the authority, by creating it |
| **Checkpoint** | a durable record after each step: inputs, output hash, verdict, decision | code |
| **Receipt** | the verdict + owner decision pair for a gate | code + owner |
| **Projection** | a derived view of readiness, blockers and progress | anyone; it stores nothing |

The lifecycle is deliberately conservative:

1. A draft is editable and cheap.
2. Validation is code; it fails closed on a bad graph.
3. Publishing a version is an explicit owner act; the version is immutable.
4. An instance is pinned to a version; it cannot silently follow a newer one.
5. Execution writes a checkpoint after each step.
6. A pause is safe: resuming reads the checkpoints, not the conversation.
7. Completion, cancellation or reconciliation is an explicit terminal state.

## What a flow must declare

- **Inputs** with a schema and a source;
- **steps** with one job, one output and one check;
- **edges** with an acyclic dependency graph;
- **gates** with an owner and an evidence requirement;
- **policies** for retry, timeout, cost and escalation;
- **terminal states** and the reconciliation rule for an uncertain effect.

The same split as the seven-step process: the definition is the factory, the instance is the product, and a
receipt is the evidence.

## What is intentionally not specified

- A storage engine. The durable facts are documents and append-only logs; a database is an implementation
  choice.
- A scheduler. A flow can be driven by a human, a cron, an event or a queue; the method does not require one.
- A UI. A projection can be a CLI, a panel or a page; it must not become a second source of truth.
- A distributed transaction protocol. If an effect is uncertain, the flow requires **reconciliation**, not a
  guess.

## Relationship to the rest of the repository

| Document | Relationship |
| --- | --- |
| [`../05-icm.md`](../05-icm.md) | the folder grammar a flow's steps still use |
| [`../gates/README.md`](../gates/README.md) | the gate and receipt layer a flow reuses |
| [`../02-regions.md`](../02-regions.md) | the ownership model for a flow's steps |
| [`../04-durable-teams.md`](../04-durable-teams.md) | the teammate model that can operate a flow |
| [`../../examples/relay/README.md`](../../examples/relay/README.md) | a small simulation of the durable inbox/checkpoint pattern |

## Open questions

1. **Version pinning vs. hot fixes.** A security fix may need to apply to a running instance without
   re-publishing the definition. The current answer is: publish a patch version and migrate explicitly; no
   silent hot fix.
2. **Compensation vs. retry.** A failed side effect can be retried only if it is idempotent or if the flow
   declares a compensation. The default is reconciliation.
3. **Cross-instance concurrency.** One authority per project is simple but limits throughput. A lease model is
   the obvious next step, but it needs a failure detector the method does not have.
4. **Definition evolution.** A new version may invalidate an old checkpoint. The safe rule is to keep the old
   version available for the life of its instances.
5. **Evidence retention.** A receipt can outlive the artifact it judged. The retention policy belongs to the
   project, not to the method.

## What this is not

- Not an implemented runtime. It is a boundary document for a future one.
- Not a replacement for the seven-step process. It is a generalization for work that repeats as instances.
- Not a reason to add a scheduler before the simple tree is working. The ladder still applies: chat → saved
  prompt → folders and one agent → command → gate → loop → durable flow.

**Next:** [`../04-durable-teams.md`](../04-durable-teams.md) for the teammate model, or
[`../../examples/relay/README.md`](../../examples/relay/README.md) for the simulation.
