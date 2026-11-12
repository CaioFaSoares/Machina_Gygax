# 8. Recipe — starting a project on this method

Ordered, each step usable on its own. The order matters: contracts first, roster second, code last.

## 8.1 Before writing anything

1. **Write the working contract** — `AGENTS.md` with: what the product is, where each fact lives, what
   agents may and may not do, the evidence rule, the privacy rule, and the state of the work. Without it,
   every role reinvents the context and there is no shared instruction to inherit.
2. **Write the process file** — the seven steps with output and human gate per step (`docs/PROCESS.md`),
   and the status vocabulary with its transitions.
3. **Write the conventions** — ids, file names, frontmatter per artifact, evidence format
   (`docs/conventions.md`). One page; it is the thing the judge and the validator will check.
4. **Decide where status lives** — step cards (`.pace/`) or tracker issues. Exactly one. Never both. If the
   tracker holds status, documents must say so and never mirror it.

## 8.2 The judgment layer

5. **One JSON with every question and threshold** (`gates.json`), owned and reviewed by the human. Nothing
   in code, nothing in prose. Minimum viable content:
   - `model`, `calibrated: false`, `uncertain_band: [0.3, 0.7]`;
   - `limit_state_chars`, `limit_item_chars`;
   - one entry per gate: item source (file + section regex), questions with `bad_if: high|low`, and the
     code checks by name;
   - `conduct`: `gate_by_step`, `artifact_by_step`, `roles_by_step`, `role_min_confidence`;
   - `guard`: protected prefixes, receipt pattern, owner-only fields.
6. **Write the runner** (`gate.py` or `gate.mjs`): assemble state from the tree → run the code checks →
   extract items → ask the judge per item + global questions → combine in code → verdict + receipt. It must
   refuse to record `blocked` and be idempotent by receipt.
7. **Write the decision recorder** — a separate call, requiring an existing receipt, invoked only after the
   owner speaks. Never let the agent choose the decision.
8. **Write the freshness comparison** — hash every artifact the gate reads, compare with the last verdict's
   hashes. Three outputs: `no_receipt | stale | current`.

If you do not want a judge yet, stop after step 6 with a deterministic gate. The repository's
`tools/icm_gate.py` is a working starting point: it checks the mechanical properties and writes a receipt
without any model.

## 8.3 The harness layer

9. **One command, one mode per step**, plus `status`, `continue`, `decide`, `implement`. The mode argument is
   an enum, never free text.
10. **The hook** with four jobs: guard (writes that pass a gate, protected paths, receipts, the judge's own
    files), freshness (once per turn), stop (once per state), status (footer).
11. **The loop** — only if the project has more than a handful of tickets: `plan` (read-only) → owner's `go`
    (role + owned files) → `step` (snapshot, dispatch, snapshot, verify, judge) → `close` (generated block
    inside markers + the step gate). Exit conditions are code: verification at exit 0, no measured file
    change on retry ⇒ `blocked` after `max_iterations`.

## 8.4 The roster

12. **Write the roster before the first slice**, in this order: `00` (entry, integrates, writes proposals),
    `01` (independent decision review, `agree|challenge|block`), `02` (state), `10`/`11` (discovery + one
    doubt), `20`/`21` (documentary and data coherence), `30` (slicer), `40`/`41` (coordination and seams),
    `42`/`43`/`44`/`45` (owners and troubleshooter), `52`/`53`/`54` (PoC, doubt, code reading), `60`
    (delivery review).
    Each file: frontmatter (`name`, `description`, `tools`, `spawns`, `blocking`), anchor, position,
    prohibitions, evidence obligations.
13. **Link the roster** into the harness (`.omp/agents → ../.pace/agents`, or the harness's discovery path).
    Never copy. Never put a model in the role.
14. **Route models by environment**, alias in `task.agentModelOverrides`, concrete selector in `modelRoles`;
    `judge` with no chat-model fallback.

## 8.5 Content

15. **Spec before code**, with numbered acceptance criteria, each naming its proof (a command or a user
    action plus the expected result). The implementation target declares root, runtime, toolchain,
    persistence, forbidden fallbacks and the verification commands.
16. **Tickets as vertical slices**: `Owner`, `Covers`, `Done when`, `Blocked by`, `Files`. One file per
    ticket, acyclic edges, every criterion covered.
17. **Tests**: smoke proves every change; the permanent suite is one e2e test per critical journey; no small
    tests unless the owner asks in writing; a failing e2e test blocks delivery.
18. **Evidence per criterion** in the implementation record: command, observed result, and the commit.
    `reading` never stands in for `execution`.

## 8.6 The don'ts

- Do not create a status table, an index of statuses, or a dashboard that stores its own truth.
- Do not copy a paragraph between documents; cite the path.
- Do not let the judge write `status`, close a step, pick the next action, or generate artifact text.
- Do not ask the model what code can count.
- Do not put a threshold in code, or a question outside the one reviewed JSON.
- Do not fall back to another toolchain, runtime or model class when something is missing — block.
- Do not let a subagent write outside its declared files, commit, or edit protected paths.
- Do not keep a gate that fires on every item; reword it or retire it.
- Do not record approvals only; the negative class is what calibrates.
- Do not implement memory before the admission funnel is measured over the journal.

## 8.7 What to automate next

The pieces that usually come after the first cycle:

| Missing piece | Why it matters | Where it belongs |
| --- | --- | --- |
| An **engine switch** that changes the model group in one operation | per-role concrete selectors are the current failure | environment config, aliases |
| A **freshness watcher** that recomputes on artifact change without the agent | freshness exists per gate; nothing watches continuously | hook |
| One **panel** joining step + live subagents + receipts | two unrelated views today | UI, as a projection |
| **Calibrated thresholds** from the receipts already on disk | `calibrated: false` in every project | the receipts store |
| A **memory admission gate** over the journal | nothing crosses sessions deliberately | a separate service |
| A **dependency-graph dispatch** for parallel slices | prose today, serial loop | the conductor |

The order that the research recommends is the order of usefulness, not of ambition: **conduct without a TUI
→ minimal frame → judgment in the flow → decision and record → sessions and worker → memory and engine
switching.** Everything before "sessions and worker" works with the tree and the owner alone.

## 8.8 A one-page checklist

- [ ] Observable result in one sentence.
- [ ] Gate owner named.
- [ ] One status home chosen.
- [ ] `AGENTS.md` with facts, permissions, evidence and privacy.
- [ ] `docs/PROCESS.md` with the seven steps and who closes.
- [ ] Epic with result, proof and non-goals.
- [ ] `01-grilling` with decisions/discards/open questions.
- [ ] `02-domain` with terms and decisions (or `not-applicable` with reason).
- [ ] Sprint `conditional`, not open.
- [ ] `03-spec` with criteria and proofs.
- [ ] Tickets with owner, coverage, done when and blocked by (or one declared slice).
- [ ] Verification declared before implementing.
- [ ] `05` with command + result, not prose.
- [ ] `07-handoff` resumable without the conversation.

**Next:** [`09-open.md`](09-open.md) for the decisions that are still open, or
[`../onboarding/03-assembly.md`](../onboarding/03-assembly.md) for the guided version.
