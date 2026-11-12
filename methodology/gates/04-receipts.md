# 4. Receipts: the verdict, the owner's word, and freshness

A gate that produces a paragraph is a suggestion. A gate that produces a **receipt** is evidence: it says
which gate ran, over which bytes, with which questions and which model, and it can be compared later. The
receipt format below is the smallest one that supports that comparison.

## 4.1 What a receipt contains

```python
def new_report(gate, scope, cfg):
    return {
        "gate": gate,
        "scope": scope,
        "step": None,
        "model_configured": cfg["model"],
        "model": None,
        "calibrated": cfg["calibrated"],
        "uncertain_band": cfg["uncertain_band"],
        "findings": [],
        "failures": [],
        "truncations": [],
        "artifacts": {},
        "cost": None,
    }
```

| Group | Fields | Why it is there |
| --- | --- | --- |
| identity | `gate`, `scope`, `step`, `at` | which gate over which epic/sprint/step, and when |
| instrument | `model_configured`, `model`, `calibrated`, `uncertain_band` | the verdict is only comparable if the instrument is named |
| inputs | `artifacts` (path → sha256) | what the verdict actually read; the basis of freshness |
| result | `verdict`, `failures`, `findings`, `truncations`, `items`, `judged` | blocked, findings or no findings; what was judged; what was cut |
| options | `ranking`, options hash in the receipt id | advisory ranking, replayable |
| provenance | `cost` | measured spend, when the judge reports it |
| id | `receipt` (16 hex chars) | content address of the decision inputs |

## 4.2 The receipt id

```python
def receipt_id(gate, scope, artifacts, items, questions, model, options_hash, runner_code_hash):
    code = hashlib.sha256(Path(".pace/gate/gate.py").read_bytes()).hexdigest()[:16]
    payload = json.dumps({
        "gate": gate,
        "scope": scope,
        "artifacts": artifacts,
        "items": items,
        "questions": questions,
        "model": model,
        "options": options_hash,
        "code": code,
    }, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()[:16]
```

The id is a hash of the **decision inputs**, not of the output. Two runs that read the same bytes, ask the
same questions with the same model and the same runner code produce the same id; that is what makes
`record` idempotent. The runner code hash means a code change invalidates every future receipt, which is
correct: the gate is not the same instrument after the change.

The id is truncated to 16 hex characters for display. The full hash is not required for uniqueness at this
scale; the fields it covers are what matter.

## 4.3 Recording: append-only, blocked never

```python
def record(report):
    if not report.get("scope") or not report.get("step"):
        raise ValueError("only a gate with a scope and a step is recorded")
    if report["verdict"] == "blocked":
        return {"recorded": False, "reason": "a blocked verdict is not a verdict"}
    rel = receipts_file(report["scope"], report["step"])
    if any(x.get("type") == "verdict" and x.get("receipt") == report["receipt"]
           for x in read_receipts(rel)):
        return {"rel": rel, "recorded": False}
    append_jsonl(rel, {"type": "verdict", "at": now_iso(), **report})
    return {"rel": rel, "recorded": True}
```

Four rules in a dozen lines:

1. **Only a scoped, stepped gate is recorded.** A `state` gate or an `options` run has no step to attach to;
   it is a reading, not a receipt.
2. **`blocked` is never recorded.** A failed judge, a missing artifact or a timeout leaves no line. The log
   cannot be read as "something passed here" when nothing did.
3. **Recording is idempotent by receipt.** Re-running the same gate over unchanged bytes does not append a
   duplicate; the log stays a set of distinct judgments.
4. **A receipt is never rewritten.** A wrong verdict stays; a new run adds a new line. This is what makes
   the log an audit trail instead of a mutable status field.

The file is `receipts.jsonl` beside the scope it judges:

- epic-level steps `01`–`02` → `.pace/epics/eNN-slug/receipts.jsonl`
- sprint steps `03`–`07` → `.pace/epics/eNN-slug/sprints/sNN-slug/receipts.jsonl`

Not a global log. A receipt lives with the artifact it judges, so a reader who has the step also has its
history.

## 4.4 The owner's decision

```python
def record_decision(epic, sprint, step, receipt, decision, note=None):
    if decision not in ("accepted", "rejected", "adjusted"):
        raise ValueError("decision ∈ accepted|rejected|adjusted")
    rel = receipts_file({"epic": epic, "sprint": sprint}, step)
    if not any(x.get("type") == "verdict" and x.get("receipt") == receipt
               and x.get("step") == step for x in read_receipts(rel)):
        raise ValueError(f"receipt {receipt} for {step} is not in {rel}")
    append_jsonl(rel, {
        "type": "owner_decision",
        "at": now_iso(),
        "step": step,
        "receipt": receipt,
        "decision": decision,
        **({"note": note} if note else {}),
    })
    return rel
```

Three design decisions:

- **The vocabulary is closed.** `accepted | rejected | adjusted`; "looks fine", "ok" and "approved" are not
  decisions the receipt can calibrate against.
- **A decision requires an existing receipt in the same file.** You cannot record approval for a gate that
  never ran, and you cannot attach a decision to another scope's receipt.
