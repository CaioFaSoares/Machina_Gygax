# 2. The runner

The runner is the only code that turns a declaration into a verdict. It has one job per phase, and every
phase is replaceable without changing the others.

```
load config → resolve scope → hash artifacts → derive facts → run code checks → extract items
→ judge (per item + global) → classify → combine → verdict → record → freshness
```

## 2.1 `loadConfig`

Read `gates.json`, validate the schema, and refuse a configuration that cannot produce a verdict:

- every gate has a `type` in `state|items|document|options`;
- every `items` gate has a `source`, a `section` and a `pattern`;
- every `document` gate has a non-empty `artifacts` map;
- `conduct.gate_by_step` points at a declared gate;
- `guard.owner_only_fields` entries compile as regexes;
- `questions_from` does not form a chain.

A malformed declaration is a `blocked` run, not a default. A gate that silently falls back to a generic
question is worse than no gate.

## 2.2 `resolveScope`

The scope is `{epic, sprint?}`. The runner resolves it from the step path and validates the parent:

- an epic-level step (`01`, `02`) must have `epic: eNN-slug` in frontmatter;
- a sprint-level step (`03`–`07`) must have `sprint: sNN-slug`, and the sprint must exist;
- the epic id must match the folder.

A missing parent is a `blocked` run. A gate over the wrong scope is worse than no gate.

## 2.3 `artifactsOfGate`

Return a map `{relative_path: sha256}` of **everything the gate reads**, and nothing else. The map is the
basis of the receipt and of freshness.

- `state` reads the step files in `in-progress` or `review`.
- `items` reads the source, the target (if any) and the declared `extra_artifacts`.
- `document` reads the declared artifacts.
- `options` reads the context paths supplied at call time.

A hash of the whole repo makes everything stale; a hash of the artifact alone misses a cited decision. Hash
the closure the gate actually consumes.

## 2.4 `facts()` and `current()`

`facts()` scans frontmatter and returns the tree as data. `current()` applies the derivation in
[`../05-icm.md`](../05-icm.md) §5.6. Both are pure functions over the files; they do not write.

Validation runs before derivation. If it fails, `current()` returns an error, not a guessed position. The
error names the file and the rule, because the next action is to fix the tree, not to run the gate.

## 2.5 `extractItems`

The extractor is code, and it fails loudly:

```python
def extract_items(text, section_re, pattern):
    section = find_section(text, section_re)
    if section is None:
        raise ExtractionError(f"section not found: {section_re}")
    items = [m.group(1) for m in re.finditer(pattern, section, re.MULTILINE)]
    if not items:
        raise ExtractionError(f"pattern without an item: {pattern}")
    return items
```

A change in document shape breaks extraction with a `blocked` run. It never silently produces zero items,
because zero items would look like "nothing to judge" and pass.

## 2.6 `judgeBatch`

The judge adapter has one method: `judge(items, questions, global_questions) -> answers`. It must:

- send only the state the gate declared;
- keep each item under `item_char_limit` and the whole state under `state_char_limit`;
- return one answer per question per item, plus the global answers;
- report the model that actually answered, the token counts and the cost when available;
- raise on a transport or parse failure (the runner maps it to `blocked`).

The adapter does not decide the verdict. It returns numbers.

## 2.7 `classify` and `combine`

`classify(value, bad_if, band)` is the small function in [`01-declaration.md`](01-declaration.md) §1.3.
`combine` is gate-specific:

- any `blocked` answer → `blocked`;
- any `finding` → `findings`;
- only `uncertain` → `findings` with an `uncertain` flag;
- all `clean` → `no_findings`.

The combination is code. It is the place where a global `UNCERTAIN` must be treated as advice, not as a
block, unless the gate explicitly says otherwise. Write that rule down in the gate, not in a prompt.

## 2.8 `record`

Append one JSON object to `receipts.jsonl` beside the scope. The function refuses:

- a run without a scope or step;
- a `blocked` verdict;
- a receipt id that already exists in the same file.

It never edits an existing line. A wrong receipt stays; a new run adds a new line.

## 2.9 `freshness`

Read the last verdict for the step, rebuild the artifact map, and compare:

| State | Meaning |
| --- | --- |
| `no_gate` | the step has no gate, or the gate type has no artifacts |
| `no_artifact` | a file the gate reads is missing |
| `no_receipt` | the gate never ran over this step |
| `stale` | a file changed since the last verdict, or disappeared |
| `current` | every hashed input matches the last verdict |

The hook uses this without a model call, a network call or a timestamp comparison. A file that changed and
changed back is current again; a file touched without a semantic change is still current.

## 2.10 Failure behavior

| Failure | Result | Receipt? |
| --- | --- | --- |
| config parse error | `blocked` | no |
| scope missing | `blocked` | no |
| artifact missing | `blocked` / `no_artifact` for freshness | no |
| extraction error | `blocked` | no |
| judge timeout / transport | `blocked` | no |
| judge returns a malformed answer | `blocked` | no |
| code check throws | `blocked` | no |
| all checks clean, all answers clean | `no_findings` | yes |
| any finding or uncertain | `findings` | yes |

The rule is simple: **a failed judgment never leaves a favorable trace.** The absence of a line is the
signal that nothing usable happened.

## 2.11 A minimal runner

A model-free runner can be under 200 lines: load the declaration, resolve the scope, hash the artifacts, run
the code checks, classify, and append a receipt. The repository's
[`../../tools/icm_gate.py`](../../tools/icm_gate.py) is that runner. Add the judge adapter only when the
owner's reading time is the constraint.

**Next:** [`03-code-checks.md`](03-code-checks.md).
