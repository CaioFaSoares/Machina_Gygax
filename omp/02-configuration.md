# 2. Configuration

omp is configured by files, not by a settings server. The files are discovered from a user root, a project
root and optional overlays. The precedence is the thing most configuration bugs are about.

## 2.1 Where the files live

| Root | Path | Scope |
| --- | --- | --- |
| **User (OMP native)** | `~/.omp/agent/` | all projects, this machine |
| **Project (OMP native)** | `<cwd>/.omp/` | this repository |
| **Foreign user** | `~/.claude`, `~/.codex`, `~/.gemini` | compatibility, opt-in |
| **Foreign project** | `<cwd>/.claude`, `<cwd>/.codex`, `<cwd>/.gemini` | compatibility |

Within a root, the files that matter most:

```text
~/.omp/agent/
  config.yml              settings, modelRoles, modelPresets
  RULES.md                always-apply rules
  SYSTEM.md               system-prompt override
  AGENTS.md               user-level context
  mcp.json                MCP servers
  skills/<name>/SKILL.md  user skills
  agents/<name>.md        user task agents
  commands/*.md           user slash commands
  hooks/pre/*.ts          user hooks
  hooks/post/*.ts
  sessions/               session JSONL
  models.yml              provider/model catalog, when configured

<project>/.omp/
  config.yml              project settings
  AGENTS.md               project context
  mcp.json                project MCP servers
  skills/<name>/SKILL.md  project skills
  agents/<name>.md        project agents
  commands/*.md
  hooks/pre/*.ts
  hooks/post/*.ts
```

A profile (`omp --profile <name>` or `OMP_PROFILE`) relocates the user root to
`~/.omp/profiles/<name>/agent/`. It sees only its own config, sessions and credentials. The project root is
still the project.

## 2.2 Precedence

The practical order, highest first:

1. **Environment variable** declared for a setting;
2. **Runtime override** (session-only, not persisted);
3. **Config overlays** (`--config file.yml`, `PI_CONFIG_FILES`), later files win;
4. **Project settings** (`<cwd>/.omp/config.yml`, then `settings.json`);
5. **Global settings** (`~/.omp/agent/config.yml`, then `config.yaml`);
6. **Definition default**.

For capability discovery (skills, agents, commands, hooks), the provider priority is separate: native OMP
wins over plugins, which win over foreign sources. Within a provider, a project item usually wins over a user
item of the same name. The exact order is in `omp read omp://config-usage.md`.

Two consequences:

- **A project config can override a user config.** That is how a repository pins its model roles and tools.
- **An overlay is read-only and strict.** A missing overlay file is an error, not a fallback. Use it for
  experiments, not for secrets you forgot to configure.

## 2.3 A minimal config

```yaml
# ~/.omp/agent/config.yml
modelRoles:
  default: anthropic/claude-sonnet-5-5:medium
  slow: anthropic/claude-opus-5-5:high
  plan: anthropic/claude-opus-5-5:high
  smol: opencode-go/deepseek-v4.1-flash
  task: "@smol"
  judge: local/classifier@1.2.0
  review: anthropic/claude-sonnet-5-5:low

task:
  agentModelOverrides:
    reviewer: "@review"
    scout: "@smol"
    implementer: "@smol"

defaultThinkingLevel: medium
```

What each piece does:

- `modelRoles` is the **only** place a concrete model selector should live. A role is a name; the selector is
  the environment.
- `task` is the alias used by a generic subagent. `@smol` resolves through `modelRoles.smol`.
- `task.agentModelOverrides` maps an agent name to a role alias. It intentionally does **not** carry a
  concrete selector, so a preset can switch the group.
- `judge` is the optional classifier. If it is not configured, the deterministic gate still runs and the panel
  says `judge: none`.

A project config can be smaller:

```yaml
# <repo>/.omp/config.yml
modelRoles:
  default: "@slow"
  task: "@smol"
```

This says: in this repository, the main session uses the slow role and subagents use the small role. A model
preset that changes `slow` or `smol` now switches the whole project in one move.

## 2.4 Model presets

A preset is a named snapshot of `modelRoles`. Use it to switch a group without editing every role:

```yaml
modelPresets:
  fast:
    modelRoles:
      default: opencode-go/deepseek-v4.1-flash:low
      slow: opencode-go/deepseek-v4.1-flash:medium
      task: "@smol"
      smol: opencode-go/deepseek-v4.1-flash:low
      judge: local/classifier@1.2.0
  deep:
    modelRoles:
      default: anthropic/claude-opus-5-5:high
      slow: anthropic/claude-opus-5-5:high
      task: "@smol"
      smol: opencode-go/deepseek-v4.1-flash:medium
      judge: local/classifier@1.2.0
```

The rule, repeated because it is the most common failure:

> **Alias in `task.agentModelOverrides`; concrete selector only in `modelRoles`.**

