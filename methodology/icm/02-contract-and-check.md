# 2. The contract, the check, and what keeps a workspace from rotting

A stage contract is the only file the agent must read to know what to do. If the contract is vague, the
agent guesses; if the contract restates reference material, the workspace has two homes for one fact; if the
contract has no check, the stage cannot fail.

## 2.1 The contract

The canonical shape is four sections.

```markdown
# 02_script - turn research into a script

One job: write the script from the research output.

## Inputs
- Working (this run): `../01_research/output/research.md`
- Reference (every run): `../../_shared/voice.md`
- Reference (every run): `references/structure.md`

Do NOT load: other stages' references, earlier runs, the whole `_shared/` folder.

## Process
1. If an input is missing or empty, stop and say which.
2. Draft to the structure in structure.md, in the tone of voice.md.
3. Keep it under 90 seconds spoken.

## Outputs
- `script_draft.md` -> `output/`

## Check
A person reads the draft aloud and confirms the argument order survived from research. Edit in place;
the next stage reads whatever is here.
```

The rules that make it a contract rather than a description:

| Section | Rule | Failure it prevents |
| --- | --- | --- |
| Title | names the folder and its one job | a folder that does two jobs and cannot be checked once |
| `Inputs` | exact backticked paths, split **working** (this run) and **reference** (every run) | the agent loading the whole workspace or guessing a path |
| `Do NOT load` | names the tempting material explicitly | context bloat and stale sources |
| `Process` | numbered, short; a step that is code names its command | a prose essay the agent paraphrases |
| `Outputs` | the artifact and its destination | output that lands in a temp folder or a second home |
| `Check` | exactly one check, stated as something a person, script or small model does | "review" that means nothing and passes everything |

A command in `Process` is the step: `3. Run python _tools/count_rows.py stages/03_tally/output/rows.csv`. The
agent does not reimplement the count in prose. This is the same split as the code checks: mechanical work is
code, meaning is judgment.

## 2.2 The check

A check is the boundary where a wrong turn stops before the next stage amplifies it. The method allows three
kinds:

| Check | Who/what | Evidence |
| --- | --- | --- |
| **Person** | the owner reads the artifact and confirms a property | the edit, or a sentence in the stage card |
| **Script** | a command exits 0 / non-zero, or writes a verdict | `check.md` with `pass` or `fail: <why>` |
| **Small model** | a bounded question about the artifact | a verdict file, ideally a receipt |

The contract states exactly one check. A check that is not a person writes `check.md` beside the output:

```
pass
```

or

```
fail: the draft drops the third argument from research.md
```

A fail stops the run there. The stop is the feature: correction is cheapest at the earliest check, and the
method is designed so the most expensive mistake (a decision nobody made) is caught in the first stage rather
than during implementation.

Three anti-checks:

- **"Review"** is not a check; it names no property and no evidence.
- **A check that always passes** is a check nobody reads. Fold it into a script or remove it.
- **A check after the expensive work** is a post-mortem, not a gate. The boundary should sit where the person
  naturally pauses.

## 2.3 Factory vs product

The split is between material that is stable across runs and material that is new every run. It is not a
folder aesthetic; it changes what the model is asked to do with each file.

| | Factory (L3) | Product (L4) |
| --- | --- | --- |
| Examples | voice guide, schema, design system, templates, rules | research output, draft, transcript, report |
| Changes | rarely; configured once | every run |
| Role for the model | constraint | object of work |
| Home | `_shared/`, `references/`, `_templates/`, `_meta/` | a stage's `output/`, a record folder, `corpus/` |
| Failure if mixed | a run edits the rule that was supposed to constrain it | the rule becomes stale and nobody notices |

Two rules follow:

1. **A template is blank and lives with other templates.** A filled-in deployment is a product, not a
   template. Extract the blank starter before the instance tangles with it.
2. **A working session ends in artifacts.** A workshop that produces only slides has failed the structure; it
   should end with files the structure can shelve.

## 2.4 One home per fact

This is the invariant that decays first, because copying is locally convenient and globally fatal.

| Smell | Fix |
| --- | --- |
| A contract restates the style guide | point at the path; keep the constraint where it is maintained |
| A handover pastes the spec | carry the path and one sentence; the spec is the home |
| Two indexes disagree about status | status is on the artifact; indexes are generated |
| A `CLAUDE.md` duplicates `AGENTS.md` | one-line pointer, never a second copy |
| A record copies its template's instructions | the template is the schema; the record carries values |

A link that resolves is cheaper than a copy that is almost right. A link checker makes "every link resolves"
a script rather than a hope.

## 2.5 Naming and placement

The conventions are small and worth keeping because they make the tree legible without a map.

| Kind | Convention | Example |
| --- | --- | --- |
| Entry file | `AGENTS.md` at the root; other agent names get a one-line pointer | `CLAUDE.md` → `@AGENTS.md` |
| Stage folder | `NN_kebab-name` | `01_research`, `02_script` |
| Ordered file | ordinal prefix | `00-tracker.md` |
| Workspace-level folder | leading underscore, sorts to the top | `_shared/`, `_templates/`, `_tools/`, `_meta/`, `_archive/` |
| Template | blank, named for what it produces, all together | `_templates/pilot-brief.md` |
| Record/node | kebab-case for machine-facing, Title Case for human-browsed; pick one per workspace and write it in the schema | `acme-corp/`, `Jane Doe.md` |

The rule "pick one and write it in the schema" prevents the most common decay: the schema says one casing,
the files drift to another, and every query becomes approximate.

## 2.6 The token budget

A stage's full context — entry file, contract, references, inputs — should stay under about 8,000 tokens.
That is not a model limit; it is an auditability limit. At that size, a person can read what the agent read
and see why an answer was possible. A monolithic 30k–50k token prompt is mostly irrelevant to the current
step, and "compress it later" hides which context influenced the output.

If a stage's context balloons:

1. split the stage;
2. tighten the `Inputs` list;
3. push detail into an L3 file the contract points at but does not inline.

Prevent, do not compress.

## 2.7 Failure modes of the contract layer

| Symptom | Diagnosis |
| --- | --- |
| The agent asks which file to read | `Inputs` is not exact or not split working/reference |
| The contract grows every week | it is absorbing reference material; move it to L3 |
| The check is always "looks good" | no property was named; the stage cannot fail |
| Two stages produce the same artifact | a folder has two jobs; split it |
| The output lands outside `output/` | the `Outputs` section is descriptive, not binding |
| The stage explains its own history | the contract is being used as a log; history belongs in the product |
| A template still contains `{placeholder}` | nobody ran the check; the gate's placeholder check exists for this |

The last row is the one the gate layer automates: an unfilled placeholder is treated as empty, so a template
cannot masquerade as an artifact.

**Next:** [`03-state.md`](03-state.md).
