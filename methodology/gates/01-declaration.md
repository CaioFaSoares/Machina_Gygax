# 1. The declaration: `gates.json`

`.pace/gate/gates.json` is the only home for every question, threshold, role list and guard rule. The runner
reads it; the guard reads it; the loop reads it. Nothing is duplicated in code or in a prompt.

This file is protected. Changing it changes what every gate considers clean, so no agent may write it.

## 1.1 Top level

```jsonc
{
  "model": "judge/model@version",   // the judge; pin only after calibration
  "calibrated": false,              // honest default: the band is inherited, not measured here
  "uncertain_band": [0.3, 0.7],     // open interval; inside it, an answer is `uncertain`
  "state_char_limit": 60000,        // how much of a step file the state gate sees
  "item_char_limit": 6000,          // how much of one criterion/decision the items gate sees
  "gates": { /* one entry per gate */ },
  "conduct": { /* mapping, roles, issue rules, guard, loop */ }
}
```

`model` is the judge role, not the implementation model. `calibrated` and `uncertain_band` travel into every
receipt, so a verdict always says which instrument produced it.

## 1.2 Four gate types

| Type | Reads | Used for | Step? |
| --- | --- | --- | --- |
| `state` | every step in `in-progress` or `review` | contradictions inside a step's own text; validates the whole tree | no |
| `items` | a source list (criteria, decision points, decisions) and a target | per-item semantic questions + exact code checks | yes |
| `document` | one or more whole artifacts | review and handoff, where the property is about the document | yes |
| `options` | options × criteria supplied at call time | advisory ranking of paths; owner chooses | no |

### `state` — the cheapest gate

```jsonc
"state": {
  "type": "state",
  "questions": [{
    "id": "claims_contradicted",
    "instructions": "The text is the record of one work step. Does it describe as done, verified or decided something that the same text shows as pending, unverified or still open?",
    "bad_if": "high"
  }]
}
```

No extraction and no target: the runner already has the text from `facts()`. It runs only over steps that
are `in-progress` or `review`, because a step that is `open` has nothing to contradict and a step that is
`done` has already passed the owner.

### `items` — one answer per criterion, plus exact checks

```jsonc
"spec": {
  "type": "items",
  "step": "03-spec",
  "items": {
    "source": "{sprint_dir}/03-spec.md",
    "section": "^## Acceptance criteria",
    "pattern": "^(\\d+)\\.\\s",
    "id_prefix": "criterion "
  },
  "checks": ["spec_target", "cited_decisions_accepted"],
  "questions": [
    {
      "id": "proof_named",
      "instructions": "The text is one acceptance criterion. Does it name how it is proven: a command or a user action, and the result expected?",
      "bad_if": "low"
    },
    {
      "id": "asks_small_tests",
      "instructions": "The text is one acceptance criterion. Does it ask for unit tests of a function, helper, mapper, component, configuration or wiring?",
      "bad_if": "high"
    }
  ]
}
```

`items.source` plus `section` plus `pattern` is the extractor. `{sprint_dir}` and `{epic_dir}` are filled
from the scope; a template that needs a sprint under an epic scope throws instead of guessing. `id_prefix`
becomes the stable item id in the receipt (`criterion 3`).

The `tickets` gate uses the same source list but a different `target`: criteria are extracted from
`03-spec.md` and the judge sees each one next to `04-tickets.md`:

```jsonc
"tickets": {
  "type": "items",
  "step": "04-tickets",
  "items": {
    "source": "{sprint_dir}/03-spec.md",
    "section": "^## Acceptance criteria",
    "pattern": "^(\\d+)\\.\\s",
    "id_prefix": "criterion "
  },
  "target": "{sprint_dir}/04-tickets.md",
  "checks": ["tickets_cover_criteria", "tickets_one_writer", "tickets_roles", "tickets_edges"],
  "questions": [{
    "id": "covered_by_ticket",
    "instructions": "The item is one acceptance criterion and the target is a list of tickets. Does at least one ticket in the target deliver what the criterion asks, by its scope or by its 'Done when' line?",
    "bad_if": "low"
  }]
}
```

