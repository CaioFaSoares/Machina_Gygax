<img src="docs/assets/machina-gygax-ascii.png" alt="Machina Gygax" width="780">

# Machina Gygax

**A public field manual for building software with AI agents without surrendering judgment.**

This repository documents a complete, working system for human–agent software delivery: a folder grammar
that makes state readable, a seven-step process with one human gate per step, an optional machine gate
that produces content-addressed receipts, a roster of specialized agent roles, and the harness patterns
that make all of it run in practice. It is written for someone who has never seen the practice it
was derived from.

The name is a gesture, not a claim: a machine is only as good as the game it is asked to play, and the
person who sets the rules must remain at the table.

## The problem

The model is not the bottleneck. The bottleneck is **confirmation**:

- the owner has to remember which step is open and what unblocks it;
- the agent says "done" in prose, and nobody can tell whether anything ran;
- status lives in a dashboard that drifts from the files;
- decisions are re-litigated because their context was a conversation;
- switching models, tools or providers becomes a manual edit in twelve places;
- the work cannot be handed to another person without handing over the chat.

Machina Gygax is a set of answers that survived contact with real delivery. None of them requires a
multi-agent framework. Most of them are files.

## The system in one page

| Question | Answered by | Mechanism |
| --- | --- | --- |
| Where am I, what is next, what blocks it? | **code**, derived from the tree | the ICM conduct layer |
| Did the work actually happen? | **code**, by running the declared command | measurement |
| Is this artifact coherent, complete and honest? | **model**, as advice | the optional judge |
| Who does the work, on which files? | **code**, over a declared candidate set | dispatch |
| Is it done? | **the owner**, always | the human gate |

Five layers, present in every project at every scale:

1. **State** — the folder a file lives in is its status; the file's frontmatter is its own state.
2. **Conduct** — a command derives the current step, the next gate and the open blockers from the tree.
3. **Judgment** — an optional small model answers atomic yes/no questions before the owner reads; code
   combines the answers into a verdict.
4. **Execution** — specialized roles with closed tool lists and one writer per file.
5. **Guard and record** — hooks block writes that would pass a human gate; receipts record what was read
   and what the owner decided.

The process is seven steps: `01-grilling` → `02-domain` → `03-spec` → `04-tickets` →
`05-implementation` → `06-review` → `07-handoff`. One artifact per step, one human gate per step. A
sprint is one execution of the cycle; an epic is a durable front that groups sprints toward one
observable result.

The four axioms:

- **A1. The structure is the orchestration.** A decision's folder is its status; a step's number is its
  order.
- **A2. One fact, one home.** Point to the path; never copy.
- **A3. Nothing advances without a human reading it.** `human_check: pending` blocks the handover,
  whatever the agent claims.
- **A4. State is derived, not declared.** There is no status table; validation fails closed on an
  inconsistent tree.

## The harness

The reference harness is **omp** (oh-my-pi), a terminal coding agent with a file-as-data extension layer:
skills, commands, hooks, subagents and model roles are files a human can read. The `omp/` section
documents how it works, how to configure it, how to write agent roles, and how to program against it
headlessly (`omp -p --mode json`, RPC, ACP, session JSONL). The method does not require omp; it requires
a harness that can read files, run commands, dispatch roles and expose a programmatic surface. omp is the
one this repository exercises.

## Start here

| Time | Do this | Result |
| --- | --- | --- |
| **5 min** | Read this page and `docs/01-system.md` | the shape of the system |
| **30 min** | `python3 onboarding/generate_reference.py --quick` | a project-specific reference document |
| **90 min** | Follow `onboarding/03-assembly.md` | `AGENTS.md`, `docs/PROCESS.md`, an epic and a first `01-grilling` |
| **2–4 h** | Run the first grilling and write the first spec | an epic and a sprint ready for the first gate |
| **1 day** | Read `omp/` and run `tools/omp_doctor.py` | a working headless harness |
| **1 week** | Work through `learning/` and the Beacon example | the method in your hands |

If you only have ten minutes, read the five layers above, then open
[`examples/beacon/README.md`](examples/beacon/README.md) and follow its verification command. The
difference between this method and a pile of documents is that the example runs.

## Repository map

