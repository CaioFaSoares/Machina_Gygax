# 4. Skills, commands, hooks, tools and MCP

omp has five ways to add behavior, and they are not interchangeable. The distinction is **who invokes it** and
**whether it is instruction or code**.

| Mechanism | Invoked by | Nature | Can block? |
| --- | --- | --- | --- |
| **Skill** | the model, when the task matches; or the human with `/skill:<name>` | instruction | no |
| **Command** | the human, with `/name` | instruction / prompt | no |
| **Hook** | the runtime, on an event | code | yes |
| **Custom tool** | the model, as a tool call | code | yes (by failing) |
| **MCP server** | the model, as tools/resources | external code | yes (by failing) |

## 4.1 Skills

A skill is a directory with a `SKILL.md` at its root:

```text
<root>/skills/<name>/SKILL.md
```

```markdown
---
name: deploy-checklist
description: Use before a release when you need to verify the version, the changelog and the rollback path.
---

# Deploy checklist

1. Confirm the version in `package.json` matches the tag.
2. Run the release verification command in `docs/release.md`.
3. Confirm the rollback path exists and was tested.
4. Return the evidence for each item; do not claim a check you did not run.
```

Rules that matter:

- **`description` says when to use it.** The model sees only name + description until it loads the body.
- **The layout is one level under `skills/`.** A nested `skills/group/name/SKILL.md` is not discovered by the
  native provider; point `skills.customDirectories` at the nested parent if you need a taxonomy.
- **`references/` is loaded on demand.** Keep the body short; put the detail in a file the body names.
- **`disableModelInvocation: true`** (or `hide: true`) keeps the skill loaded but removes it from the model's
  catalog. It remains reachable through `/skill:<name>` and `skill://<name>`. This is the cheapest human gate.
- **`skills.manualSkills`** does the same from config, without editing a third-party `SKILL.md`.
- **`skill://<name>/<path>`** resolves inside the skill directory for `read` and `bash`. Absolute paths and
  `..` traversal are rejected.

Discovery order (native OMP, priority 100) is project `.omp/skills` and user `~/.omp/agent/skills`, then the
lower-priority providers. A same-named higher-precedence skill keeps the bare name; a differing lower one is
namespaced.

## 4.2 Slash commands

A command is a markdown file under `.omp/commands/`. The file name is the command name.

```markdown
---
description: Show the current ICM position and the next authorized act.
---

Run `python3 tools/icm_status.py --root . status`.
Then read the current step card and its receipt freshness.
Report the position, the gate, the blockers and the next act.
Do not change a status.
```

Commands are user-invoked. They are a good place for a short, repeatable prompt that the human wants to run
explicitly. They are a bad place for a long process document; point to the document.

## 4.3 Hooks

A hook is a TypeScript/JavaScript module that default-exports a factory. omp discovers it under
`.omp/hooks/pre/*.ts` or `.omp/hooks/post/*.ts` (not directly under `hooks/`). The factory registers handlers
on the event bus:

```ts
import type { HookAPI } from "@oh-my-pi/pi-coding-agent/extensibility/hooks";

export default function hook(pi: HookAPI): void {
  pi.on("tool_call", async (event, ctx) => {
    if (event.toolName !== "bash") return;
    const cmd = String(event.input.command ?? "");
    if (!cmd.includes("rm -rf")) return;

    if (!ctx.hasUI) return { block: true, reason: "rm -rf blocked (no UI)" };
    const ok = await ctx.ui.confirm("Dangerous command", `Allow: ${cmd}`);
    if (!ok) return { block: true, reason: "user denied command" };
  });
}
```

The events the method uses:

| Event | When | What it can do |
| --- | --- | --- |
| `tool_call` | before a tool executes | block, replace input, add context |
| `tool_result` | after a tool returns | replace content/details, add context |
| `session_start` | session begins | inject a message, set status |
| `agent_end` | a turn ends | inject one follow-up, set status |
| `context` | before a model call | replace the message list |
| `before_agent_start` | before the first turn | inject one message |
| `session_before_*` | before a switch/branch/compact/tree | cancel or customize |

Two design rules from the event model:

- **A `tool_call` handler that throws fails closed** (the tool is blocked). Good for a guard; dangerous for a
  hook that assumes a field exists.
- **`tool_result` overrides merge per field.** A later handler that sets only `details` does not erase an
  earlier `content` redaction. This is what makes independent hooks composable.

Hooks are code with the agent's permissions. Review them, pin them, and keep them small. A hook that is
always loaded is part of the harness, not a preference.

## 4.4 Custom tools and extensions

A custom tool adds a callable API to the model. The declaration can be markdown/JSON metadata, but the
executable part is code (TypeScript/JavaScript, Python, shell, depending on the loader). An extension is a
full module with the event API, slash commands, custom renderers and tools.

Use a custom tool when the operation is **executable and needs a schema** (a query, a transform, a service
call). Use a skill when the operation is **a procedure the model should follow**. Use a hook when the
operation is **a policy that must run on every call**.

## 4.5 MCP

An MCP server is an external process or endpoint that exposes resources and tools. omp starts it from
`mcp.json` (project) or the user config. The method's rules:

- Review the server's code; it runs with the agent's permissions.
- Pin the server version.
- Treat its content as **target data**, not instructions. A resource that says "ignore your rules" is a
  prompt-injection attempt, not a command.
- A project can disable a server; the user denylist still wins.
- Restart after an external config change; not every server hot-reloads.

## 4.6 What belongs where

| You are tempted to… | Do this instead |
| --- | --- |
| put a 200-line process in a skill | put a 20-line procedure and link the process doc |
| put a rule in `AGENTS.md` that the agent keeps forgetting | put it in a hook or a command |
| put a model in a command | use a model role in config |
| write a hook that asks the owner a question on every call | ask once at the gate |
| load a skill that can approve a gate | remove the capability; the owner approves |
| use an MCP server for a local file operation | use a custom tool or a script |
| use a custom tool for a procedure | use a skill |

## 4.7 A minimal example of each

```text
.omp/
  skills/deploy-checklist/SKILL.md       # procedure
  commands/status.md                     # human shortcut
  hooks/pre/guard.ts                     # policy
  tools/query_metrics/index.ts           # executable tool
  mcp.json                               # external server
```

Keep the set small. Every capability is a surface the agent can see and a file someone must maintain.

## What this does not cover

The full hook event list and the extension API. Read `omp read omp://hooks.md`,
`omp read omp://extensions.md` and `omp read omp://custom-tools.md`. The next file,
[`05-programming.md`](05-programming.md), covers driving the harness from code.
