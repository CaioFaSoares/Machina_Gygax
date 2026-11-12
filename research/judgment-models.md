# Judgment models — the gate as a classifier

**Read:** 2026-11. **Status:** `evaluated` (optional layer; no public calibration here).

## The mechanism

A judgment model is a small classifier that answers named, atomic questions about an artifact. It does not
generate text, choose actions or write status. It returns probabilities; code combines them into a verdict;
the owner decides.

The useful shape:

```text
state + question -> probability
```

not:

```text
state + "is this good?" -> paragraph
```

## What is worth abstracting

| Primitive | Why it survives |
| --- | --- |
| Atomic yes/no questions | a probability is comparable; a paragraph is not |
| `bad_if: high|low` | the failure direction is explicit, so the combination is code |
| A content-addressed receipt | the verdict can be replayed against the bytes it read |
| A separate owner decision | `(verdict, decision)` is the calibration pair |
| `none` as a first-class driver | the method works without a judge, and its absence is visible |
| Code does counting, order, existence, ranking | the model should not approximate arithmetic |

## The tension

- An uncalibrated probability looks like accuracy. `calibrated: false` must travel with every verdict.
- A question that fires on every item carries no information. Reword or retire it.
- A compound question cannot be calibrated: a rejection cannot tell which property drove it.
- The state leaves the machine. Secrets, credentials and personal data must not be in the judged text.
- A judge that falls back to a chat model is a different instrument; the receipt must name it.

## The calibration loop

1. The gate runs and records a verdict.
2. The owner reads the artifact and the receipt.
3. The owner records `accepted`, `rejected` or `adjusted`, with a note.
4. The pair is stored next to the artifact.
5. When enough pairs exist, calibrate the band for `(driver, version)`.
6. Pin the version; do not calibrate across versions.

Until step 5, findings are leads to read, not reasons to block.

## In this repository

`docs/03-judgment.md` states the contract; `methodology/gates/` specifies the runner and receipt;
`tools/icm_gate.py` is the model-free half. The repository does not include a judge adapter, because the
public value is in the deterministic layer and the contract, not in a vendor call.

## Source

- Public documentation for small classifier models, read at documentation level.
- The design is independent of the vendor; the primitives are the portable part.