| Path | What it is | Start when |
| --- | --- | --- |
| [`docs/`](docs/README.md) | the system, the harness, the judge, agent roles, the seven steps, lessons, recipe, open questions | you want the whole picture |
| [`methodology/`](methodology/README.md) | the ICM grammar, the gate layer in code, guiding, regions, durable teams, external research | you are implementing or porting the method |
| [`omp/`](omp/README.md) | how omp works: surfaces, configuration, agents, skills/commands/hooks, programmatic use, recipes, security and cost | you are operating the harness |
| [`onboarding/`](onboarding/README.md) | questionnaire, guide, assembly, first questions and a generator | you are starting a project |
| [`tools/`](tools/README.md) | small Python programs to inspect sessions, run omp headlessly, derive ICM state and run a deterministic gate | you want the method as code |
| [`examples/`](examples/README.md) | four synthetic projects: Beacon (web), Quarry (data), Pocket (CLI), Relay (durable agent) | you learn by reading a complete tree |
| [`templates/`](templates/README.md) | blank `AGENTS.md`, `PROCESS.md`, role cards, gate declarations | you are assembling |
| [`research/`](research/README.md) | comparative notes on harness design, durable agents, spec-driven development and skill libraries | you want the outside view |
| [`skills/`](skills/README.md) | four original agent skills for conduct, review, session forensics and dispatch | you are wiring the harness |
| [`learning/`](learning/README.md) | the guided path used by `tools/omp_learn.py` | you are learning by doing |
| [`development/`](development/README.md) | generic deploy kits, such as an HTTPS gateway for Coolify services | you are deploying |
| [`AGENTS.md`](AGENTS.md) | the repository's own agent contract: permissions, evidence, commands | you are an agent editing this repo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | conventions, directory ownership, the publication checklist | you are contributing |

## The examples

All four are synthetic and self-contained. They are not client deliveries, and they are not screenshots
of a private system.

| Example | Delivery | Rigor | What it teaches |
| --- | --- | --- | --- |
| [Beacon](examples/beacon/README.md) | web support portal | standard | the full seven-step cycle with a runnable HTTP service and real evidence |
| [Quarry](examples/quarry/README.md) | data reconciliation | high | data evidence: counts, samples, reconciliation, idempotency |
| [Pocket](examples/pocket/README.md) | personal CLI | light | how little structure a small project needs while keeping the human gate |
| [Relay](examples/relay/README.md) | durable research assistant | high | durable inbox, checkpoint, resume and approval boundaries |

## The tools

No installation, no dependencies, Python 3.10+:

```sh
python3 tools/omp_doctor.py                 # is the harness healthy?
python3 tools/omp_session.py list           # what sessions exist?
python3 tools/omp_run.py "summarize this repo" --json
python3 tools/icm_status.py --root . status # where is the work?
python3 tools/icm_gate.py --root . --step 03-spec
python3 tools/omp_learn.py path             # the guided path
```

Each tool has `--help`. They are intentionally small and composable; the repository is not a framework.

## Evidence convention

Every claim about the system carries one of these tags:

| Tag | Meaning |
| --- | --- |
| `[doc] path` | the rule or design is written at that path |
| `[code] path` | the rule is implemented at that path |
| `[run] what` | the behavior was observed in execution; the command or artifact is named |
| `[INFERENCE]` | the author's reading, not stated by a source |

Two things are never mixed: **what is written** and **what was executed**. The gap between them is the
most useful lesson in `docs/07-lessons.md`.

## What this repository is not

- Not a product, a startup pitch or a client portfolio.
- Not a multi-agent framework. The structure replaces framework-level orchestration; subagents are an
  optional execution layer.
- Not a guarantee that the decisions are good. It guarantees that a decision has a home, an owner and a
  reason that can be read later.
- Not a benchmark. The method is argued from design and from use; the limits are stated in
  `methodology/icm/05-limits.md`.
- Not the only way. The grammar is one answer; the invariants are the part worth keeping.

## Status

The repository is a **public field guide**, not a live project tracker. The documents are internally
consistent and the examples run. Where a claim is designed but not measured, it says so. The method's
current open questions — calibration, independent operators, cross-region criteria, memory admission —
are in `docs/09-open.md`; they are part of the manual, not a disclaimer.

## Contributing and license

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). Prose is licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code is licensed under the MIT License. See
[`LICENSE`](LICENSE).

---

**Next:** [`docs/01-system.md`](docs/01-system.md) for the system, or
[`onboarding/README.md`](onboarding/README.md) if you already want to build.
