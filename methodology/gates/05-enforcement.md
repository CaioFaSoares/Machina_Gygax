# 5. Enforcement: the guard, the hook, the conductor and the loop

The gate produces a verdict. Enforcement is what makes the verdict matter. It has four small pieces, each
with one job, and they are deliberately separate from the judge.

## 5.1 The write guard

The guard runs on `tool_call` for `edit` and `write`, before the file is changed. It checks the declaration's
`guard` block:

- **Protected paths**: `.pace/gate/`, `.omp/hooks/`, `.omp/commands/`, `.omp/config.yml`. The enforcement is
  not editable by the enforced.
- **Owner-only paths**: `docs/decisions/accepted/`, `_rejected/`, `log.md`. The owner moves a decision; the
  agent does not.
- **Receipts**: any path matching `(^|/)receipts\.jsonl$`. Only code writes a receipt.
- **Owner-only fields**: a path + content pair. A step file may be edited, but not the line that says
  `human_check: done` or `status: done`; a sprint card may be edited, but not the line that says
  `status: open|closed`; an epic card may be edited, but not `state: delivered`.

```python
def guard_write(path, content, config):
    rel = realpath(path)
    if under_any(rel, config["guard"]["protected"]):
        return block("protected path")
    if under_any(rel, config["guard"]["owner_only_paths"]):
        return block("owner-only path")
    if re.search(config["guard"]["receipts"], rel):
        return block("receipts are written by code")
    for rule in config["guard"]["owner_only_fields"]:
        if re.search(rule["path"], rel) and re.search(rule["content"], content):
            return block(rule["why"])
    return allow()
```

Three properties make the guard usable:

- **Field-level, not file-level.** The agent can still write the rest of the card. A file-level block would
  make the agent useless on the artifact it is supposed to produce.
- **One home for the list.** The rules live in `gates.json`, which the owner reviews; the hook does not carry
  its own copy.
- **Blocked is not an error.** It returns a clear reason. The agent should report the block, not retry with a
  different spelling of the same write.

## 5.2 The freshness hook

The freshness hook runs after an `edit`/`write` and on `agent_end`. It calls `freshness(scope, step)` and, if
the state is `stale` or `no_receipt`, injects one instruction: run the gate for this step. It fires **once per
turn**, never in a loop.

Why once: a hook that repeats is a hook people disable. The owner needs to know that the verdict is about old
bytes; they do not need the same sentence after every tool call.

## 5.3 The stop hook

The stop hook runs on `agent_end`. It checks whether the current step has a receipt that is `current`. If not,
it fires one turn with the instruction to run the gate, then stops. It never blocks the session indefinitely;
if the gate cannot run (missing artifact, missing tool), the correct outcome is a visible `blocked`, not a
silent loop.

## 5.4 The status line

A small, always-visible projection:

```text
ICM e01-ticket-intake/s01-ticket-intake · 03-spec · spec: stale
```

The status line is not a source of truth. It is a reminder that the derived position and the freshness are
available without opening a file. If it contradicts the tree, the tree wins and the line is a bug.

## 5.5 The conductor

The conductor is a read-only command that answers:

- which epic/sprint/step is current;
- which gate belongs to the step;
- the last receipt and its freshness;
- the open issues that are eligible for dispatch;
- the candidate roles for the step, from the declaration;
- the dispatch package for a ticket, if one is selected.

It does not decide. It assembles the facts the owner needs to make one decision.

```text
$ python3 tools/icm_status.py --root examples/beacon status
epic    e01-ticket-intake    delivered
sprint  s01-ticket-intake    closed
current (none) — all steps are closed; marking the epic delivered is the owner's act.
```

The reference implementation returns the human act when the only thing left is a human act. It does not
invent a next step.

## 5.6 The implementation loop

The loop is the only component that writes product code through an agent. It is also the component with the
most explicit exit conditions.

```text
plan (read-only)
  → owner's go: role + owned files per ticket
  → snapshot disk: hash + mtime + git HEAD
  → dispatch one subagent with a structured brief
  → snapshot disk again
  → check: outside owned files? protected path? commit? declared blocker?
      yes → blocked, no negotiation
      no  → run the declared verification
  → judge per criterion: is there observed execution?
      all clean + exit 0 → ok, next ticket
      otherwise → retry with feedback assembled in code, ≤ max_iterations
      exhausted → blocked
  → close: generated block inside markers + the step gate
```

Rules:

- **Where:** the sprint must be `in-progress` and its current step `05` (tickets of `04`) or `06` (fix
  tickets under `## Fix tickets`).
- **The go is a human act.** `registerGo` requires the role to exist, at least one owned file, and no
  protected path.
- **Measured files exclude build outputs and caches.** A gate that reports `node_modules` as an unauthorized
  write is a gate people turn off.
- **The loop never commits, closes an issue, changes a `status:`, edits what is protected or switches tools.**
- **Resumption is derived from the receipt log.** A new session continues at the next ticket.
- **`close` writes only inside its own markers** (`<!-- loop:start … -->` / `<!-- loop:end -->`), never
  touching the rest of the step file, and refuses to overwrite a hand-written record.
- **A retry with no measured change stops as `blocked`.** Repeating an identical round is not progress.

## 5.7 What the enforcement does not do

- It does not decide whether the work is good. It decides whether the process was followed.
- It does not replace the owner's read. It makes the read cheaper and the bypass visible.
- It does not protect against a malicious agent that never uses the tools it is given. It assumes the
  harness's permission model; if the agent can bypass the hook (for example, by writing through a shell
  command the hook does not inspect), the guard is incomplete. Check the hook's coverage against the tools
  the role actually has.
- It does not make a bad process good. It makes a good process inspectable.

## 5.8 A minimal deployment

1. Add `tools/icm_status.py` to the repo; run it in CI and before a session.
2. Add `tools/icm_gate.py`; run it on the current step after an edit.
3. Add a `tool_call` guard that reads `.pace/gate/gates.json` and blocks the four owner-only patterns.
4. Add a `tool_result` freshness check that runs the gate once per turn.
5. Only then add a judge adapter.

The order is deliberate. The deterministic layers are useful on their own, and they are the ones that keep
working when the network, the model provider or the budget is unavailable.

**Next:** [`../01-guiding.md`](../01-guiding.md) for the interaction contract that makes the owner's read
cheap, or [`../../tools/README.md`](../../tools/README.md) for the working implementations.
