# The first questions

This is the question bank for `01-grilling` and for the opening conversations. It exists because the most
expensive interaction is the one that starts from a blank page: the owner re-derives the context, the agent
answers with generalities, and the decision is not recorded.

The method's rule: **never present an empty form. Present the derived state, a written artifact, declared
options, the default and one question at a time.** The rest of this chapter is how to do that in practice.

## 1. How to ask

| Do | Avoid |
| --- | --- |
| ask for a concrete example | "what are the requirements?" |
| ask what would make the person **reject** it | "is it good?" |
| ask what happens today without the project | "what do you want in the future?" |
| ask one decision at a time | "tell me everything about the product" |
| write the answer in front of the person | take notes afterwards, from memory |
| offer "none of these" | force a choice between bad options |
| record the origin (quote, document, data) | record only the conclusion |
| keep "I do not know" explicit | fill it with a plausible guess |

A good question has four parts: **fact** (what we already know, with a path), **artifact** (what is being
judged), **options** (named) and **consequence** (what each costs or blocks). If one is missing, the answer
becomes a conversation.

## 2. The ten questions before any code

These change the assembly. If you can only ask ten, ask these.

| # | Question | Why it matters | What to record |
| --- | --- | --- | --- |
| 1 | **What is the observable result?** What can a person do when this ends? | it is the epic's test; without it there is no "done" | one sentence with subject + action + observation |
| 2 | **Who uses it, and in what situation?** | separates "product" from "idea" and reveals the critical flow | persona/situation + frequency |
| 3 | **What hurts today?** How is it solved now? | reveals the real competitor (spreadsheet, manual process, nothing) | the current substitute and its cost |
| 4 | **What is the first vertical slice?** The smallest flow worth doing | prevents an "MVP" that is the whole product | input → action → observable output |
| 5 | **What is out of scope in this cycle?** | protects the deadline and avoids scope creep | 3–5 non-goals |
| 6 | **Who approves what?** Who can say "no"? | defines the gate and avoids diffuse approval | name + scope + cadence |
| 7 | **How will we know it worked?** Which command, datum or action proves it? | the spec must name the proof | command/action + expected result |
| 8 | **What is the dominant risk?** Deadline, data, cost, quality or learning? | changes the rigor, the roles and the questions | one primary risk + mitigation |
| 9 | **What data/secrets enter?** What cannot leave the machine? | decides the external judge, logs, spec and receipt | classification + privacy rule |
| 10 | **What already exists?** Code, decisions, contracts, debt | defines adoption vs. greenfield | inventory + baseline verification |

If the answer to any is "I do not know", the open question enters the grilling with **what would close it** and
**who decides**. Do not fill it by inference.

## 3. Question bank by interlocutor

### 3.1 Owner / stakeholder

1. Describe the moment the project will have been worth it. What does the person do in it?
2. Who feels the pain today? What does it cost (time, money, risk) not to solve it?
3. How is it solved today? Why is the current solution not enough?
4. What is the smallest delivery that already changes the conversation?
5. What do you **not** want this project to do?
6. Who needs to approve what, and how often can you review?
7. What is the real deadline? What happens if it slips?
8. What is the budget (infra, model, people)? What is "too expensive"?
9. Which decision do you not want to delegate at all?
10. What would make you say "this is not what I asked for" even with green criteria?

### 3.2 Product / scope

1. What is the main flow, from the first click to the result? What can fail at each point?
2. Who can see/do what? Where is there a permission, a role or a grant?
3. What is created, read, edited and deleted? What is auditable?
4. Which integrations exist? What happens when they fail?
5. What is the initial volume and the expected peak? Does that change the architecture?
6. Does it need to work offline? On which device/browser?
7. What is the language, timezone and date/number format?
8. Which accessibility is required (keyboard, screen reader, contrast)?
9. What is "uncertain state" in this product? How does the user recover?
10. What can be manual on day 1, and what must be automatic?

### 3.3 Technical / stack

1. What is the current stack, and what is decided for what reason?
2. What is the build, test and smoke command? How long do they take?
3. Where does it run today (machine, container, cloud)? How is the deploy?
4. What is the database and the migration policy? Is there real data?
5. How are secrets stored? Who has access?
6. What is the observability strategy (log, metric, trace)?
7. Which dependencies are critical, and what is the lock-in risk?
8. What is the known technical debt? What must not get worse?
9. What is the minimum compatibility (runtime, OS, browser)?
10. What is the rollback? Has it been tested?

### 3.4 Risk, security and privacy