If an override carries `anthropic/claude-opus-5-5:high`, a preset that changes `slow` will not reach it. The
group switch becomes a manual edit in every role.

## 2.5 Per-agent overrides

omp task agents can declare a `model` in their frontmatter. The method treats that as an environment
decision, not a role contract. Use the config instead:

```yaml
task:
  agentModelOverrides:
    reviewer: "@review"
    implementer: "@smol"
    42-implementation-backend: "@smol"
```

The role file stays portable; the model changes with the environment. If you must put a model in a role for a
one-off experiment, put an alias, not a concrete selector, and record why.

## 2.6 Profiles

A profile isolates auth, sessions, settings and caches:

```sh
omp --profile work "…"          # use the work profile
OMP_PROFILE=work omp "…"        # same
omp --profile work --alias omp-work   # create a shell shortcut
```

Use profiles for:

- separating a client account from a personal account;
- separating a high-cost model group from a cheap one;
- reproducing a clean configuration without touching the default.

Do not use a profile as a security boundary for a repository. The project files are still readable by the
process; the profile isolates config, not the filesystem.

## 2.7 Overlays and environment

An overlay is a config file applied for one run:

```sh
omp --config ./ci.yml -p "run the test suite"
```

```yaml
# ci.yml
modelRoles:
  default: opencode-go/deepseek-v4.1-flash:low
tools:
  approvalMode: yolo
```

Overlays are strict: a missing or malformed file fails the run. They are good for CI, a reproducible
benchmark, or a one-off model switch. They are not a place for credentials.

Common environment variables (see `omp --help` and `omp read omp://environment-variables.md`):

| Variable | Effect |
| --- | --- |
| `OMP_PROFILE` | select a profile |
| `PI_CODING_AGENT_DIR` | override the agent state directory |
| `PI_SMOL_MODEL`, `PI_SLOW_MODEL`, `PI_PLAN_MODEL` | override a model role for a run |
| provider API key variables | authenticate a provider |
| `PI_NO_PTY` | disable PTY-based interactive bash |

Treat environment variables as part of the environment, not as documentation. A reproducible run names its
config file.

## 2.8 Tools and approvals

```yaml
tools:
  approvalMode: write        # always-ask | always-ask-cached | write | yolo
  xdev: true                 # mount discoverable tools as xd:// devices
```

`approvalMode` is the safety boundary for a run:

| Mode | Behavior |
| --- | --- |
| `always-ask` | ask for every tool call |
| `always-ask-cached` | ask once per distinct call shape |
| `write` | auto-approve reads and searches; ask for writes and shell |
| `yolo` | auto-approve everything the policy allows |

`--auto-approve` / `--yolo` force the highest tier for a run. Use it only in a disposable workspace.

The method's recommendation: `write` for interactive work; `yolo` only in a container or a throwaway
worktree with no credentials. A reviewer role should have a read-only tool list regardless of the approval
mode.

## 2.9 Context files and rules

| File | Scope | Behavior |
| --- | --- | --- |
| `AGENTS.md` | project (walked from cwd) | persistent context; the routing file |
| `.omp/AGENTS.md` | project | nearest non-empty project `.omp` wins |
| `RULES.md` | user or project | always-apply sticky rule |
| `SYSTEM.md` | user or project | system-prompt override |
| `APPEND_SYSTEM.md` | user or project | appended to the system prompt |

Keep `AGENTS.md` under ~60 lines and route to the other files. A 300-line `AGENTS.md` is a second process
document; it will drift.

## 2.10 MCP

MCP servers are declared in `mcp.json` (project or user) or `.mcp.json`:

```json
{
  "mcpServers": {
    "docs": {
      "type": "stdio",
      "command": "my-docs-mcp",
      "args": ["--root", "."]
    }
  }
}
```

Rules:

- Review the server's code before loading it; an MCP server is code with the agent's permissions.
- A server can expose tools and resources; both are target content and therefore untrusted.
- A project config can disable a server with `enabled: false`; the user denylist wins over the allowlist.
- After editing MCP config externally, restart the session. omp does not hot-reload every server.

## 2.11 A configuration checklist

- [ ] `omp --version` is the version you documented.
- [ ] `modelRoles` holds concrete selectors; overrides hold aliases.
- [ ] A preset switches the group in one move; test it.
- [ ] `tools.approvalMode` matches the workspace, not the mood.
- [ ] `AGENTS.md` routes; it does not hold the process.
- [ ] Skills have a `description` that says when to use them.
- [ ] Hooks live under `pre/` or `post/`, not directly in `hooks/`.
- [ ] No secret is in a project config, a skill or a command.
- [ ] MCP servers are reviewed and pinned.
- [ ] A project config does not silently override a user config you forgot.

## What this does not cover

Every setting and every provider. The installed reference is `omp read omp://config-usage.md`,
`omp read omp://settings.md` and `omp read omp://models.md`. The next file,
[`03-agents.md`](03-agents.md), covers the role layer that consumes this configuration.
