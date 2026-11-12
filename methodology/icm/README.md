# ICM — the method behind the grammar

This directory is the general method: where it came from, what it guarantees, how a workspace is shaped, and
where it loses. The normative grammar used by this repository is in [`../05-icm.md`](../05-icm.md); the
gate layer is in [`../gates/`](../gates/README.md).

Read it in order:

| File | Question |
| --- | --- |
| [`01-method.md`](01-method.md) | What is ICM, and why replace framework orchestration with a folder tree? |
| [`02-contract-and-check.md`](02-contract-and-check.md) | What makes a stage contract and a check real? |
| [`03-state.md`](03-state.md) | Where does state live, and how is it derived? |
| [`04-in-practice.md`](04-in-practice.md) | How does the same method look across four delivery types? |
| [`05-limits.md`](05-limits.md) | When is ICM the wrong tool, and what is not proven? |

The short version:

- **Structure is orchestration.** Numbered folders carry the sequence; markdown carries the contract and the
  state; scripts do the mechanical work that does not need a model.
- **One artifact per step, one check per step.** A step is done when its output exists and its check passes.
- **Status is what exists**, not a field in a tracker or a sentence in a conversation.
- **A human (or a named check) decides at each boundary.** The method is for sequential, reviewed work.
- **One fact, one home.** A link that resolves is cheaper than a copy that is almost right.

The rest of the directory explains the forks, the failure modes and the evidence.
