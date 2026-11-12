# Questionnaire — the minimum to assemble a project

This is not a bureaucratic form. Each question changes a **mounting decision**: the shape of the tree, the
rigor, the gates, the roles, the verification or the questions you will ask in the first conversation.

Answer in one of two ways:

- **interactive:** `python3 onboarding/generate_reference.py --quick` (10 questions) or without `--quick` (16);
- **Markdown + JSON:** fill this file and use §4 as the model for `--answers`.

There is no "right" answer. There is an **honest** answer and an **invented** one. If you do not know, write
`to be decided` — the guide treats it as an open question, not a failure.

## 1. Quick mode — 10 questions

### 1.1 Project name

A short phrase, without an internal codename nobody understands.

- **Why it matters:** it becomes the file slug and the document title.
- **Example:** `Beacon`, `Quarry`, `Pocket`, `Relay`.
- **Avoid:** `Project 3`, `New`, `App`.

### 1.2 Observable result

What exists in the world when the project is done? Not the technology; what a person can do.

- **Why it matters:** it is the epic's test. If it cannot be observed, it cannot be closed.
- **Example:** "a support agent can create a ticket, list the queue and see that the service is healthy."
- **Avoid:** "use AI", "modernize the system", "improve the experience".

### 1.3 Delivery type

Choose one:

| Value | When to use |
| --- | --- |
| `web` | web application, panel, SaaS |
| `api` | service/API consumed by another system |
| `cli` | command-line tool or library |
| `data` | pipeline, ETL, report, data model |
| `automation` | integration, bot, routine, operational agent |
| `desktop` | native/installable app |
| `game` | game or interactive experience |
| `other` | anything that does not fit above |

- **Why it matters:** it changes the verification, the risks and the kind of proof the gate asks for.

### 1.4 Stack

Language, framework, database, runtime and deploy you intend to use. If it is still open, write what is at
stake and who decides.

- **Why it matters:** the reference needs to know which command can prove the first slice.
- **Example:** `Python 3.10+ standard library; in-memory store; no deploy`.
- **Avoid:** listing ten technologies without saying which one is primary.

### 1.5 Does the project already exist?

| Value | Meaning |
| --- | --- |
| `new` | starting from zero |
| `prototype` | code exists, not production |
| `production` | real users; changes need care |

- **Why it matters:** an existing project starts with an inventory and the next change; a new one starts with a
  grilling and a spec. The order is different.

### 1.6 Who approves?

| Value | Meaning |
| --- | --- |
| `owner` | you |
| `partner` | partner or close leadership |
| `client` | external client |
| `team` | several people with different roles |
| `other` | committee, legal, etc. |

- **Why it matters:** it defines who can close a gate, accept a spec and say "no". The method does not delegate
  that to the agent.
- **Does not count:** "everyone approves" — that usually means nobody approves.

### 1.7 Dominant risk

Choose **one** primary risk:

| Value | What it demands |
| --- | --- |
| `deadline` | cut scope early, a small first sprint, fast decisions |
| `security` | threats, data, permissions, secrets, audit |
| `cost` | budget, model/infra limits, measure before scaling |
| `quality` | strong criteria, independent review, e2e of the critical journey |
| `learning` | spikes, explicit open questions, recorded discards |

- **Why it matters:** the risk becomes a section of the reference and a set of mandatory questions.

### 1.8 Rigor

| Value | Typical shape | When to use |
| --- | --- | --- |
| `light` | 3 roles, 4 required steps, no judge | personal prototype, short deadline, low risk |
| `standard` | 5 roles, 7 steps, owner gates | client or small team, real product |
| `high` | 8+ roles, 7 steps, receipts, judge, guard | production, sensitive data, external client, audit |

- **Why it matters:** it defines how much documentation you pay for and how many gates exist. High rigor without
  need is theater; low rigor in production is debt.

### 1.9 Agent tool

| Value | Meaning |
| --- | --- |
| `omp` | oh-my-pi |
| `claude` | Claude Code |
| `codex` | Codex |
| `none` | the method will be operated by hand for now |
| `other` | another harness |