1. Which data is sensitive? Where can it appear (spec, issue, log, receipt, model)?
2. Who is the adversary? What do they gain if it fails?
3. What is the worst possible failure? What makes it unlikely or detectable?
4. Is there a legal/contractual requirement (privacy, audit, retention, residency)?
5. What may leave the machine/network? Can the judge see the text?
6. What is the cost limit per run/month? What happens when it is reached?
7. Which external dependencies can fail? Is there a fallback?
8. How is an uncertain effect reconciled? Who can declare it "lost"?
9. What needs explicit approval even in autonomous mode?
10. What is the access/secret revocation plan?

### 3.5 Process and team

1. Who writes code, who reviews, who operates?
2. How many people write to the same file? How is ownership split?
3. What is the review cadence? What happens if the owner does not answer?
4. What counts as "done" for the team today? Where is that written?
5. Where does status live today? Is it trustworthy?
6. How does a new member understand the project without the conversation?
7. What is the decision process? Who records it? Where?
8. What has gone wrong in previous projects? Which rule was born from it?

## 4. A 45–90 minute script

You do not need every question. The script prioritizes what closes the scope.

| Time | Block | Goal | Output |
| --- | --- | --- | --- |
| 0–5 min | Frame | "We will leave with decisions, discards and questions; we will not decide everything today." | aligned expectation |
| 5–15 min | Result and pain | questions 1–3 of §2 | one result sentence + current substitute |
| 15–30 min | First slice and non-goals | questions 4–5 | minimum flow + 3–5 non-goals |
| 30–40 min | Approval and proof | questions 6–7 | gate owner + verification command |
| 40–55 min | Risk, data and stack | selected §3.3/§3.4 | primary risk + constraints |
| 55–70 min | Open questions | what was not answered | list with "what would close it" and "who decides" |
| 70–80 min | Read back | the owner recognizes the decisions as theirs | `01-grilling` in draft |
| 80–90 min | Next act | who does what by when | one commitment, not a list |

**Golden rule:** do not leave the meeting with minutes. Leave with the artifact written in front of the owner and
the decisions marked. What is not in the artifact did not happen.

## 5. Signals of a bad answer (and how to follow up)

| Signal | What it probably means | Next question |
| --- | --- | --- |
| "Everyone approves" | nobody owns the gate | "who can say no, alone?" |
| "It is simple, we will detail later" | hidden scope | "which part do you fear is not simple?" |
| "It has to be fast" | deadline without a trade-off | "what do you cut to fit?" |
| "We will look at the data later" | privacy/architecture risk | "which data enters on day 1, and where can it appear?" |
| "The user will understand" | non-observable criterion | "what do they do on screen that proves they understood?" |
| "It already works" | evidence not shared | "which command/flow can I run to see it?" |
| "It cannot fail" | requirement without tolerance | "what happens when it fails? how do we detect it?" |
| "Do it like [competitor]" | requirement by analogy | "what exactly about the competitor matters, and what does not?" |

Do not confront; **record the answer and the question that stayed open**. The grilling is not a police
interrogation; it is a separation of facts and hypotheses.

## 6. Decision record format

Each grilling decision should have:

```markdown
### D-01 — <decision in one sentence>

- **Origin:** <owner quote, document, data; with a path or date>
- **Context:** <the problem it resolves>
- **Options considered:** <A, B, C; why not>
- **Decision:** <what was decided>
- **Consequences:** <what becomes easier, harder, forbidden>
- **Non-goals:** <what is not included>
- **Who decides:** <name>
- **Date:** <date>
```

If it goes to `docs/decisions/`, use one file per decision and the folder as status (`_proposed/`, `accepted/`,
`_rejected/`). A rejected one gets `## Reason`; an accepted one is not edited in its merit — it is superseded by
another.

## 7. What not to ask

- **"What do you want?"** — the question the method exists to avoid. Bring state, options and one bounded
  question.
- **"What is the deadline?"** without the trade-off — every deadline has a cost; ask what is cut.
- **"What are the requirements?"** — ask for the flow, the example, what cannot fail.
- **"Do you agree?"** — ask for the decision (approve/reject/adjust) and the reason.
- **"Can we do everything?"** — the answer is always "yes" and means nothing.
- **"Which model/tool do you want?"** before knowing the risk and the verification — the tool is a means.

## 8. Closing the grilling

`01-grilling` is ready when:

- [ ] the observable result is written;
- [ ] the decisions have an origin and a consequence;
- [ ] the discards have a reason;
- [ ] the open questions have "what would close it" and "who decides";
- [ ] the non-goals are explicit;
- [ ] the owner read and recognized the decisions as theirs;
- [ ] the next act is named.

Only then does the owner mark `status: done` and `human_check: done`. The agent can prepare the artifact; it
cannot pass the gate.

**Next:** with the grilling closed, go to [`03-assembly.md`](03-assembly.md) §3, act 6.
