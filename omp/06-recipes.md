# 6. Recipes

Each recipe is a small, repeatable use of the harness. The commands are written for omp 18.18.9; adapt the
model role names to your config.

## 6.1 Headless one-shot review

**When:** a diff or an artifact is ready for a first read, and you want a cheap, bounded opinion before the
owner reads it.

```sh
omp -p --mode json --no-title --max-time 5m --max-cost 0.20 \
  --model @review \
  "Read docs/05-process.md and the current 03-spec.md in examples/beacon. Report findings with file:line, and say explicitly when a claim has no execution evidence." \
  > /tmp/review-events.jsonl
```

**Expected:** a JSONL stream with a final assistant message and one or more tool calls (`read`, `grep`).

**Failure mode:** the model summarizes the document instead of reviewing the artifact. The prompt must name
the artifact and the property ("finding with file:line"), not the topic.

## 6.2 A read-only reviewer agent

**When:** the review must not be able to edit, and the same contract is reused across slices.

`.omp/agents/01-reviewer.md`:

```markdown
---
name: 01-reviewer
description: Reviews a delivery against criteria and returns agree, challenge or block with file:line evidence.
tools: ["read", "grep", "glob"]
spawns: []
blocking: true
---

Read `AGENTS.md` and `docs/PROCESS.md` first.

## Position
Independent, read-only reviewer. You receive the spec, the implementation record and the ticket.
You return a verdict to the coordinator.

## Do
- For each criterion, find the claim and the evidence.
- Open the file at the cited line before repeating a finding.
- Return `agree`, `challenge` or `block` with one sentence of evidence.
- Mark a criterion `unproven` when the only evidence is prose.

## Do not
- Edit code, tests or artifacts.
- Approve a human gate.
- Weaken the verification command.
- Treat a passing test as proof of a different criterion.

## Return format
verdict: agree | challenge | block
findings:
  - criterion: <id>
    evidence: <file:line or command>
    issue: <what is wrong>
    outcome: <fixed | ticketed | rejected: reason>
unproven: <list>
```

Dispatch:

```sh
omp -p --model @review "Use the 01-reviewer agent on examples/beacon. Read the spec and the implementation record, then return the verdict."
```

**Expected:** a verdict with `file:line` evidence and an explicit `unproven` list.

**Failure mode:** the reviewer returns a prose essay. Tighten the return format; do not add more instructions.

## 6.3 A bounded implementation loop

**When:** a ticket is authorized and one role owns a known set of files.

```sh
# 1. Read the ticket and confirm the gate.
python3 tools/icm_status.py --root . status

# 2. Dispatch one slice. Use a fresh session, a bounded time and a cost cap.
omp -p --mode json --no-title --max-time 20m --max-cost 1.00 \
  --model @implementer \
  "Implement only slice s01-t02 from examples/beacon/.pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/04-tickets.md. Own only app/server.py, app/store.py and app/tests/test_tickets.py. Run the declared verification and return command + observed result. Do not commit."

# 3. Run the gate.
python3 tools/icm_gate.py --root examples/beacon --step 05-implementation

# 4. If the verdict is findings, fix or adjust; never edit the gate.
```

**Expected:** the loop stops at a measured result, not at a claim. The gate records a receipt.

**Failure mode:** the agent writes outside its files. The coordinator must treat that as `blocked`, not as
progress. A worktree does not change the ownership rule.

## 6.4 A scheduled doctor

**When:** a repository or a machine changes and you want a cheap check before a session.

```sh
python3 tools/omp_doctor.py --project . --json
```

A cron or a CI step can run it and fail on a `FAIL`:

```yaml
# .github/workflows/doctor.yml
name: doctor
on: [push, pull_request]
jobs:
  doctor:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 tools/omp_doctor.py --project . --json
```

**Expected:** a PASS/WARN/FAIL table; only FAIL is non-zero.

**Failure mode:** the doctor makes a model call. It must not; it is an environment check.

## 6.5 A session postmortem

**When:** a run produced a suspicious result and you need the recorded evidence.

```sh
python3 tools/omp_session.py last --cwd .
python3 tools/omp_session.py show <session> --messages 20
python3 tools/omp_session.py tail <session> --n 30
```

Or, with the raw file:

```sh
omp --export ~/.omp/agent/sessions/<dir>/<session>.jsonl
```

**Expected:** header facts (cwd, model, title), message counts, tool calls, usage and cost, and the final
answer.

**Failure mode:** reading only the final assistant message and treating it as the transcript. Use the tool
results.

## 6.6 An air-gapped or low-connectivity run

**When:** the judged text must not leave the machine, or the network is unreliable.

- Run the **deterministic** gate (`tools/icm_gate.py`) and the owner's read. Do not add a remote judge.
- Configure a local model provider if one is available; otherwise the model call itself is the network
  dependency.