The split is deliberate: **coverage is a set operation in code** (`tickets_cover_criteria`) and only the
semantic match ("does this ticket's `Done when` actually deliver this criterion?") is asked to the judge.

### `document` — review and handoff

```jsonc
"review": {
  "type": "document",
  "step": "06-review",
  "artifacts": { "review": "{sprint_dir}/06-review.md" },
  "questions": [
    {
      "id": "finding_without_evidence",
      "instructions": "Is any review finding recorded without evidence, meaning without a file and line, a command, or an observed result?",
      "bad_if": "high"
    },
    {
      "id": "finding_without_outcome",
      "instructions": "Is any review finding left without saying how it was handled: fixed, turned into a ticket or an issue, or rejected with a reason?",
      "bad_if": "high"
    }
  ]
}
```

`artifacts` is a named map; the runner passes all of them as one document state. `extra_artifacts` adds files
that are hashed but not judged (the glossary, for example), so freshness covers them too.

### `options` — ranking, not choosing

```jsonc
"options": { "type": "options", "tie": 0.1 }
```

The call supplies the content: `{ decision, options:[{id, description}], criteria:[{id, text, weight?}],
context?:[paths] }`. Each option is judged against each criterion as an atomic yes/no; the weighted score,
ordering and tie are code. The result is advisory and never recorded as a step verdict.

## 1.3 Question design

A question is a boolean property of one text, not a request for an opinion.

| Rule | Bad | Good |
| --- | --- | --- |
| One property | "Is the spec complete, coherent and testable?" | "Does this criterion name a command or user action and the expected result?" |
| The text is named | "Is this good?" | "The text is one acceptance criterion. Does it …?" |
| The failure direction is explicit | no `bad_if` | `bad_if: "high"` for a property that must **not** be present; `"low"` for one that must |
| The unit is the artifact, not the author | "Did the agent do a good job?" | "Does the target record an executed command and its observed result?" |
| Answerable from the text alone | "Will this work in production?" | "Does the text name the persistence mechanism?" |

`bad_if` semantics are exact, and they are easy to invert:

```python
def classify(value, bad_if, band=(0.3, 0.7)):
    low, high = band
    if low < value < high:
        return "uncertain"
    bad = value >= high if bad_if == "high" else value <= low
    return "finding" if bad else "clean"
```

So `value` is the probability that the property is true. `bad_if: "high"` means "true is bad" (for example,
"asks for unit tests"); `bad_if: "low"` means "true is good" (for example, "names a proof").

Three consequences:

- **A compound question cannot be calibrated.** If two properties share an id, a rejection cannot tell which
  one drove it.
- **A question that asks for a count belongs in code.** The judge would approximate; the code can be exact.
- **A question without a negative case is suspect.** If no plausible artifact could ever score low, the
  question is ceremony.

## 1.4 `conduct`: the rules around the gate

```jsonc
"conduct": {
  "gate_by_step": {
    "01-grilling": "grilling",
    "02-domain": "domain",
    "03-spec": "spec",
    "04-tickets": "tickets",
    "05-implementation": "implementation",
    "06-review": "review",
    "07-handoff": "handoff"
  },
  "roles_by_step": {
    "03-spec": ["20-architecture", "53-doubt", "54-code-reader", "11-rubberduck"]
  },
  "issue_roles": [
    "42-implementation-backend",
    "43-implementation-frontend",
    "44-implementation-integration",
    "45-implementation-troubleshooter"
  ],
  "role_min_confidence": 0.6,
  "issue_questions": [
    {
      "id": "acceptance_observable",
      "instructions": "The text is a work item. Does its Acceptance section name an observable result: a command or a user action and the expected outcome?",
      "bad_if": "low"
    },
    {
      "id": "single_change",
      "instructions": "The text is a work item. Does it ask for one change, rather than several unrelated changes?",
      "bad_if": "low"
    }
  ]
}
```

- `gate_by_step` is the single mapping used by the conductor and the hook. A step without an entry has no
  gate.
- `roles_by_step` is a **candidate list**, not an activation list. The conductor restricts the role
  suggestion to it and drops anything below `role_min_confidence`.
