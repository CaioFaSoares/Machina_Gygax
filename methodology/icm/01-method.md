# 1. The method

## 1.1 The problem it addresses

A multi-agent framework exists to manage context passing, memory, error handling and step coordination in
code. That is the right tool for concurrent, long-running, branching systems. It is overhead for the case
this method targets: **a sequential workflow where a person reviews the output at each step**. The framework
then coordinates a pipeline that a folder tree can coordinate, while making the state harder to inspect than
the files themselves.

The method's move is to replace framework-level orchestration with **filesystem structure**:

- numbered folders represent stages;
- plain markdown carries the prompt, the contract and the state for that stage;
- local scripts do the mechanical work that does not need a model;
- one agent, reading the files a stage names, plays the role that stage needs.

The result is a workspace a person can open and read. "What state is the system in?" is answered by looking
at what exists, not by querying a runtime.

The lineage is explicit: Unix pipeline design (each stage does one job and writes one artifact), modular
decomposition, multi-pass compilation and literate programming (the explanation lives next to the thing it
explains).

## 1.2 The ten defaults

The method states ten defaults. They are defaults, not laws: break one on purpose and write why in the
nearest `CONTEXT.md` or `AGENTS.md`.

| # | Invariant | What it buys |
| --- | --- | --- |
| 1 | **One folder, one job** | a folder is a step or a kind of thing, and states its purpose in a file inside itself |
| 2 | **A small, stable entry file** | `AGENTS.md` answers "where am I, where does everything live, where do I go" in under ~60 lines; it routes, never holds content |
| 3 | **Numbering encodes order** | `01_`, `02_` where sequence matters; the number is the sequence, not a label |
| 4 | **Every working folder has a contract** | `CONTEXT.md`: inputs, process, outputs, check |
| 5 | **Factory vs product** | stable rules/templates/schemas live apart from per-run artifacts |
| 6 | **Every step ends at a check** | a person, a script or a small model; an output is editable; a failed check stops the run |
| 7 | **Load only what the step needs** | a step reads its contract, references and inputs, not the workspace; under ~8,000 tokens |
| 8 | **Plain text, linkable, queryable** | markdown + YAML frontmatter; relative links make a graph; one home per fact |
| 9 | **Status lives on disk** | what exists, or one status line in the file it describes; generated indexes are rebuilt, never hand-edited |
| 10 | **Instantiate by copying** | a new unit of work is a copy of a template, not a blank page |

The stricter variant used in this repository compresses the list into four axioms (`A1`–`A4`) and strengthens
the human gate: a check may be a script or a model, but the transitions that authorize code or close a scope
belong to the owner. The difference is the main fork between the general method and this variant.

## 1.3 Three primitives

Every ICM workspace is a recipe over three things. The forms in §1.5 are combinations, not separate species.

| Primitive | Definition | Example |
| --- | --- | --- |
| **Sequence** | numbered steps; each step's output is the next step's input | `01-grilling` → `02-domain` → `03-spec` |
| **Shelf** | a folder of same-shaped files, each copied from one template | `records/acme/`, `decisions/` |
| **Catalog** | a small file that points down and stores almost nothing | `AGENTS.md`, `README.md`, `CONTEXT.md` |

Two rules make the primitives useful:

- **A catalog holds no books.** When a routing file grows, it is absorbing payload; move the payload to a
  shelf and leave a pointer.
- **Primitives nest.** A record may contain a pipeline; a pipeline stage may be a knowledge bundle; a system
  map may contain both. Each level keeps a small catalog that links down and stops.

## 1.4 The context hierarchy

The method names five layers. The numbers matter because they predict where a failure comes from: a wrong
answer at L2 is usually a missing input path, not a weak model.

| Layer | Typical file | Question | Role | Size |
| --- | --- | --- | --- | --- |
| **L0** | `AGENTS.md` | Where am I? | routing | 300–800 tokens |
| **L1** | `CONTEXT.md` at the root | Where do I go? | routing | 200–500 tokens |
| **L2** | stage `CONTEXT.md` | What do I do? | **the control point** | 200–500 tokens |
| **L3** | `references/`, `_shared/` | What rules apply? | factory (stable) | 500–2k tokens |
| **L4** | `output/`, run artifacts | What am I working with? | product (per run) | varies |

