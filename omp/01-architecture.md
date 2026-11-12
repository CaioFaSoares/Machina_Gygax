# 1. Architecture

omp is best understood as four layers: a **session runtime**, a **tool surface**, a **context and capability
loader**, and a set of **transports**. The model sits in the middle; the harness decides what it sees and what
it can do.

```
┌──────────────────────────────────────────────────────────────┐
│ transports: TUI · text · JSON · RPC · ACP                    │
├──────────────────────────────────────────────────────────────┤
│ session runtime: turns · queue · compaction · persistence    │
├──────────────────────────────────────────────────────────────┤
│ agent loop: model → tool calls → results → model → yield     │
├──────────────────────────────────────────────────────────────┤
│ capabilities: context files · skills · commands · hooks ·    │
│               agents · extensions · MCP · model roles        │
├──────────────────────────────────────────────────────────────┤
│ tools: read · bash · edit · write · grep · glob · lsp ·      │
│        task · todo · web_search · browser · …               │
└──────────────────────────────────────────────────────────────┘
```

## 1.1 The agent loop

A **turn** starts when a user message is admitted. The runtime builds the model context from:

- the system prompt (built-in, plus `SYSTEM.md` / `APPEND_SYSTEM.md` overrides);
- sticky rules (`RULES.md`, `.omp/AGENTS.md`, standalone `AGENTS.md` files);
- the discovered skills list (name + description only);
- the conversation history, with compaction when needed;
- tool results from the current turn.

The model emits text and/or tool calls. Each tool call is validated, approved according to the approval mode,
executed, and appended as a `toolResult` message. The loop repeats until the model yields or an abort/limit
stops it. A completed assistant message is persisted; streaming partial text is not.

Three properties matter for the method:

- **The tool call is the unit of evidence.** The session records the input and the result. A claim in prose is
  not a tool result.
- **The turn is the unit of control.** Steering, follow-up, abort and `agent_end` hooks act on turns.
- **The session is the unit of continuity.** Resume, fork, branch and subagent revival all operate on the
  session tree.

## 1.2 The surfaces

| Surface | Command | Use it for | Trade-off |
| --- | --- | --- | --- |
| **TUI** | `omp` | interactive work, human review, steering | the natural product; not scriptable |
| **Text print** | `omp -p "…"` | one-shot answers, shell pipelines | last assistant text only |
| **JSON print** | `omp -p --mode json "…"` | event stream, usage, tool calls | you parse JSONL |
| **RPC** | `omp --mode rpc` | a host that drives a persistent agent | custom protocol, not JSON-RPC 2.0 |
| **ACP** | `omp acp` / `--mode acp` | an editor/client that speaks Agent Client Protocol | the protocol is the host's contract |
| **rpc-ui** | `omp --mode rpc-ui` | a host that also answers UI requests | more frames to handle |

`--mode` does not change the agent. It changes framing, lifecycle and what you can see. A prompt run in JSON
mode uses the same tools, skills and agents as the TUI.

## 1.3 Tools

The default tool surface includes file reads, search, edits, shell, LSP, a debugger, notebooks, a browser, web
search, subagents and a todo list. `omp --help` prints the installed list; `--tools a,b,c` narrows it and
`--no-tools` removes the built-ins.

Two properties are worth understanding:

- **`read` is a namespace, not just a file reader.** It handles files, directories, archives, SQLite, PDFs,
  notebooks, URLs, `ssh://`, and internal schemes such as `pr://`, `issue://`, `agent://`, `skill://` and
  `xd://`.
- **`xd://` devices are on-demand tools.** With the default `tools.xdev: true`, discoverable tools (including
  MCP tools) can be mounted as devices instead of bloating the top-level schema. You invoke one by writing a
  JSON arguments object to `xd://<device>`; the agent does this through the ordinary `read`/`write` tools.

For the method, the important distinction is not the number of tools. It is **which tools a role is allowed
to use**. A reviewer with `read`, `grep` and `glob` cannot accidentally edit; an implementer with `edit` and
`write` can, but only inside its declared paths.

## 1.4 Context files and capability discovery

omp reads configuration and capabilities from several roots, in a fixed precedence. The full details are in
[`02-configuration.md`](02-configuration.md); the shape is:

```text
user:    ~/.omp/agent/...
project: <cwd>/.omp/...
foreign: ~/.claude, ~/.codex, ~/.gemini, <cwd>/.claude, ...
```

Context files are persistent instructions, not skills. Skills are optional capability packs; commands are
user-invoked entry points; hooks are event handlers; agents are role definitions. Mixing them is the most
common configuration mistake. The rule of thumb:

