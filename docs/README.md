# docs — the method in operation

This directory is the shortest honest path from "I have an agent" to "I can trust what it says". It is the
system layer: what the machinery is, what it guarantees, where the human sits and what happens when the
work goes wrong.

It is not a product manual and it is not the grammar. The normative folder grammar is in
[`../methodology/05-icm.md`](../methodology/05-icm.md); the harness's concrete mechanics are in
[`../omp/`](../omp/README.md); the guided assembly is in [`../onboarding/`](../onboarding/README.md).

## Reading order

| File | What it answers | Read it when |
| --- | --- | --- |
| [`01-system.md`](01-system.md) | the five layers and the loop that connects them | first |
| [`02-harness.md`](02-harness.md) | what the harness is, how state is derived, the command, the hooks, the receipt | you are building or operating the machinery |
| [`03-judgment.md`](03-judgment.md) | what the optional judge may and may not say; gates, verdicts, calibration, privacy | you are adding a probabilistic check |
| [`04-agents.md`](04-agents.md) | the role roster, its invariants, dispatch and model routing | you are dispatching work |
| [`05-process.md`](05-process.md) | the seven steps, artifacts, status, tickets, the loop, test policy | you are running a cycle |
| [`06-examples.md`](06-examples.md) | the four synthetic projects and what each teaches | you learn by example |
| [`07-lessons.md`](07-lessons.md) | what went wrong, what changed and what is still unproven | before you invent a rule |
| [`08-recipe.md`](08-recipe.md) | the portable recipe for a new project | you are starting |
| [`09-open.md`](09-open.md) | open decisions, risks and the honest boundary | before you promise an outcome |

## The method in one paragraph

Work moves through seven numbered steps, each with one artifact and one human gate. The folder a file lives
in is its status, so no file needs a status table. A command derives the current step; hooks block writes
that would pass a human gate, warn when an artifact changed after its verdict, and stop the turn when a gate
is missing. Before the owner reads anything, an optional judge answers atomic yes/no questions about the
artifact and code combines the answers into a verdict plus a content-addressed receipt. The owner's decision
is recorded next to the receipt, producing the `(verdict, decision)` pairs that would calibrate the judge.
Execution is done by specialized roles with fixed ids, closed tool lists and one writer per file,
dispatched by code, never by the judge. Facts are measured by running the thing; prose is judged by the
model.

## Evidence convention

| Tag | Meaning |
| --- | --- |
| `[doc] path` | the rule or design is written at that path |
| `[code] path` | the rule is implemented at that path |
| `[run] what` | the behavior was observed in execution; the command or artifact is named |
| `[INFERENCE]` | the author's reading, not stated by a source |

What is written and what was executed are kept apart. The gap between them is the subject of
[`07-lessons.md`](07-lessons.md).

## What this directory is not

- Not a status board. There is no live project here; the examples are synthetic and dated.
- Not a framework. The structure replaces framework-level orchestration; subagents are optional.
- Not a guarantee of good decisions. It guarantees that a decision has a home, an owner and a reason.
- Not a benchmark. The limits are stated in [`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md).

## Where to go next

- To **build a project**: [`../onboarding/03-assembly.md`](../onboarding/03-assembly.md).
- To **operate the harness**: [`../omp/README.md`](../omp/README.md).
- To **see a complete tree**: [`../examples/beacon/README.md`](../examples/beacon/README.md).
- To **run the method as code**: [`../tools/README.md`](../tools/README.md).
