# 3. Agents

An agent file is a **contract for a bounded worker**. It is not a personality, a prompt dump or a second
process owner. omp discovers user agents at `~/.omp/agent/agents/*.md` and project agents at
`.omp/agents/*.md`; the `task` tool selects one by name.

This file covers the contract, the patterns and the dispatch brief. The process that decides when to dispatch
is in [`../docs/05-process.md`](../docs/05-process.md); the method's role families are in
[`../docs/04-agents.md`](../docs/04-agents.md).

## 3.1 The definition shape

omp requires `name`, `description` and `systemPrompt` (the body of the markdown). Useful optional fields:

| Field | Shape | Effect |
| --- | --- | --- |
| `tools` | CSV or array | the closed tool list; absent means the default built-in set; `[]` means no built-ins |
| `spawns` | `*`, CSV or array | which agents this agent may spawn; absent + `tools` includes `task` becomes `*` |
| `blocking` | boolean | `true` waits for the child in the same turn |
| `model` | selector, CSV or array | an environment override; prefer `task.agentModelOverrides` |
| `thinkingLevel` | level | effort for this agent |
| `output` | schema | the structured return shape |
| `structured` | boolean | force the structured-output contract |
| `autoloadSkills` | names | skills injected before the first child prompt |
| `readSummarize` | boolean | disable structural summaries in the child's `read` |
| `prewalk` | boolean/selector | hand off the first edit to a cheaper model |
| `advisor` | boolean/selector | run an advisor for the child |

The method's rule: **do not put a concrete model in the role.** The role is portable; the model is
configuration. If you use `model`, use an alias such as `"@review"` and define the alias in `modelRoles`.

## 3.2 A role file that works

```markdown
---
name: 42-implementation-backend
description: Implements one backend vertical slice inside its declared files, with executed evidence.
tools: ["read", "grep", "glob", "bash", "edit", "write"]
spawns: []
blocking: true
---

# 42 — backend implementer

Read `AGENTS.md` and `docs/PROCESS.md` first. They apply in full.

## Position
You report to the coordinator. You receive one ticket with an owner, a criterion, owned files and a
verification command. You return a structured report to the coordinator.

## Do
- Implement only the criterion in the ticket.
- Touch only the files listed under `Files:`.
- Run the declared verification and record the exact command and observed result.
- Stop and report if a dependency or a decision is missing.

## Do not
- Write outside the owned files.
- Commit, push, tag or open a pull request.
- Edit `AGENTS.md`, `.pace/`, `.omp/`, an accepted decision or the verification command.
- Declare a criterion proven from reading only.
- Switch runtime, language or toolchain because something is missing. Report `blocked`.

## Evidence
Return the command and the observed result for every criterion. A partial result is not a pass.

## Return format
status: ok | blocked
files: [paths touched]
evidence:
  - criterion: <id>
    command: <exact command>
    result: <observed result>
left out: <what was not done>
blockers: <what is missing>
```

The prohibitions are longer than the instructions on purpose. A role's value is what it refuses to do when
progress is tempting.

## 3.3 Three patterns

### Coordinator / lead

Owns no product files. Derives state, splits slices, dispatches, integrates, keeps the map. It is the only
agent that writes a proposal to the owner.

```markdown
---
name: 00-lead
description: Routes work, dispatches slices, integrates results and writes proposals. Owns no product code.
tools: ["read", "grep", "glob", "task", "todo", "write"]
spawns: ["01-reviewer", "20-architecture", "30-slicer", "42-implementation-backend", "43-implementation-frontend", "60-sprint-review"]
blocking: false
---
```

### Reviewer

Read-only. Reads the spec, the diff and the evidence; returns a verdict with `file:line`. It does not fix what
it finds, and it does not approve a gate.

```markdown
---
name: 01-reviewer
description: Reviews a decision packet or a delivery against criteria and returns agree, challenge or block with evidence.
tools: ["read", "grep", "glob"]
spawns: []
blocking: true
---
```