| You want to… | Use |
| --- | --- |
| state a rule that always applies | `AGENTS.md` or `RULES.md` |
| teach a repeatable procedure | a skill |
| give the human a shortcut | a slash command |
| enforce or modify a tool call | a hook/extension |
| define who does the work | a task agent |
| add an executable tool | a custom tool/extension |

## 1.5 Sessions and persistence

A session is a JSONL file. The logical first entry is a `session` header (id, cwd, title, version, optional
parent). The rest are entries: `message`, `model_change`, `thinking_level_change`, `compaction`,
`branch_summary`, `custom`, `label`, `title_change`, and others. The conversation is a tree with a mutable
leaf; normal appends extend the current leaf.

What this buys the method:

- **Replay.** You can reconstruct what the agent saw and did.
- **Resume.** `omp --continue` and `omp --resume <id|path>` reopen a session.
- **Fork/branch.** A new path can start from an earlier entry without rewriting history.
- **Export.** `omp --export <session>` writes HTML for a human reader.
- **Subagent records.** Each subagent has its own session file under the parent's artifact directory.

What it does **not** buy:

- A session is not a source of truth for the project. It records a conversation; the tree records the work.
- A session can be large, truncated or moved to a sibling file when another process owns it. Parse defensively.
- The 256-byte title slot at the front of current files is not a logical entry. A parser that assumes the first
  line is the header will fail on new files.

## 1.6 Subagents

The `task` tool spawns subagents. A task can run inline (`blocking: true`) or in the background; it can be
isolated in a worktree; it can return a structured object when `structured` is enabled. The parent can list,
steer, cancel and read subagent messages through RPC or the agent hub.

For the method, a subagent is a **bounded worker**, not a second owner:

- it receives a dispatch brief with a role, owned files, a criterion and the evidence required;
- it returns a structured report, not a conversation;
- it cannot approve a human gate;
- its worktree and session are evidence, not authority.

## 1.7 Skills, commands, hooks, extensions, MCP

| Capability | Unit | Loaded when | Can it change behavior? |
| --- | --- | --- | --- |
| **Context file** | `AGENTS.md`, `RULES.md`, `SYSTEM.md` | session start | yes, by instruction |
| **Skill** | `.omp/skills/<name>/SKILL.md` | metadata at startup; body on demand | yes, by instruction |
| **Command** | `.omp/commands/<name>.md` | user invokes `/name` | yes, by prompt |
| **Hook** | `.omp/hooks/pre|post/*.ts` | session start | yes, can block/modify tool calls |
| **Extension** | `.omp/extensions/...` or a package | session start | yes, full event API |
| **Custom tool** | `.omp/tools/*.{ts,js,py,sh}` | session start | yes, adds a callable tool |
| **MCP server** | `.omp/mcp.json` / user config | session start / on demand | yes, adds resources/tools |
| **Task agent** | `.omp/agents/*.md` | discovery, on dispatch | yes, constrains a subagent |

The distinction that matters for safety: a skill and a command are **instructions**; a hook, an extension, a
custom tool and an MCP server are **code**. Review code before you load it.

## 1.8 The advisor

The advisor is a second model on its own context that reviews each turn and can inject a note, a concern or a
blocker. It is not the judge of the method and it does not approve anything. It is a second reader that can
catch a mistake before the owner does. `--advisor` enables it for a run; the config can enable it globally.

The method's advice: use the advisor for review, not for authority. A note from the advisor is a lead, like a
gate finding.

## 1.9 What is file, protocol, or runtime state

| Thing | File | Protocol | Runtime state |
| --- | --- | --- | --- |
| Role | `.omp/agents/*.md` | `task` call | subagent session |
| Skill | `SKILL.md` | `skill://` read | loaded body |
| Command | `.omp/commands/*.md` | user input | invocation |
| Hook | `.omp/hooks/**/*.ts` | event bus | handler state |
| Model role | `config.yml` `modelRoles` | provider request | selected model |
| Session | `.jsonl` | JSONL/RPC events | in-memory tree |
| Gate | `gates.json` + runner | tool call | receipt log |
| Ticket | markdown | task dispatch | loop iteration |

The table is a useful test: if you cannot point to the file, the thing is probably runtime state and should
not be treated as a durable fact.

## What this does not cover

The exact schema of every session entry, the full tool list and the details of each provider. Those are in the
installed docs (`omp read omp://session.md`, `omp read omp://cli-reference.md`, `omp read omp://providers.md`).
The next file, [`02-configuration.md`](02-configuration.md), covers the configuration that decides which
model, tools and capabilities a session sees.
