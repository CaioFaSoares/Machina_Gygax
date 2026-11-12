# Harness design — the harness is the variable

**Read:** 2026-11. **Status:** `using` (the reference harness is omp 18.18.9).

## The mechanism

A coding agent is not just a model. It is a model plus a harness: the system prompt, the tool surface, the
context construction, the memory policy, the delegation model and the middleware that runs inside the tool
loop. Two agents with the same weights and different harnesses behave differently, sometimes by double digits
on a benchmark.

The practical consequence: when an agent fails, the first question is not "which model?" but "what did the
harness let it see and do?".

## What is worth abstracting

| Primitive | Shape | Why it survives a vendor change |
| --- | --- | --- |
| **One path namespace** | `read` handles files, dirs, archives, SQLite, PDFs, notebooks, URLs, `ssh://` and internal schemes (`pr://`, `issue://`, `agent://`, `skill://`, `xd://`) | the model learns one interface instead of one tool per source |
| **Anchored edits** | a patch carries a content anchor and is rejected if the anchor moved | removes the "string not found" retry loop |
| **Typed fan-out** | subagents return a schema-validated object, not prose | parallelism without merge conflicts or parsing |
| **A second reader** | an advisor model reviews each turn in its own context | a persistent reviewer that does not pollute the doer's context |
| **Files as data** | skills, commands, hooks and roles are markdown/JSON in the repo | the human-editable artifact is a file, not code |
| **On-demand devices** | rarely used tools are invoked through a device namespace | keeps the active tool schema small |
| **A programmatic surface** | print/JSON, RPC, ACP | one agent, several hosts |

## The tension

- The TUI is the natural product; a programmatic surface exists but its protocol moves.
- Benchmarks are vendor-reported and do not transfer to a private codebase with a live owner.
- Session and turn semantics (compaction, cache, advisor) are internal; anything that needs to own the context
  must sit outside the harness or reimplement it.
- Pinning a harness version is manual, and a vendor can change behavior between releases.

## What to copy into this repository

The `omp/` section documents the concrete surfaces. The method only depends on four properties: a file the
agent can read, a command the agent can run, a role with a closed tool list, and a receipt the owner can
replay. A harness that provides those four is sufficient.

## Source

- omp documentation (`omp read omp://`) and `omp --help`, version 18.18.9.
- The public project page: <https://github.com/can1357/oh-my-pi>, <https://omp.sh>.
