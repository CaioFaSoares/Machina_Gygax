# 03 — Your first gate

## Objective
Write a spec that passes the deterministic gate, then add one finding and watch the gate catch it. You are
learning the split between code checks and judgment.

## Read
- [`../methodology/gates/01-declaration.md`](../methodology/gates/01-declaration.md) §1.2–1.3.
- [`../methodology/gates/03-code-checks.md`](../methodology/gates/03-code-checks.md) §3.2.
- [`../examples/beacon/.pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/03-spec.md`](../examples/beacon/.pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/03-spec.md).

## Do
1. Open your sprint and write `03-spec.md` with these sections:
   - `## Implementation target` with `Root`, `Runtime`, `Persistence`, `Toolchain`, `Forbidden fallbacks`,
     `Verification`;
   - `## Acceptance criteria` with at least three numbered criteria, each containing `Proof:` and a command or
     a user action with an expected result;
   - `## Decisions cited`;
   - `## Out of scope`.
2. Run:
   ```sh
   python3 tools/icm_gate.py --root my-project --step 03
   ```
3. If it reports findings, fix the artifact, not the gate. Re-run until `no findings`.
4. Add a criterion that says "looks good" with no proof. Re-run. The gate must fail. Remove the bad criterion.
5. Run with `--write` and inspect `receipts.jsonl`. Run it again; the receipt must not duplicate.

## Verify
The gate exits `0` on the clean spec and `1` on the bad one. The receipt id is stable across re-runs over
unchanged bytes. The `receipts.jsonl` line contains the artifact hash and the findings.

## Reflect
- Which finding was a code check, and which would need a judge?
- Did you try to fix the gate instead of the spec? What did that feel like?
- What is the smallest spec that still fails usefully?

## Check yourself
1. Why is coverage a set operation in code rather than a question to the model?
2. What does `blocked` mean, and why is it never recorded?
3. What makes a receipt content-addressed?

## Done when
The clean spec passes, the bad spec fails, the receipt is idempotent, and you can explain the difference
between the code check and the semantic question.

## Go deeper
Add a `04-tickets.md` with two tickets. Run `--step 04`. Then add a file to two tickets and watch the
one-writer check fail.