- **It is a separate call and a separate event.** `record()` writes the machine verdict; the owner (or a
  command acting on the owner's explicit word) writes the decision. The agent never chooses it.

The pair `(verdict, decision)` is the unit calibration needs. A verdict alone says what the judge thought; a
decision alone says what the owner did; neither says whether the gate is precise.

## 4.5 Freshness: derived without calling the judge

```python
def freshness(scope, step):
    cfg = load_config()
    name = cfg["conduct"]["gate_by_step"].get(step)
    gate = cfg["gates"].get(name) if name else None
    if not gate:
        return {"state": "no_gate", "step": step}
    applicable, artifact_map, failures = artifacts_of_gate(gate, scope)
    if not applicable:
        return {"state": "no_gate", "step": step, "gate": name}
    if failures:
        return {"state": "no_artifact", "step": step, "gate": name, "failures": failures}
    last = [x for x in read_receipts(receipts_file(scope, step))
            if x.get("type") == "verdict" and x.get("gate") == name][-1:]
    if not last:
        return {"state": "no_receipt", "step": step, "gate": name,
                "files": sorted(artifact_map)}
    last = last[0]
    changed = [rel for rel, h in artifact_map.items()
               if last.get("artifacts", {}).get(rel) != h]
    gone = [rel for rel in last.get("artifacts", {}) if rel not in artifact_map]
    decision = next((x.get("decision") for x in read_receipts(receipts_file(scope, step))
                     if x.get("type") == "owner_decision"
                     and x.get("receipt") == last["receipt"]), None)
    return {
        "state": "stale" if changed or gone else "current",
        "step": step,
        "gate": name,
        "receipt": last["receipt"],
        "verdict": last["verdict"],
        "decision": decision,
        "changed": changed + gone,
        "files": sorted(artifact_map),
    }
```

| State | Meaning | What the harness does |
| --- | --- | --- |
| `no_gate` | the step has no gate, or the gate type has no artifacts | nothing |
| `no_artifact` | a file the gate reads is missing | the footer shows it; create the artifact before a run is meaningful |
| `no_receipt` | the gate never ran over this step | asks for a run |
| `stale` | a file changed since the last verdict (or disappeared) | asks for a re-run |
| `current` | every hashed input matches the last verdict | no warning |

Why this matters: the hook can answer "is the verdict still about this text?" without a model call, a network
call or a timestamp comparison. It reads the same artifact map the gate used and compares hashes. A file that
changed and changed back is current again; a file touched without a semantic change is still current, because
the hash did not move. A file that was deleted is `stale` and listed in `changed`, because the verdict covered
something that no longer exists.

`decision` is attached from the matching owner event, so a panel can show `accepted` / `rejected` /
`adjusted` next to the verdict. The absence of a decision is not an acceptance.

## 4.6 What the log looks like

One JSON object per line, append-only:

```jsonl
{"type":"verdict","at":"2026-11-03T14:02:11.000Z","gate":"spec","scope":{"epic":"e01-ticket-intake","sprint":"s01-ticket-intake"},"step":"03-spec","verdict":"findings","findings":[{"id":"criterion 3","question":"proof_named","value":0.21}],"failures":[],"artifacts":{".pace/epics/e01-ticket-intake/sprints/s01-ticket-intake/03-spec.md":"<sha256>"},"receipt":"f3fed61a6c1e6402"}
{"type":"owner_decision","at":"2026-11-03T14:10:03.000Z","step":"03-spec","receipt":"f3fed61a6c1e6402","decision":"accepted","note":"criteria 3 and 5 adjusted"}
```

The two lines are the whole contract: the machine's reading, then the owner's word, tied by receipt.

## 4.7 Measured state, and the calibration gap

A public example can show the format but not a statistically meaningful history. The instructive number in
the practice that produced this manual was **zero rejected receipts**: the gate was used as a reading aid,
not as a veto. That is a legitimate use, but it means the gate's precision is unknown — no receipt has been
rejected, so there is no evidence that a finding was wrong.

Until a rejection or a systematically different adjustment exists, the threshold is a default, not a
calibrated instrument. This is the single largest open question in the gate layer.

## 4.8 Porting rules

1. **Hash what the gate reads, nothing else.** A hash of the whole repo makes everything stale; a hash of the
   artifact alone misses a cited decision.
2. **Never record `blocked`.** A log with failed judgments is a log where "no line" no longer means "not run".
3. **Keep the owner decision separate.** If the same function writes verdict and decision, the calibration
   pair is no longer independent.
4. **Keep the receipt id stable across re-runs over unchanged inputs.** Idempotency is what lets a hook retry
   without polluting the log.
5. **Show freshness, not a status field.** A derived "stale" cannot drift; a written "current" can.

## What this does not cover

The calibration study and the statistics of a real receipt corpus. Those are open in
[`../icm/05-limits.md`](../icm/05-limits.md) and [`../../docs/09-open.md`](../../docs/09-open.md). The next
file, [`05-enforcement.md`](05-enforcement.md), shows how the guard, the hook and the loop consume these
receipts.