### Explorer / scout

Read-only. Maps an unfamiliar subsystem, returns file paths and line ranges, not a plan. It is the cheapest
way to avoid a cold read by the main session.

```markdown
---
name: 54-code-reader
description: Explains a code path with file:line anchors. Does not patch, judge or recommend.
tools: ["read", "grep", "glob"]
spawns: []
blocking: true
---
```

Other useful shapes: a **verifier** that runs one command and records the exit code; a **slicer** that turns
criteria into vertical slices and edges; a **data** role that owns schema and migrations; a
**troubleshooter** that investigates one delimited failure without silencing it.

## 3.4 One writer per file

The most important invariant. Two agents editing one file is the failure mode that costs the most time to
untangle.

- The ticket names the owner and the files **before** dispatch.
- A file appears in exactly one ticket.
- If two slices need the same file, transfer the whole file to one owner; do not interleave edits.
- A subagent that writes outside its owned files stops the loop. No negotiation.

omp's task isolation can give a subagent its own worktree. That prevents a collision in the working tree; it
does not change the ownership rule. The merge is still the coordinator's job.

## 3.5 A dispatch brief

The brief is short because the role file holds the standing rules. It holds only what is specific to the
slice:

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

Five sections: **Role**, **Owns**, **Criterion**, **Evidence required**, **Cannot**. If a section is missing,
the subagent will improvise it.

## 3.6 Structured returns

A free-form report is hard to aggregate. Prefer a structured return:

```json
{
  "status": "ok",
  "files": ["app/server.py", "app/store.py"],
  "evidence": [
    {"criterion": "2", "command": "python3 -m unittest discover -s app/tests -v", "result": "12 passed"}
  ],
  "left_out": [],
  "blockers": []
}
```

With `structured: true` (or the task's `outputSchema`), omp gives the child a `yield` tool and validates the
shape. The coordinator can then aggregate without parsing prose.

## 3.7 Validating a roster

A small check catches most roster defects:

```sh
python3 tools/omp_agents.py --root . check
```

It flags:

- a missing `description` (the harness cannot choose the role);
- a missing `tools` list (the role gets the full built-in set by default);
- a concrete model in the role (portability defect);
- duplicate names;
- `spawns` on a non-coordinator;
- a missing prohibitions section.

The check is intentionally simple. It does not judge the quality of the prohibitions; the owner does.

## 3.8 Anti-patterns

| Anti-pattern | Why it breaks |
| --- | --- |
| **Persona creep** | a role with a backstory and no authority boundary; the model improvises permissions |
| **Model in the role** | a group switch becomes a manual edit in every file; copies diverge |
| **Over-broad tools** | a reviewer with `bash` and `edit` can fix what it was supposed to judge |
| **A role that approves** | the human gate is delegated; the receipt no longer means anything |
| **A role that copies the spec** | two homes; the copy wins in practice |
| **A role with no return format** | the coordinator gets prose and cannot aggregate |
| **A role with no owned files** | it will find something to edit anyway |
| **A roster of 18 roles with no work** | every unused role is a dispatch decision that produces nothing |

## 3.9 What omp gives you that a prompt does not

- A **closed tool list** per agent, enforced by the runtime.
- **Spawn policy** (`spawns`), so an implementer cannot recursively create an army.
- **Blocking vs background**, so the coordinator controls latency.
- **Structured output**, so the return is data.
- **A separate session file**, so the work is auditable after the fact.
- **Model routing by role alias**, so the environment can change without touching the contract.

The method uses all six. None of them replaces the owner's gate.

## What this does not cover

The full task-agent discovery and precedence rules. Read `omp read omp://task-agent-discovery.md`. The next
file, [`04-skills-commands-hooks.md`](04-skills-commands-hooks.md), covers the other file-as-data
capabilities.