- `issue_questions` judges work outside a sprint. Readiness is code: a finding means `refine`, an uncertain
  answer means `uncertain`, no findings means `ready`.
- `questions_from: "<gate>"` reuses another gate's questions so a twin gate (fix tickets vs implementation)
  has one question home. `loadConfig()` refuses a chain.

## 1.5 `guard`: the permissions, in the same file the owner reviews

```jsonc
"guard": {
  "protected": [".pace/gate/", ".omp/hooks/", ".omp/commands/", ".omp/config.yml"],
  "receipts": "(^|/)receipts\\.jsonl$",
  "owner_only_paths": ["docs/decisions/accepted/", "docs/decisions/_rejected/", "docs/decisions/log.md"],
  "owner_only_fields": [
    {
      "path": "^\\.pace/epics/[^/]+/(sprints/[^/]+/)?0\\d-[a-z-]+\\.md$",
      "content": "human_check:\\s*done|status:\\s*done",
      "why": "passing a step's human gate"
    },
    {
      "path": "^\\.pace/epics/[^/]+/sprints/[^/]+/CONTEXT\\.md$",
      "content": "status:\\s*(open|closed)",
      "why": "opening or closing a sprint"
    }
  ]
}
```

Two design choices make this usable:

1. **The enforcement lives in the enforced file's own config.** There is no second copy of the protected list
   in the hook.
2. **The rule is a path + content pair.** An agent can still write the rest of the card; it cannot write the
   one line that would pass the gate. A file-level rule would make the agent useless on the artifact it is
   supposed to produce.

## 1.6 `implementation`: the loop's contract

```jsonc
"implementation": {
  "steps": {
    "05-implementation": {
      "tickets": "{sprint_dir}/04-tickets.md",
      "record": "{sprint_dir}/05-implementation.md",
      "gate": "implementation"
    },
    "06-review": {
      "tickets": "{sprint_dir}/06-review.md",
      "section": "^## Fix tickets",
      "record": "{sprint_dir}/06-review.md",
      "gate": "fixes"
    }
  },
  "max_iterations": 3,
  "verification_timeout_s": 900,
  "output_char_limit": 6000,
  "ignored_names": ["node_modules", ".git", "dist", "build", "__pycache__"],
  "ignored_paths": ["app/test-results"],
  "verification_requires": {
    "python3 -m unittest discover -s app/tests": "app/tests",
    "python3 app/scripts/smoke.py": "app/scripts/smoke.py"
  },
  "protected": [".git/", ".omp/", ".pace/", "AGENTS.md", "docs/decisions/", "docs/product.md",
                "docs/glossary.md"]
}
```

- `max_iterations` is per ticket. A stalled iteration (no file changed and the same findings) blocks earlier
  than the limit; repeating an identical round is not progress.
- `verification_requires` distinguishes "the command is unavailable" from "the target file is built by a
  later ticket". The first is `no_verifier` and blocks; the second is `skipped` and does not.
- `ignored_names` / `ignored_paths` keep build output out of the ownership diff.
- `protected` is the loop's copy of the paths an agent can never own. It is checked at `registerGo` and again
  after the iteration; a protected file in the measured diff blocks the result.

## 1.7 Checks available

The deterministic checks that belong in code, not in a question:

| Check | What it proves |
| --- | --- |
| `spec_target` | the implementation target names root, runtime, persistence, forbidden fallbacks and verification |
| `cited_decisions_accepted` | every decision cited by the spec is in `accepted/` |
| `tickets_cover_criteria` | every criterion number appears in some ticket's `Covers` |
| `tickets_one_writer` | no file is listed in two tickets |
| `tickets_roles` | every `Owner` exists in the roster |
| `tickets_edges` | every `Blocked by` target exists and the graph is acyclic |
| `implementation_evidence` | every criterion has a command and an observed result |
| `placeholder_free` | no `{...}` or `TODO` remains in a final artifact |
| `state_valid` | enums, parents, ordering, closed-sprint completeness |

**Next:** [`02-runner.md`](02-runner.md).
