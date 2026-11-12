# tools — small programs for a large method

These tools are deliberately small, composable and dependency-free. They are not a framework and they do not
try to replace the harness. Each one answers one question that the method asks repeatedly.

Python 3.10+, standard library only. No installation:

```sh
python3 tools/omp_doctor.py
```

| Tool | Question | Model call? |
| --- | --- | --- |
| [`omp_doctor.py`](omp_doctor.py) | is the environment, config and project context healthy? | no |
| [`omp_run.py`](omp_run.py) | run one prompt headlessly and return the answer, tools and cost | yes |
| [`omp_session.py`](omp_session.py) | what did a saved session actually do? | no |
| [`icm_status.py`](icm_status.py) | where is the work, and is the tree valid? | no |
| [`icm_gate.py`](icm_gate.py) | does this step meet its mechanical contract? | no |
| [`omp_agents.py`](omp_agents.py) | is the roster well-formed? | no |
| [`omp_learn.py`](omp_learn.py) | what is the next lesson? | no |

`omp_common.py` is the shared library. The tools import it; you do not run it directly.

## The ten-minute tour

```sh
# 1. Is the harness healthy?
python3 tools/omp_doctor.py --project .

# 2. What sessions exist?
python3 tools/omp_session.py list --limit 5

# 3. Where is the work?
python3 tools/icm_status.py --root examples/beacon status

# 4. Does the spec meet its contract?
python3 tools/icm_gate.py --root examples/beacon --step 03-spec

# 5. Is the roster well-formed?
python3 tools/omp_agents.py --root examples/beacon check

# 6. What is the next lesson?
python3 tools/omp_learn.py path
```

## Design rules

1. **One question per tool.** A tool that does three things is a framework in disguise.
2. **Read-only by default.** `icm_gate.py --write` is the only writer, and it writes only a receipt.
3. **No model call unless the tool is explicitly a model runner.** `omp_run.py` is the only one.
4. **`--json` for data, text for humans.** A tool that returns data must also be usable in a pipeline.
5. **No hidden state.** Progress lives in a named file; a receipt lives next to the scope it judges.
6. **Fail closed.** A missing file, an invalid tree or a malformed session is an error with a reason, not a
   guess.
7. **No network in tests.** A fake `omp` executable covers the subprocess path.

## `omp_doctor.py`

```
python3 tools/omp_doctor.py [--project DIR] [--json]
```

Checks Python, omp, version, agent dir, user/project config, `AGENTS.md`, MCP JSON, sessions and the `.pace/`
tree. Exits `1` only on a `FAIL`; a `WARN` is a configuration you may have chosen deliberately.

## `omp_run.py`

```
python3 tools/omp_run.py [--cwd DIR] [--model MODEL] [--timeout S] [--max-time S]
                         [--max-cost USD] [--out FILE] [--json] [--no-session]
                         [--prompt-file FILE] [--dry-run] [PROMPT ...]
```

Runs `omp -p --mode json --no-title` and normalizes the event stream into:

```json
{
  "ok": true,
  "exit_code": 0,
  "text": "the final assistant message",
  "tool_calls": [{"name": "read", "arguments": {"path": "docs/01-system.md"}}],
  "usage": {"input": 1200, "output": 80, "totalTokens": 1280, "cost": 0.0012},
  "errors": []
}
```

`--out` writes a receipt with the command, cwd, prompt, result and usage. `--dry-run` prints the command
without spending a token.

## `omp_session.py`

```
python3 tools/omp_session.py [--sessions-dir DIR] list [--cwd DIR] [--limit N] [--json]
python3 tools/omp_session.py [--sessions-dir DIR] show SESSION [--messages N] [--json]
python3 tools/omp_session.py [--sessions-dir DIR] tail SESSION --n N
python3 tools/omp_session.py [--sessions-dir DIR] last [--cwd DIR]
python3 tools/omp_session.py [--sessions-dir DIR] export SESSION [--out DIR] [--html]
```

Reads the JSONL directly. It understands the 256-byte title slot, the session header, `message` entries,
assistant tool calls, `toolResult` entries and usage/cost. It never writes a session.

## `icm_status.py`

```
python3 tools/icm_status.py [--root DIR] [status|validate|next] [--json]
```

Derives the position using the rule in `methodology/05-icm.md` §5.6:

```
first non-delivered epic
  → its first unfinished step (01 or 02)
  → its first unclosed sprint
  → that sprint's first unfinished step (03 … 07)
```

`validate` fails closed on an invalid enum, a missing parent, `done` without `human_check: done`, a finished
step after an unfinished one, a closed sprint with unfinished steps, or a decision in two folders.

## `icm_gate.py`

```
python3 tools/icm_gate.py [--root DIR] --step 03 [--write] [--json]
```

Checks the mechanical half of a step:

- required sections for the step;
- no placeholders;
- numbered criteria with a named proof;
- the implementation target names root, runtime, persistence, toolchain and verification;
- tickets cover every criterion, one writer per file, known blocking targets, acyclic edges;
- the evidence table has a command and an observed result per criterion;
- the review findings have evidence and an outcome;
- the handoff has the zero-context sections.

`--write` appends a content-addressed receipt to the nearest `receipts.jsonl`, but never for a `blocked` verdict.
Re-running over unchanged bytes is idempotent.

## `omp_agents.py`

```
python3 tools/omp_agents.py [--root DIR] list|check|brief NAME [--json] [--user]
```

Scans `.omp/agents`, `.pace/agents` and `.claude/agents`. Flags a missing description or tool list, a concrete
model in the role, duplicate names, `spawns` on a non-coordinator and a missing prohibitions section. `brief`
renders the five-part dispatch brief from the role's own sections.

## `omp_learn.py`

```
python3 tools/omp_learn.py path
python3 tools/omp_learn.py lesson 03
python3 tools/omp_learn.py complete 03
python3 tools/omp_learn.py quiz 03
python3 tools/omp_learn.py status
```

Progress is stored in `~/.machina-gygax/progress.json` (override with `--state` or `MACHINA_GYGAX_STATE`).
The lessons are in `../learning/`.

## Testing

```sh
python3 -m unittest discover -s tools/tests -v
```

The suite uses a fake `omp` executable and temporary directories. It makes no network call and writes no
user state.

## What these tools are not

- **Not a scheduler.** They run when you run them.
- **Not a gate authority.** `icm_gate.py` produces a finding set; the owner decides.
- **Not a replacement for reading.** A green gate is not an approval.
- **Not a framework.** If you need a service, build one; these are the primitives.
