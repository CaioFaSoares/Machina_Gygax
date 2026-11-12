# Durable agents — continuity, not autonomy

**Read:** 2026-11. **Status:** `evaluated` (design patterns; the Relay example is a simulation).

## The mechanism

A durable teammate is an agent with a lifetime longer than one dispatch: it has an identity, an inbox, a
checkpointed state, a schedule or event trigger, and a budget. It can be resumed after a restart, and its
failures are visible as `stuck` or `blocked` rather than disappearing with the process.

The minimum mechanics observed across public systems:

| Requirement | Why it matters |
| --- | --- |
| Commit before showing | a conversation displayed but not stored lies about its state |
| Checkpoint per step | a crash must not lose the turn or repeat it blindly |
| Restart limit | a deterministic crash loop must end as a failure, not spin |
| Sleep / wake | waiting for a schedule must not hold a process |
| Replay safety per action | re-running a side-effecting call after a crash is worse than an error |
| Own inbox, queued while busy | a teammate receives work while it works |
| Approval boundaries as data | allow / require approval / block, per action class |
| Observable task graph | the human must see what is live, waiting or stuck |

## What is worth abstracting

- **The checkpoint is the state.** Not the chat, not the model's memory.
- **The inbox is the only channel.** Work arrives as a message with a receipt, not as shared mutable context.
- **Replay safety is declared by the tool author.** The runtime cannot infer idempotency.
- **Approval boundaries belong in data**, so the owner can change them without a code deploy.
- **A durable agent still cannot pass a human gate.** Uptime grants nothing.

## The tension

- Durability does not solve context: long conversations still need compaction.
- An always-on agent needs a budget, not a price per run; idle is a state, not a default.
- Cross-project memory is where leakage and noise live; today's roster is per project for a reason.
- A durable teammate that silently idles is worse than one that blocks loudly.

## In this repository

- [`../methodology/04-durable-teams.md`](../methodology/04-durable-teams.md) — the org chart and the
  knowledge base.
- [`../examples/relay/`](../examples/relay/README.md) — a runnable simulation of the inbox/checkpoint/resume
  pattern.

## Sources

- OpenAI Dots, Grok Bot, and `pi-durable` design notes as summarized in the durable-agent research cards.
- The public claims are read at README/design level; they are not reproduced as benchmarks here.
