# 07 — Capstone

## Objective
Run one complete cycle on a small project and leave a tree that a stranger can continue without you. This is
the method's real test: not that the code works, but that the state survives the conversation.

## Read
- [`../docs/05-process.md`](../docs/05-process.md) — the whole cycle.
- [`../docs/07-lessons.md`](../docs/07-lessons.md) §7.4 — the operational traps.
- [`../examples/beacon/`](../examples/beacon/README.md) — a complete example.

## Do
Choose a project you can finish in a day. It must have an observable result and a runnable verification. Then:

1. **Grilling.** Write `01-grilling.md` with at least four decisions, two discards and two open questions.
   Have the owner (you or a partner) accept it. Only then write `human_check: done`.
2. **Domain.** Write one decision file per architectural choice. Put the glossary terms in `02-domain.md`.
3. **Spec.** Write numbered criteria, each with a proof. Add the implementation target. Run the gate.
4. **Tickets.** Split into at least two vertical slices. Name the owner and the files. Run the gate.
5. **Implementation.** Open the sprint (owner act). Implement one ticket at a time. Record the command and the
   observed result. Do not claim a criterion you did not run.
6. **Review.** A reviewer (a person or a read-only agent) checks the criteria against the evidence and returns
   `agree`, `challenge` or `block`. Record how each finding was handled.
7. **Handoff.** Write the zero-context handoff: where it stopped, what is proven, what is open, the traps, the
   next act, what not to do.
8. **Close.** The owner marks the step done, then the sprint. The agent does not.

## Verify
```sh
python3 tools/icm_status.py --root my-project validate
python3 tools/icm_status.py --root my-project status
python3 tools/icm_gate.py --root my-project --step 05
```

The tree is clean, the gate is clean (or the findings are explained), and the handoff contains no claim of
execution without a command and a result.

Then run the **zero-context test**: give the handoff to someone who did not watch you work. Ask them to state
where the work stopped, what is open, what not to do and the next act. If they need to ask you, the handoff is
not done.

## Reflect
- Which step did you want to skip? What would have broken if you had?
- Where did the evidence rule change your behavior?
- What was the most expensive mistake, and at which step was it cheapest to catch?
- What would you change in the process for the next cycle?

## Check yourself
1. What did the owner decide that the agent proposed?
2. Which gate finding was a code check, and which was a judgment?
3. What is the difference between the working tree and the delivery?

## Done when
The tree validates, the cycle is complete, the handoff passes the zero-context test, and `notes/07-capstone.md`
contains the four reflection answers.

## Go deeper
Run the same cycle again on a second project with a different rigor level. Compare the artifacts, not the
code. Which artifact would you drop first, and what risk does that introduce?