- **Why it matters:** it changes where commands, hooks and the guard live. Without a tool, the tree and the owner
  are enough; do not invent automation you do not have.

### 1.10 First deliverable

The smallest thing that is already worth seeing working. Not the whole project; the first vertical slice.

- **Why it matters:** it becomes the first sprint and the first `03-spec`.
- **Example:** `GET /health, POST /tickets, GET /tickets with validation and a smoke script`.
- **Avoid:** "the complete MVP".

## 2. Full mode — six more questions

### 2.1 Where does status live?

| Value | When to use |
| --- | --- |
| `tree` | the project accepts `.pace/` as the source; the default of this repository |
| `issues` | the team already lives in the tracker and the issue is the only status; the tracker variant |

- **Rule:** choose **one**. If the issue is the status, the Markdown does not declare status; if the tree is the
  status, the issue is not a second tracker.

### 2.2 How do you prove it works?

The command, flow or user action that demonstrates the first deliverable. If it does not exist yet, write
`to be decided — first act: discover it`.

- **Why it matters:** the spec must name the proof; the implementation gate asks whether it was executed.
- **Examples:** `python3 -m unittest discover -s app/tests -v`, `curl /health`, "open the app, create a ticket,
  reload".

### 2.3 Deadline and cadence

A date or a duration, and how often the owner can review. "No deadline" is a valid answer, but it changes the
first sprint.

### 2.4 Privacy and data

| Value | Meaning |
| --- | --- |
| `local` | the content cannot leave the machine/network |
| `external` | it may go to a model/cloud provider |
| `mixed` | part may, part may not; say which |
| `undefined` | not decided |

- **Why it matters:** it decides whether a remote judge enters, and what must never appear in a spec, issue or
  receipt.

### 2.5 Team and roles

Who writes code, who reviews, who operates. If it is only you, say so — the method shrinks; it does not invent a
company.

### 2.6 Out of scope from the start

Three to five things you will **not** do in this cycle. This protects the first sprint and becomes a section of
the epic.

## 3. Example answers

```json
{
  "name": "Beacon",
  "result": "a support agent can create a ticket, list the queue and see that the service is healthy",
  "type": "web",
  "stack": "Python 3.10+ standard library; in-memory store; no deploy",
  "exists": "prototype",
  "approver": "owner",
  "risk": "quality",
  "rigor": "standard",
  "tool": "omp",
  "first_delivery": "GET /health, POST /tickets, GET /tickets with validation and a smoke script",
  "status_home": "tree",
  "verification": "python3 -m unittest discover -s app/tests -v && python3 app/scripts/smoke.py",
  "deadline": "one week; review after the first slice",
  "privacy": "external",
  "team": "one full-stack person, with a read-only reviewer",
  "out_of_scope": "authentication, attachments, notifications, a database, a UI"
}
```

A complete generated reference for these answers is in
[`examples/reference-example.md`](examples/reference-example.md).

## 4. Answer rules

1. **One sentence per field.** If it needs three paragraphs, it is not decided.
2. **Result before technology.** The stack is a means; the result is the end.
3. **Do not hide uncertainty.** `to be decided` is better than a plausible answer nobody verified.
4. **Do not choose high rigor to look serious.** The cost is real: more artifacts, more gates, more reading.
5. **Do not choose "everyone approves".** Name the person who can say no.
6. **If the project already exists, do not invent a clean past.** The inventory of the current state is the
   first artifact.

## 5. What the generator does with the answers

| Answer | Used for |
| --- | --- |
| type | tree shape, risks, verification and questions |
| stack + verification | evidence section and proof command |
| exists | assembly track (new vs. adoption) |
| approver + team | roles, gates and cadence |
| risk | mandatory questions and alerts |
| rigor | required steps, roles, judge/receipts |
| tool | commands and guard |
| status home | `.pace/` or issues |
| privacy | data alert and external judge |
| first delivery + deadline | first sprint |

**Next:** run the generator or read [`02-guide.md`](02-guide.md).
