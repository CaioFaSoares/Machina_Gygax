# omp — the harness this repository exercises

**omp** (oh-my-pi) is a terminal coding agent with a file-as-data extension layer. It gives the method four
things it needs: a file the agent can read, a command the agent can run, a role with a closed tool list, and
a session record the owner can replay. Everything else in this section is detail.

This documentation is written against **omp 18.18.9** on macOS. omp moves quickly; when a flag or a field is
version-sensitive, the text says so. Verify with:

```sh
omp --version
omp --help
omp read omp://
```

`omp read omp://` lists the installed documentation. It is the source of truth for the exact behavior of
your build; this section is the map, not a replacement.

## The mental model in one page

| Concept | What it is | Where it lives |
| --- | --- | --- |
| **Session** | one conversation with the agent, persisted as JSONL | `~/.omp/agent/sessions/<encoded-cwd>/<timestamp>_<id>.jsonl` |
| **Turn** | one user message and the assistant's work until it yields | the session log |
| **Tool call** | a structured action (`read`, `bash`, `edit`, `write`, `task`, …) | an assistant message's content + a `toolResult` message |
| **Context file** | `AGENTS.md`, `RULES.md`, `SYSTEM.md`, `.omp/AGENTS.md` | project and user config roots |
| **Skill** | a `SKILL.md` directory with a when-to-use description | `.omp/skills/<name>/SKILL.md`, `~/.omp/agent/skills/...` |
| **Command** | a user-invoked slash command | `.omp/commands/*.md` |
| **Hook** | an event handler that can block or modify a tool call | `.omp/hooks/pre/*.ts`, `.omp/hooks/post/*.ts` |
| **Agent** | a role definition used by the `task` tool | `.omp/agents/*.md`, `~/.omp/agent/agents/*.md` |
| **Model role** | a named model selector used by config and agents | `.omp/config.yml` `modelRoles` |
| **Provider** | the account and endpoint that serves a model | user config / credentials |
| **Device** | an on-demand tool mounted behind `xd://` | the active tool namespace |

Three separations make the harness understandable:

1. **A file is not a protocol.** A skill, a command, a hook and an agent are files. They are read and
   interpreted by the runtime.
2. **A protocol is not a file.** `--mode json`, `--mode rpc` and `--mode acp` are transports. They carry the
   same agent, not a different one.
3. **Runtime state is not the repository.** Sessions, queues, costs and subagent lifetimes live in the agent
   state; the method's state lives in the tree.

## Ten-minute quickstart

```sh
# 1. Verify the binary and the version.
omp --version

# 2. Ask one question in the TUI.
omp "Summarize the repository structure in five bullets."

# 3. Run one prompt headlessly and print the answer.
omp -p "List the files under docs/ and say what each one is for."

# 4. Get machine-readable events instead of text.
omp -p --mode json "List every TODO in the repository." > /tmp/omp-events.jsonl

# 5. Bound the run.
omp -p --max-time 2m --max-cost 0.10 "Review the README for broken links."

# 6. Start a session with a specific model role.
omp --model @smol "Explain the test strategy in this repo."

# 7. Inspect a saved session.
omp --export ~/.omp/agent/sessions/<dir>/<session>.jsonl

# 8. Unpack the bundled agents into the project, to see real role files.
omp agents unpack --project

# 9. Read the installed docs.
omp read omp://cli-reference.md
```

Four flags cover most automation:

| Flag | Why it matters |
| --- | --- |
| `-p`, `--print` | process the prompt and exit; the entry point for scripts |
| `--mode json` | emit a JSONL event stream instead of rendered text |
| `--max-time` | stop after a duration; a watcher is not a plan |
| `--max-cost` | stop sending requests at a spend; the run exits with status `3` |

## What omp is not

- **Not a scheduler.** It runs a session when invoked. A durable schedule needs an external trigger.
- **Not a gate.** It can enforce a hook, but the human gate is the owner's. omp does not know your process
  unless you encode it in a command, a hook or a role.
- **Not a source of truth.** The session log records what happened; it does not decide what is true.
- **Not a model.** It routes to providers. The model is an environment choice.
- **Not a sandbox by default.** Check the approval mode and the working directory before you let an agent
  write.

## Map of this section

| File | What it answers |
| --- | --- |
| [`01-architecture.md`](01-architecture.md) | surfaces, the agent loop, tools, sessions, subagents, skills/hooks/MCP |
| [`02-configuration.md`](02-configuration.md) | config roots, precedence, model roles, presets, profiles, overlays, approval modes |
| [`03-agents.md`](03-agents.md) | role contracts, frontmatter, patterns, dispatch, three complete examples |
| [`04-skills-commands-hooks.md`](04-skills-commands-hooks.md) | skills, slash commands, hooks, custom tools, MCP |
| [`05-programming.md`](05-programming.md) | `-p`, JSON events, RPC, ACP, session JSONL, config overlays, exit codes |
| [`06-recipes.md`](06-recipes.md) | headless review, read-only reviewer, bounded loop, doctor, postmortem, air-gapped run |
| [`07-security-cost.md`](07-security-cost.md) | approvals, secrets, prompt injection, blast radius, cost, retention |

## The one rule

**The session is evidence, not authority.** Read the session to see what happened. Read the tree to see what
is true. The owner decides what is done.

**Next:** [`01-architecture.md`](01-architecture.md).
