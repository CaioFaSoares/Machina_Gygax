# 3. Harness² — recursive agent harnessing

**Research card.** Source: <https://github.com/google-research/harness2> (Apache-2.0), paper *Harness²:
Recursive Agent Harnessing for an Open World* (arXiv 2610.14224), site <https://harness2.github.io>. Read at
README/paper-abstract level; not run in this repository.

## 3.1 What it claims

A **harness** is the system around a model that lets it act as an agent: prompts, tools, memory, skills and
orchestration. **Harnessing** is the process of optimizing that system. Harness² is a framework for optimizing
it **recursively**, with model weights fixed, on tasks the harness designer never saw.

Two levels of recursion:

| Level | What it does |
| --- | --- |
| **Task-level** | refines the execution harness for the current task through a contrastive **Propose–Probe–Compose** step: propose edits, probe their effect on the same task, compose a refined harness from the behavioral contrast **without ground-truth feedback** |
| **Harnessing-level** | updates a persistent **improvement harness** with each adopted harness and the evidence-supported lessons from each task, to guide future refinement |

Results reported: one step improves GLM-5 and Gemini 3.5 Flash over their base harnesses, with gains up to
11.5 points on WorkBuddy-Bench, 4.5 on JobBench, 11.8 pp on LAB's partial pass rate; more task-level
recursion budget gives more gain. Supports parallel and sequential recursion, OpenCode and Codex executors.

## 3.2 The eight editable components

The part worth stealing as a **taxonomy**, independent of the method:

| Group | Components | What they control |
| --- | --- | --- |
| Context construction | system prompt, guardrails, memory, skills | what the model knows and what it is forbidden to do |
| Tool interface | tool guidance, scripts | how the model is told to use tools, and what can be run |
| Delegation | subagents | how work is split and returned |
| Middleware | plugins | behavior inside the tool loop |

Eight names, no overlap, and every one is a file a human can read. That is a better decomposition than "prompt
engineering", and it maps cleanly onto what this repository already maintains: a role contract, a gates JSON,
a roster, a hook.

## 3.3 Why this matters

It validates the central claim of [`01-guiding.md`](01-guiding.md) from the outside: **the harness is the
variable, and the model is held fixed.** If harness edits can move a benchmark by double digits while weights
are frozen, then "which model" is the wrong first question, and "what does the harness let the model see and
do" is the right one.

It also describes the improvement loop we have been running by hand:

| Harness² term | What this repository already does |
| --- | --- |
| Propose | the gate produces findings; the agent proposes a fix or a new artifact |
| Probe | the gate re-runs on the changed artifact, and the verification command re-runs |
| Compose | the accepted change plus the rejected one are both kept in the record |
| Improvement harness | `receipts.jsonl` + the decisions log + the lessons file |
| Evidence-supported lessons | `docs/07-lessons.md`; the process-debt sections |

The difference is that this repository's loop refines the **artifact** and occasionally the **questions**,
while Harness² refines the **harness itself** — prompts, memory, tool guidance, subagent policy — and keeps a
separate store for lessons about how to refine.

## 3.4 The tension

- **No ground truth.** Composing from behavioral contrast without labels is clever and fragile: a contrast can
  be an artifact of one execution, and the framework's own evaluation still needs a judge and a benchmark.
- **Benchmarks are professional tasks with rubrics.** The gains are measured on JobBench/LAB/WorkBuddy, not on
  a private codebase with a live owner. Transfer is plausible, not proven.
- **The executor has unrestricted network and Codex runs with the sandbox disabled**, which the README itself
  flags as a risk to benchmark validity ("configure network restrictions before evaluation").
- **It optimizes for pass rate, not for cost, latency or auditability.** A harness that scores higher by doing
  three times the work is a different trade than the one a daily driver needs.
- **Autonomous harness edits are exactly the thing the gates exist to prevent** — the loop is safe in a
  benchmark because a wrong harness only costs a run; in a real repository it can change what "verified"
  means.

## 3.5 What is abstractable, in one line

**Name the eight components, keep the model fixed, and improve the harness with the same propose → probe →
compose discipline that the artifacts already get.** The improvement harness — a persistent store of adopted
changes plus evidence-backed lessons — is the missing piece in the loop: receipts exist per verdict, but no
store of *what we learned about the harness itself*.

## What this does not cover

A reproduction of the benchmark, or a claim that its gains transfer to a live product. The card is a
reference, not a plan. The next file, [`04-durable-teams.md`](04-durable-teams.md), applies the same
evidence discipline to long-lived agents.
