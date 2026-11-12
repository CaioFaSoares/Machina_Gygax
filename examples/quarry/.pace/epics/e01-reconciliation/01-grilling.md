---
step: 01-grilling
epic: e01-reconciliation
status: done
human_check: done
---

# 01 — Grilling

## Context and sources
- `docs/product.md`
- The owner's statement: "I need to know what is different before I trust the extract."

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | Use the Python standard library. | owner, grilling | no install step; the arithmetic is auditable |
| 2 | The report is the product; a mismatch is not a crash. | owner, grilling | `--fail-on-mismatch` is opt-in |
| 3 | Report duplicate ids, missing keys and amount mismatches separately. | owner, grilling | each difference has one section |
| 4 | The report has a deterministic hash. | owner, grilling | a rerun can be compared |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |
| 1 | pandas | a large dependency for a small arithmetic report |
| 2 | Automatic correction | the first question is what differs, not how to fix it |
| 3 | A UI | the JSON report is the surface |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |
| 1 | Which amount tolerance? | a product decision | the owner |
| 2 | Should the report include supplier-level totals? | a real reporting need | the owner |

## Non-goals
- A scheduler, a warehouse, a UI.
- Identity resolution beyond the `id` key.
