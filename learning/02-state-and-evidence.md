# 02 — State and evidence

## Objective
Make the tree the only status home, and write one piece of evidence that a stranger can replay. You will
practice the distinction between `reading` and `execution`.

## Read
- [`../methodology/05-icm.md`](../methodology/05-icm.md) §5.4–5.7.
- [`../methodology/icm/03-state.md`](../methodology/icm/03-state.md) §3.4–3.6.
- [`../docs/05-process.md`](../docs/05-process.md) §5.5.

## Do
1. In your `my-project/`, set the epic `state: in-progress` only if the owner (you) accepts the grilling.
   Otherwise leave it `proposed`.
2. Write one decision in `docs/decisions/accepted/` and one in `_rejected/`. Give the rejected one a
   `## Reason`. Add one line per decision to `log.md`.
3. Write a tiny verification: a command that prints a known value. For example, a Python script that reads a
   CSV and prints the row count. Put it in `scripts/`.
4. Run it and record the exact command and the observed output in a `verification.md` file.
5. Write a second paragraph in the same file that only *describes* the script without running it. Mark it
   `reading`. Compare the two paragraphs: which one could a stranger replay?

## Verify
```sh
python3 tools/icm_status.py --root my-project validate
```

Then read `verification.md` and ask: does every claim about behavior have a command and an observed result?
If a sentence says "works" without a command, rewrite it or mark it `unproven`.

## Reflect
- Which claim were you tempted to make without running anything?
- What did the rejected decision teach you about the accepted one?
- Is the status of every artifact visible from the tree alone?

## Check yourself
1. What are the four words state, check, gate and receipt, and who writes each?
2. Why is a `done` status without `human_check: done` a validation error?
3. What is the difference between `blocked` and `findings`?

## Done when
The tree validates, the decision folders are correct, and `verification.md` contains at least one replayable
command with its observed result and one clearly marked `reading` claim.

## Go deeper
Add a `blocked` example: a verification command whose prerequisite does not exist. Record it as `skipped`, not
as passed. Explain why.
