# 9. Open decisions and risks

Nothing here is a bug in a product. Each item is a decision that belongs to the owner, with what it blocks
and the recommendation of the research.

## 9.1 Decisions waiting

| # | Decision | Why it is open | Recommendation |
| --- | --- | --- | --- |
| 1 | **Calibrate, and with what data** | No public project has a rejected receipt corpus; no gate is calibrated | Start recording `rejected`/`adjusted` even on artifacts fixed in the same session; calibrate `(driver, version)` on the resulting pairs |
| 2 | **Pin the judge version** | A catalogue may expose only `latest`; calibration is meaningless across versions | Pin the exact version the moment a threshold is calibrated |
| 3 | **Judge remote vs local** | Judged text leaves the machine; artifacts carry product decisions and code | Keep the driver port; add a local scorer for private projects; `none` stays first-class |
| 4 | **Secret detection before sending** | The "contains a credential?" question requires receiving the secret | Implement the local stage; until then treat "no secrets in artifacts" as a human rule |
| 5 | **Where the harness core lives and in what language** | The method is portable; the implementation is not | Keep the core independent of any one product so it can conduct with the worker down |
| 6 | **Worker split** | An in-process loop owns the context; an external CLI owns the editing | Method on the in-process loop, editing on the CLI, behind one contract, pinned, with a declared fallback |
| 7 | **Memory store** | The admission funnel is designed, not measured | Measure the funnel over the journal first; choose the store after |
| 8 | **Tracker as status home** | Some projects use frontmatter, others use issues | One home per project, stated in `AGENTS.md`; the tracker is never a second control plane |
| 9 | **Test policy across projects** | Some projects forbid small tests; others use test-first | Adopt the policy per project and change the `spec` gate in the same commit |
| 10 | **Parallel dispatch** | The loop is serial; parallelism is often prose | Build the dependency-graph dispatch before promising parallel slices |

## 9.2 Risks, with the mitigation already in place

| Risk | Severity | Evidence | Mitigation in force |
| --- | --- | --- | --- |
| **False verdict steers a delivery** | medium | a gate can record an approval over crashing code; a code check can produce a false finding | the verdict is advisory; `no_findings` is not approval; findings read in the artifact before being repeated |
| **Uncalibrated thresholds read as accuracy** | high | `calibrated: false` everywhere; the band is generic | every rendering prints `calibrated: false`; findings are leads |
| **Judge noise burns owner attention** | high | a question that fires on every handoff | retire or reword; a gate that fires always carries zero information |
| **Vendor blocks the editing worker** | high | a provider can change terms and block a harness from using a subscription | worker contract + declared fallbacks; never depend on CLI internals |
| **Privacy leak through the state** | high | artifacts carry product decisions and code; zero-retention may be enterprise-only | keep states short and derived; local driver for private projects; no-secrets rule |
| **Second control plane** | medium | every design doc repeats the prohibition | the harness stores no queue, no eligibility, no scheduler; `reconcile` is a command, not a service |
| **Process debt hidden** | medium | a card published outside the skill, not recorded | overrides are recorded next to the artifact |
| **Documentation drift by copying** | medium | a process doc still describes another project's commands | one fact, one home; stale sections are a finding, not a style issue |
| **Roster duplication** | medium | a roster copy carrying different models for the same roles | link, never copy; model in environment only |
| **Receipt log rewritten to look clean** | low | the guard blocks hand-written receipts | append-only; a wrong receipt stays and is superseded |
| **Loop spinning on model advice** | medium | an advisory global question causes retries with no file change | retry exits on measured change; a global `UNCERTAIN` is advisory |

## 9.3 Known process debt

| Area | Debt | Where it is written |
| --- | --- | --- |
| Examples | Beacon and Quarry close one loop each; neither is a long project with weeks of tickets | `examples/*/README.md` |
| Calibration | no rejected receipt exists; the band is a default | `methodology/gates/04-receipts.md` §4.7 |
| Durability | Relay is a simulation, not a production runtime | `examples/relay/README.md` |
| Portability | every example was written by the same author | this file, §9.2 |
| Memory | the admission funnel is a design | `methodology/04-durable-teams.md` §4.6 |

## 9.4 What would change the most, cheapest

Three measurements, in this order, would upgrade every claim in this documentation from "designed" to
"observed":

1. **One rejected receipt.** Read a gate's finding, disagree in writing, record `rejected` with the reason.
   That single line creates the negative class and makes the calibration question concrete.
2. **One closed implementation loop over a longer project.** The loop is the only major mechanism never
   exercised to the end at scale in public.
3. **One freshness interruption in real work** — artifact changed after the verdict, hook fired, gate
   re-ran, receipt superseded. Witnessing it once is worth more than the design text.

## 9.5 The honest boundary

The method guarantees that:

- a decision has a home, and its status is its folder or a field in its own file;
- a step that claims to be done has a human check (in this variant) or a named check (in the general
  method);
- a machine verdict can be replayed against the bytes it read;
- a stale artifact is visible without asking anyone;
- a new session can resume from the tree, not from the conversation.

It does **not** guarantee that:

- the decision was good;
- the spec covers the real requirement;
- the verification command exercises the criterion;
- the judge's probability is right;
- the owner read carefully;
- the process is faster than a competent person with a good memory.

The last point is the boundary. Machina Gygax protects judgment from being lost, invented or attributed to
the wrong person. It does not replace judgment.

## 9.6 What would change our mind

- **A rejected-receipt corpus.** If the owner rejects a finding and the artifact was in fact fine, the
  question or threshold is wrong. Ten such cases would be enough to recalibrate one gate.
- **A second team running the same contracts without the original author.** The transplant recipe exists;
  the independent run does not.
- **A comparison on a real project.** Same work, two processes, defect and rework measured. Expensive and
  rare; without it, the benefit claim stays a design argument.
- **A failure of the state derivation under concurrency.** If two writers can produce a tree that the
  validator calls valid while the work is duplicated, the "one writer per file" rule needs an enforcement
  stronger than a ticket field.

Until one of those arrives, the right posture is the one the documents already use: the structure is
trustworthy where it is derived and enforced, and the judgment is the owner's.

**Next:** [`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md) for the full limits, or
[`../CONTRIBUTING.md`](../CONTRIBUTING.md) if you want to help close one of these gaps.
