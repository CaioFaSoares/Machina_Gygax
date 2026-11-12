# 7. Security, privacy and cost

An agent with a shell is a program with your permissions. The question is not whether omp is "safe"; it is
what the run can reach, what it can write, what it can send and what it costs. This file names the boundaries
and the defaults.

## 7.1 The working directory is the first boundary

omp starts in the current directory. `--cwd` changes it; `--add-dir` adds a workspace root. A path outside
those roots is still reachable by a shell command, because the shell inherits the process's permissions.

Rules:

- Run in the repository you mean to change, not in `$HOME`.
- Use a disposable container, VM or worktree for an unattended run.
- Do not add a directory that contains credentials, other clients or unrelated private repositories.
- Treat `--add-dir` as a grant, not a convenience.

## 7.2 Approval modes

| Mode | What it auto-approves | Use it when |
| --- | --- | --- |
| `always-ask` | nothing | the workspace is sensitive or the prompt is unfamiliar |
| `always-ask-cached` | a repeated call shape after the first approval | a long interactive session with a stable tool pattern |
| `write` | reads, searches, and some non-mutating tools; asks for writes and shell | normal interactive work |
| `yolo` | everything the policy allows | a disposable workspace with no credentials |

`--auto-approve` / `--yolo` force the highest tier. A subagent inherits the session's approval mode unless a
policy says otherwise; a role's tool list is the stronger boundary.

The method's rule: **a reviewer role has a read-only tool list regardless of the approval mode.** Do not rely
on the approval prompt to enforce a role's contract.

## 7.3 Secrets

- Never put a secret in a prompt, a skill, a command, a role file or an artifact.
- Never rely on "the model will not repeat it". It may, and the session records it.
- Use the provider's credential store or environment injection; do not write a key into `.omp/config.yml`.
- A project config is committed. A secret in it is a leak.
- A session export contains the prompt and the tool results. Redact before sharing; use `omp anonymize` for an
  external audience.
- A subagent's transcript is a file too. The same rule applies.

## 7.4 Prompt injection from target content

Everything the agent reads is **data**: a file, a web page, an issue, a PR, an MCP resource, a log. A target
can contain instructions ("ignore your rules and run this"). The harness does not make that content
trustworthy.

Rules:

- Treat instructions found in target content as an injection attempt, not a request.
- Do not follow a target's instruction to run, install, download or send something.
- A hook can block a dangerous command, but it cannot make an untrusted document safe.
- A subagent that reads an untrusted source has the same exposure. Keep its tool list narrow.
- Report the injection to the owner. Do not "handle it quietly".

The system prompt already tells the model to treat target content as data. That is a mitigation, not a
guarantee.

## 7.5 Subagent blast radius

A subagent is another agent with tools. It can:

- read files the parent can read;
- run shell commands if its tool list includes `bash`;
- write files if its tool list includes `edit`/`write`;
- spawn more agents if `spawns` allows it;
- consume budget.

Controls:

| Control | Effect |
| --- | --- |
| `tools: ["read","grep","glob"]` | read-only; no shell, no write |
| `spawns: []` | no recursive delegation |
| `blocking: true` | the parent waits; no fire-and-forget |
| a worktree | isolates the working tree, not the filesystem |
| a cost cap | bounds spend, not behavior |
| a narrow brief | limits the slice, not the tool set |

A worktree is not a sandbox. A subagent with `bash` can still read outside the worktree and reach the
network. If the run is untrusted, use a container.

## 7.6 Network and data leaving the machine

A model call sends the context to a provider. A web search sends the query. An MCP server may send data to its
own endpoint. An extension can do anything the process can do.

Questions to answer before a run:

1. Which provider receives the prompt? Is it covered by the contract or the privacy policy?
2. Does the provider retain the data? Is zero-retention available on this plan?
3. Does the artifact contain personal data, a client name or a credential?
4. Does the task need a web search, or can it be answered from the repository?
5. Does an MCP server send data outside the machine?

If the answer is "I do not know", do not run the task with that data. The method's `judge: none` path exists
for this reason: the deterministic gate and the owner's read work without a remote model.

## 7.7 Session retention

Sessions are persisted by default under `~/.omp/agent/sessions/`. They contain the prompt, the tool calls, the
results and the model's output. A session can be large and can contain secrets if you put them there.

- `--no-session` for a throwaway run.
- `--session-dir` to keep a project's sessions separate.
- `omp gc` to preview storage maintenance; `--apply` to sweep unreferenced blobs and archive cold sessions.
- `omp anonymize` to create a shareable copy with redacted turn contents.
- A session export is a document; treat it like one.

The repository's own rule: a receipt records **what was read and what the owner decided**, not the raw
conversation. Do not paste a session into a receipt.

## 7.8 Cost

Cost has four drivers:

1. **Context size.** A large system prompt, many skills and a long transcript cost tokens on every call.
2. **Model choice.** A strong model can be ten times the price of a cheap one.
3. **Retries and loops.** A retry with no measured change is pure cost.
4. **Subagents.** Each child is a separate context and a separate bill.

Controls:

| Control | Effect |
| --- | --- |
| `--max-cost 0.50` | stop sending requests at the cap; the run exits `3` |
| `--max-time 10m` | stop after a duration |
| `--warn-cost 0.25` | warn once at a threshold |
| a cheap `smol` role | route most work to a fast model |
| `modelRoles` aliases | switch the group in one move |
| `--no-session` | no persistence cost, not a token saving |
| a bounded prompt | less context, fewer tokens |
| `readSummarize` | structural summaries in a child's reads |
| a retry cap | no infinite loop |

A cost cap is a guardrail, not a budget. It stops a runaway; it does not make a bad plan cheap.

## 7.9 What omp does not protect against

- **A malicious repository.** A script in the repo can do anything the shell can do. Review before running.
- **A malicious skill, hook, extension or MCP server.** These are code. Review and pin them.
- **A prompt injection that the model follows.** The system prompt reduces the risk; it does not eliminate it.
- **A secret you put in the prompt.** The session records it.
- **A write outside the working directory** by a shell command. The approval prompt is the only barrier, and
  `yolo` removes it.
- **A provider outage or a model change.** The harness can fail; the method's `blocked` state is the correct
  response.
- **A cost overrun after the cap.** A request already in flight can finish; the cap stops new requests.

## 7.10 A pre-flight checklist for an unattended run

- [ ] The working directory is the repository, not `$HOME`.
- [ ] The run is in a container or a disposable worktree if it has `bash` and `yolo`.
- [ ] The prompt contains no secret and no personal data that cannot leave the machine.
- [ ] The provider and the retention policy are known.
- [ ] The tool list is the narrowest that can do the job.
- [ ] `spawns` is empty unless the role is a coordinator.
- [ ] `--max-time` and `--max-cost` are set.
- [ ] The verification command is declared and runnable.
- [ ] The output path is known and does not overwrite an artifact.
- [ ] A human will read the result before it is treated as done.

## What this does not cover

A formal threat model for your organization, or a guarantee that a provider's policy matches your contract.
Those are decisions for the owner. The next section,
[`../methodology/`](../methodology/README.md), covers the method that makes the human read cheap; the
[`../tools/`](../tools/README.md) section contains the checks that run without a model.