L0–L2 are the catalog. L2 is the control surface: its `Inputs` section makes context selection explicit and
auditable instead of leaving it to the agent's judgment. L3 vs L4 is the factory/product split: the recipe
(`voice.md`, `schema.md`) versus the ingredients and the dish (`research.md`, `draft.md`).

A large L3 collection gets its own internal `CONTEXT.md` router — the L1 pattern applied recursively inside
any folder that grows past easy scanning.

## 1.5 The forms

Choose by the repeating unit of work, not by aesthetics.

| Form | Built from | Reach for it when | Canonical shape |
| --- | --- | --- | --- |
| **Pipeline** | a sequence | the same steps run again, with a deliverable each run | `stages/01_research/ … 03_production/` |
| **Record library** | a shelf of records with a status line each | the unit accumulates (person, client, session, deal) | `records/<id>/` + generated `_index.md` |
| **Knowledge bundle** | shelves of linked notes, often filled by a pipeline from sources | the product is the knowledge itself | `corpus/` → `extraction/` → `bundle/` |
| **Context map** | shelves of teams, processes and data, linked by `consumes:`/`produces:` | the subject is an organization | `teams/`, `patterns/`, `dashboards/` |
| **System map** | shelves of nouns and verbs plus an impact index | a tree later agents will edit | `objects/`, `processes/`, `effects/` |

Two notes that matter:

- **The seven-step process is a Pipeline.** Beacon, Quarry and Pocket are the same form with different level
  splits and different enforcement generations.
- **A tracker variant is not a Pipeline.** It is closer to a record/requirements shelf with issues as the
  status home. It still satisfies the axioms, which is evidence that the form is not the method.

The ladder is chat → saved prompt/skill → folders and one agent. Only climb when the rung below is genuinely
automated and repeating. "A workspace for a thing done twice is scaffolding, not architecture."

## 1.6 The walk test

The acceptance test is a cold read by an agent with no memory:

1. Open the root. Can you answer *where am I* and *where do I go for the current task* within the entry file
   plus at most two more reads?
2. Pick any working folder. Does its contract name exact input paths, the job, the output and the check?
3. Can you state status purely from what exists on disk, including check verdicts?
4. Is any routing file carrying content? Move it to a shelf; leave a pointer.
5. Is any fact stored in two places? Pick one home; link from the other.
6. Does every link and input path resolve?
7. Does one contract plus its inputs stay under ~8,000 tokens?
8. Is every broken invariant explained where it breaks?

If a step fails, the fix is structural — move or split files — not a longer explanation. This is the same
idea as "an agent can be dropped into the project with no conversation history".

## 1.7 What the method is not

| Not this | Why |
| --- | --- |
| A multi-agent framework | the structure replaces framework-level orchestration; subagents are an optional execution layer |
| A real-time collaboration protocol | it is for sequential, checked, repeatable work |
| A high-concurrency serving architecture | no queues, leases or transactional state |
| An automatic brancher | a person (or a named check) decides at each boundary |
| A guarantee of good decisions | it guarantees that a decision was made with authority and recorded with its reason |
| A replacement for tests | a check can be a script; the method does not tell you what the script should assert |

Frameworks still win for complex, concurrent systems. ICM is a narrower tool that removes overhead where the
work is sequential and human-reviewed.

## 1.8 The fork this repository lives with

The general method's "check" can be a person, a script or a small model. This variant narrows it:

- **the human gate is only the owner**, and no agent path exists to it;
- **a machine gate runs before the human** and is advisory;
- **a receipt records the machine reading** and the owner's decision separately;
- **a write guard enforces the owner-only fields**, not just the contract.

That is the subject of [`../gates/`](../gates/README.md) and [`../05-icm.md`](../05-icm.md) §5.5–5.7. The
general method explains why the check exists; this variant explains how to make it unskippable.

**Next:** [`02-contract-and-check.md`](02-contract-and-check.md).