- Keep the session local: `--no-session` for a throwaway run, or a project-local `--session-dir`.
- Do not put secrets in the prompt, the skill, the command or the artifact. A local run does not make a
  secret safe if it is written to a transcript.

```sh
python3 tools/icm_gate.py --root . --step 03-spec
```

**Expected:** a `no_findings` or `findings` receipt with no network call.

**Failure mode:** claiming "offline" while a judge adapter still calls a remote endpoint. The `judge: none`
state must be real, not a label.

## 6.7 A hook that blocks protected writes

**When:** the agent must not write a human gate, a receipt or a decision.

`.omp/hooks/pre/icm-guard.ts`:

```ts
import type { HookAPI } from "@oh-my-pi/pi-coding-agent/extensibility/hooks";

const PROTECTED = [
  /(^|\/)\.pace\/gate\//,
  /(^|\/)\.omp\/hooks\//,
  /(^|\/)\.omp\/config\.yml$/,
  /(^|\/)receipts\.jsonl$/,
  /(^|\/)docs\/decisions\/(accepted|_rejected)\//,
];

const OWNER_FIELDS: Array<{ path: RegExp; content: RegExp; why: string }> = [
  { path: /\.pace\/epics\/[^/]+\/(sprints\/[^/]+\/)?0\d-[a-z-]+\.md$/, content: /human_check:\s*done|status:\s*done/, why: "step gate" },
  { path: /\.pace\/epics\/[^/]+\/sprints\/[^/]+\/CONTEXT\.md$/, content: /status:\s*(open|closed)/, why: "sprint gate" },
  { path: /\.pace\/epics\/[^/]+\/README\.md$/, content: /state:\s*delivered/, why: "epic delivery" },
];

export default function (pi: HookAPI): void {
  pi.on("tool_call", async event => {
    if (event.toolName !== "write" && event.toolName !== "edit") return;
    const path = String(event.input.path ?? "");
    const content = String(event.input.content ?? event.input.new_string ?? "");

    if (PROTECTED.some(re => re.test(path))) {
      return { block: true, reason: `protected path: ${path}` };
    }
    for (const rule of OWNER_FIELDS) {
      if (rule.path.test(path) && rule.content.test(content)) {
        return { block: true, reason: `owner-only field (${rule.why}): ${path}` };
      }
    }
  });
}
```

**Expected:** the write is blocked with a reason. The agent can still write the rest of the card.

**Failure mode:** the hook inspects only `write` and not `edit`, or only one path shape. Test it against a
real edit. A guard that misses a tool is worse than no guard, because it creates false confidence.

## 6.8 A skill for a repeated task

**When:** the same procedure is run more than twice and the steps are stable.

`.omp/skills/release-check/SKILL.md`:

```markdown
---
name: release-check
description: Use before a release when you need to verify version, changelog, tests and rollback.
---

# Release check

1. Read `docs/release.md` and the current version in the package manifest.
2. Confirm the changelog has an entry for this version. If not, report `blocked`.
3. Run the release verification command declared in `docs/release.md`.
4. Confirm the rollback path exists and was tested.
5. Return one line per item: `item — command — observed result`.
```

**Expected:** the model loads the skill when the task matches, and returns the evidence lines.

**Failure mode:** the description says "release" but not when to use it. The model cannot select it
reliably.

## 6.9 Switching a model group in one operation

**When:** cost or quality changes, and the roles should move together.

```yaml
# ~/.omp/agent/config.yml
modelRoles:
  default: anthropic/claude-sonnet-5-5:medium
  slow: anthropic/claude-opus-5-5:high
  smol: opencode-go/deepseek-v4.1-flash
  review: anthropic/claude-sonnet-5-5:low
  task: "@smol"

task:
  agentModelOverrides:
    reviewer: "@review"
    implementer: "@smol"
```

To switch the group, change the concrete selectors in `modelRoles` (or apply a preset). The overrides keep
their aliases, so every role follows in one move.

**Expected:** the next run uses the new group; in-flight work finishes on the old one.

**Failure mode:** a concrete selector in `agentModelOverrides`. The preset will not reach it. The switch
becomes a manual edit in every role.

## 6.10 A session export for a human

```sh
omp --export ~/.omp/agent/sessions/<dir>/<session>.jsonl
```

**Expected:** an HTML file a person can read without the TUI.

**Failure mode:** exporting a session with secrets in the transcript. Redact before sharing. omp also has an
`anonymize` command for a shareable copy; use it when the audience is external.

## What this does not cover

A production scheduler, a hosted queue or a multi-tenant service. Those are outside the harness. The next
file, [`07-security-cost.md`](07-security-cost.md), covers the boundaries that matter before you run any of
these recipes unattended.
