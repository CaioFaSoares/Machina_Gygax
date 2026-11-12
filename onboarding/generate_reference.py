#!/usr/bin/env python3
"""Generate a project-specific ICM reference and, optionally, a project skeleton.

Standard library only. No network, no model, no third-party package.

The questionnaire has a quick mode (10 questions) and a full mode (16). Answers
can come from stdin or from a JSON file. The generator also accepts the legacy
Portuguese keys and values, so an old answers file still works.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

KIT = Path(__file__).resolve().parent
ROOT = KIT.parent
TEMPLATE = KIT / "05-reference-template.md"
DEFAULT_OUT = KIT / "outputs"
VERSION = "1.0"

TYPES = {
    "web": "web application, panel or SaaS",
    "api": "service or API consumed by another system",
    "cli": "command-line tool or library",
    "data": "pipeline, ETL, report or data model",
    "automation": "integration, bot, routine or operational agent",
    "desktop": "native or installable app",
    "game": "game or interactive experience",
    "other": "something that does not fit the list",
}
EXISTS = {"new": "starting from zero", "prototype": "code exists, not production", "production": "real users; changes need care"}
APPROVERS = {"owner": "you", "partner": "partner or close leadership", "client": "external client", "team": "several people with different roles", "other": "committee, legal, etc."}
RISKS = {
    "deadline": "cut scope early; a small first sprint; fast decisions",
    "security": "threats, data, permissions, secrets, audit",
    "cost": "budget, model/infra limits, measure before scaling",
    "quality": "strong criteria, independent review, e2e of the critical journey",
    "learning": "spikes, explicit open questions, recorded discards",
}
RIGORS = {"light": "prototype or personal, low risk", "standard": "client or small team, real product", "high": "production, sensitive data, external client, audit"}
TOOLS = {"omp": "oh-my-pi", "claude": "Claude Code", "codex": "Codex", "none": "manual operation", "other": "another harness"}
STATUS_HOMES = {"tree": "the .pace/ tree (frontmatter and folder)", "issues": "the tracker issues (the tracker is the only status home)"}
PRIVACY = {"local": "content must not leave the machine or network", "external": "content may go to a model or cloud provider", "mixed": "part may leave, part may not; state which", "undefined": "not decided yet"}

TYPE_PROOF = {
    "web": ("the real browser flow + an e2e test of the critical journey + accessibility", "a static screenshot"),
    "api": ("an observed request/response, the contract, an error and an authorization case", "the endpoint exists"),
    "cli": ("a command with a real input and its exit code", "the help text"),
    "data": ("counts, a sample, a reconciliation and idempotency", "the job ran without error"),
    "automation": ("a real event -> an observed effect; failure and retry", "the integration is configured"),
    "desktop": ("the installed app, the real flow, IPC and persistence", "the build compiles"),
    "game": ("someone plays the main loop; save and resume work", "the menu opens"),
    "other": ("a command or user action with an observed result", "a plausible description"),
}

RISK_QUESTIONS = {
    "deadline": ["What will you cut if the date slips?", "Which decision cannot wait for the next sprint?"],
    "security": ["Which data is sensitive, and where can it appear?", "Who is the adversary, and what do they gain?"],
    "cost": ["What is the cost per run and per month?", "What happens when the budget is reached?"],
    "quality": ["Which journey is critical enough for an e2e test?", "What would make you reject a delivery that meets the criteria?"],
    "learning": ["What is the cheapest experiment that reduces the uncertainty?", "What would make you cancel the capability?"],
}

ROLE_CATALOG = {
    "light": [
        ("00-lead", "routes work, writes proposals, owns no product code", "read, grep, glob, write"),
        ("42-implementer", "implements one slice inside its files", "read, grep, glob, bash, edit, write"),
        ("60-reviewer", "read-only verdict with evidence", "read, grep, glob"),
    ],
    "standard": [
        ("00-lead", "routes work, integrates, writes proposals", "read, grep, glob, task, write"),
        ("01-reviewer", "independent decision/delivery review", "read, grep, glob"),
        ("20-architecture", "coherence between epic, spec, decisions and glossary", "read, grep, glob"),
        ("42-implementer", "implements one slice inside its files", "read, grep, glob, bash, edit, write"),
        ("60-reviewer", "delivery verdict against criteria and evidence", "read, grep, glob"),
    ],
    "high": [
        ("00-lead", "routes work, integrates, writes proposals", "read, grep, glob, task, write"),
        ("01-reviewer", "independent decision/delivery review", "read, grep, glob"),
        ("20-architecture", "documentary coherence and contracts", "read, grep, glob"),
        ("21-data", "schema, migrations, data contracts", "read, grep, glob"),
        ("30-slicer", "vertical slices and blocking edges", "read, grep, glob"),
        ("40-loop", "coordinates owners and the measured loop", "read, grep, glob, task"),
        ("42-implementer-backend", "backend slice owner", "read, grep, glob, bash, edit, write"),
        ("43-implementer-frontend", "frontend slice owner", "read, grep, glob, bash, edit, write"),
        ("44-implementer-integration", "integration slice owner", "read, grep, glob, bash, edit, write"),
        ("60-reviewer", "delivery verdict against criteria and evidence", "read, grep, glob"),
    ],
}

GATE_ROWS = [
    ("01-grilling", "decisions, discards, open questions", "the owner recognizes the decisions as theirs"),
    ("02-domain", "decisions and glossary", "terms and consequences"),
    ("03-spec", "numbered criteria and implementation target", "scope, proof, forbidden fallbacks"),
    ("04-tickets", "vertical slices with owners and edges", "granularity and blocks"),
    ("05-implementation", "code and evidence per criterion", "the real path was exercised"),
    ("06-review", "verdicts and how findings were handled", "the owner accepts the handling"),
    ("07-handoff", "passage without the conversation", "resumable without the chat"),
]

DEFAULTS = {
    "name": "Untitled project",
    "result": "a person can do something observable",
    "type": "other",
    "stack": "not decided",
    "exists": "new",
    "approver": "owner",
    "risk": "learning",
    "rigor": "standard",
    "tool": "omp",
    "first_delivery": "the smallest vertical slice that is worth seeing",
    "status_home": "tree",
    "verification": "not defined yet; first act: discover the command",
    "deadline": "no date; review when the first slice is ready",
    "privacy": "undefined",
    "team": "one person",
    "out_of_scope": "mobile app, integrations, reports",
}

ALIASES = {
    "nome": "name",
    "resumo": "result",
    "tipo": "type",
    "existente": "exists",
    "aprovador": "approver",
    "risco": "risk",
    "rigor": "rigor",
    "ferramenta": "tool",
    "primeira_entrega": "first_delivery",
    "verificacao": "verification",
    "prazo": "deadline",
    "privacidade": "privacy",
    "equipe": "team",
    "fora_escopo": "out_of_scope",
}

VALUE_ALIASES = {
    "type": {"web": "web", "api": "api", "cli": "cli", "dados": "data", "automacao": "automation", "desktop": "desktop", "jogo": "game", "outro": "other"},
    "exists": {"novo": "new", "prototipo": "prototype", "producao": "production"},
    "approver": {"socio": "partner", "cliente": "client", "equipe": "team", "outro": "other"},
    "risk": {"prazo": "deadline", "seguranca": "security", "custo": "cost", "qualidade": "quality", "aprendizado": "learning"},
    "rigor": {"leve": "light", "padrao": "standard", "alto": "high"},
    "tool": {"dsh": "omp", "nenhuma": "none", "outra": "other"},
    "status_home": {"pace": "tree", "issues": "issues"},
    "privacy": {"local": "local", "externo": "external", "misto": "mixed", "indefinido": "undefined"},
}

CHOICE_MAPS = {
    "type": TYPES,
    "exists": EXISTS,
    "approver": APPROVERS,
    "risk": RISKS,
    "rigor": RIGORS,
    "tool": TOOLS,
    "status_home": STATUS_HOMES,
    "privacy": PRIVACY,
}


def norm(value: str) -> str:
    text = unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def slugify(value: str) -> str:
    return norm(value) or "project"


def one_line(value: str) -> str:
    return " ".join(str(value).split())


def coerce_choice(value: str, field: str) -> str:
    raw = norm(value)
    raw = VALUE_ALIASES.get(field, {}).get(raw, raw)
    if raw in CHOICE_MAPS[field]:
        return raw
    raise ValueError(f"{field}: invalid value {value!r}; choose one of {', '.join(CHOICE_MAPS[field])}")


def finalize(raw: dict) -> dict:
    data = dict(DEFAULTS)
    for key, value in raw.items():
        key = str(key).strip().lower().replace("-", "_").replace(" ", "_")
        key = ALIASES.get(key, key)
        if key in data:
            data[key] = one_line(value) if isinstance(value, str) else value
    if str(data["name"]).strip() in ("", DEFAULTS["name"]):
        raise ValueError("name is required")
    for field in ("type", "exists", "approver", "risk", "rigor", "tool", "status_home", "privacy"):
        data[field] = coerce_choice(str(data[field]), field)
    return data


def ask_text(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or default


def ask_choice(label: str, mapping: dict, default: str, field: str) -> str:
    keys = list(mapping)
    print(f"\n{label}")
    for index, key in enumerate(keys, 1):
        print(f"  {index}. {key} — {mapping[key]}")
    value = input(f"choice [{default}]: ").strip().lower()
    if not value:
        return default
    if value.isdigit() and 1 <= int(value) <= len(keys):
        return keys[int(value) - 1]
    return coerce_choice(value, field)


def collect_interactive(quick: bool) -> dict:
    print("\n=== ICM project reference ===")
    answers = {
        "name": ask_text("Project name", DEFAULTS["name"]),
        "result": ask_text("Observable result (one sentence)", DEFAULTS["result"]),
        "type": ask_choice("Delivery type", TYPES, DEFAULTS["type"], "type"),
        "stack": ask_text("Stack (language, framework, runtime, deploy)", DEFAULTS["stack"]),
        "exists": ask_choice("Does the project already exist?", EXISTS, DEFAULTS["exists"], "exists"),
        "approver": ask_choice("Who approves?", APPROVERS, DEFAULTS["approver"], "approver"),
        "risk": ask_choice("Dominant risk", RISKS, DEFAULTS["risk"], "risk"),
        "rigor": ask_choice("Rigor level", RIGORS, DEFAULTS["rigor"], "rigor"),
        "tool": ask_choice("Agent tool", TOOLS, DEFAULTS["tool"], "tool"),
        "first_delivery": ask_text("First deliverable (smallest vertical slice)", DEFAULTS["first_delivery"]),
    }
    if not quick:
        answers["status_home"] = ask_choice("Where does status live?", STATUS_HOMES, DEFAULTS["status_home"], "status_home")
        answers["verification"] = ask_text("How will you prove it works?", DEFAULTS["verification"])
        answers["deadline"] = ask_text("Deadline and review cadence", DEFAULTS["deadline"])
        answers["privacy"] = ask_choice("Privacy classification", PRIVACY, DEFAULTS["privacy"], "privacy")
        answers["team"] = ask_text("Team and roles", DEFAULTS["team"])
        answers["out_of_scope"] = ask_text("Out of scope (3-5 items)", DEFAULTS["out_of_scope"])
    return finalize(answers)


def load_answers(path: str) -> dict:
    data = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("answers JSON must be an object")
    return finalize(data)


def build_form(a: dict) -> str:
    if a["rigor"] == "light":
        return (
            "A **light pipeline**: one epic, one or two sprints, three roles, and `02`, `04` and `06` may be "
            "`not-applicable` with a reason. The human gate is still the owner's."
        )
    if a["rigor"] == "high":
        return (
            "A **high-rigor pipeline**: epic and sprint levels, a full roster, deterministic gates, optional "
            "receipts and a field-level guard. More artifacts are justified by the failure mode you named."
        )
    return (
        "A **standard pipeline**: epic and sprint levels, five roles, all seven steps, and one human gate per step. "
        "A deterministic gate is recommended; a judge is optional."
    )


def build_tree(a: dict, slug: str) -> str:
    return "\n".join([
        "```text",
        f"{slug}/",
        "  AGENTS.md",
        "  docs/",
        "    PROCESS.md",
        "    product.md",
        "    glossary.md",
        "    decisions/{_proposed,accepted,_rejected}/ + log.md",
        "  .pace/",
        f"    epics/e01-{slug}/",
        "      README.md",
        "      01-grilling.md",
        "      02-domain.md",
        "      receipts.jsonl",
        f"      sprints/s01-{slug}/",
        "        CONTEXT.md",
        "        03-spec.md … 07-handoff.md",
        "        receipts.jsonl",
        "    handovers/",
        "    agents/",
        "```",
    ])


def build_roles(a: dict) -> str:
    rows = ["| Role | Purpose | Tools |", "| --- | --- | --- |"]
    for role, purpose, tools in ROLE_CATALOG[a["rigor"]]:
        rows.append(f"| `{role}` | {purpose} | `{tools}` |")
    rows.append("")
    rows.append(
        "A role is an authority contract, not a persona. The model is configuration, not part of the role. "
        "Every role carries its prohibitions and its return format."
    )
    return "\n".join(rows)


def build_gates(a: dict) -> str:
    light = a["rigor"] == "light"
    rows = ["| Step | Output | Gate | This project |", "| --- | --- | --- | --- |"]
    for step, output, gate in GATE_ROWS:
        required = "required"
        if light and step in ("02-domain", "04-tickets", "06-review"):
            required = "optional — `not-applicable` with a reason"
        rows.append(f"| `{step}` | {output} | {gate} | {required} |")
    rows.append("")
    rows.append(
        "A step that does not apply keeps its file with `status: not-applicable` and one line of reason. "
        "It is never deleted."
    )
    return "\n".join(rows)


def build_verification_section(a: dict) -> str:
    proof, not_proof = TYPE_PROOF[a["type"]]
    lines = [
        f"**Declared verification:** {a['verification']}",
        "",
        f"For a **{a['type']}** delivery, the proof is usually {proof}. A screenshot, a help text or a "
        f"compiling build is not proof: {not_proof}.",
        "",
        "The first act is to confirm that the command exists and fails for the right reason. If it does not, the "
        "spec is not ready.",
    ]
    if a["privacy"] in ("local", "mixed"):
        lines += [
            "",
            "**Privacy:** the deterministic gate and the owner's read do not need a remote model. Do not add a "
            "remote judge to a project classified as local; use a script check and the human gate.",
        ]
    elif a["privacy"] == "external":
        lines += [
            "",
            "**Privacy:** the judged text may leave the machine. Keep secrets, credentials and personal data out "
            "of specs, issues and receipts.",
        ]
    else:
        lines += [
            "",
            "**Privacy:** not decided. Treat it as local until the owner classifies it; the default safe path is "
            "no remote judge.",
        ]
    return "\n".join(lines)


def build_risk_section(a: dict) -> str:
    lines = [f"**Dominant risk:** `{a['risk']}` — {RISKS[a['risk']]}.", ""]
    lines.append("Questions this risk makes mandatory:")
    for question in RISK_QUESTIONS[a["risk"]]:
        lines.append(f"- {question}")
    if a["exists"] == "production":
        lines.append("- What is the baseline verification today, and what is the rollback?")
    if a["approver"] == "client":
        lines.append("- What did the client see and decide, and where is it recorded?")
    return "\n".join(lines)


def build_first_sprint(a: dict) -> str:
    lines = [
        f"1. **Confirm the result:** {a['result']}",
        f"2. **Write `01-grilling`:** decisions, discards and open questions for the first slice ({a['first_delivery']}).",
        "3. **Write `02-domain`:** one decision per file; record the stack and the data contract.",
        "4. **Write `03-spec`:** numbered criteria, each with a proof. Declare the verification command.",
        "5. **Write `04-tickets`:** split into vertical slices; name the owner and the files.",
        "6. **Ask the owner to open the sprint:** `conditional` is not `open`.",
        "7. **Implement one ticket at a time:** record command + observed result.",
        "8. **Review and handoff:** a zero-context reader must be able to continue.",
    ]
    if a["rigor"] == "light":
        lines = [line for line in lines if "04-tickets" not in line]
        lines.insert(4, "4. **Declare the single slice:** at light rigor, one slice and one writer are enough.")
    return "\n".join(lines)


def build_questions(a: dict) -> str:
    rows = [
        ("Owner", "What does a person do when this is done?"),
        ("Owner", "What would make you reject a delivery that meets the criteria?"),
        ("Owner", "Who can say no, alone?"),
        ("Product", "What is the first vertical slice, end to end?"),
        ("Product", "What is out of scope in this cycle?"),
        ("Technical", f"What command or action proves the {a['type']} surface?"),
        ("Technical", "What is missing on this machine that would block the first slice?"),
        ("Risk", RISK_QUESTIONS[a["risk"]][0]),
    ]
    lines = ["| Who | Question |", "| --- | --- |"]
    for who, question in rows:
        lines.append(f"| {who} | {question} |")
    return "\n".join(lines)


def build_checklist(a: dict) -> str:
    items = [
        "I can state the observable result in one sentence.",
        f"I know who approves and who executes ({a['approver']}).",
        f"I chose one status home ({a['status_home']}).",
        "`AGENTS.md` exists and routes; it does not declare status.",
        "`docs/PROCESS.md` names the seven steps and the owner.",
        "The first `01-grilling` has decisions, discards and open questions with origins.",
        "The first slice has a declared verification command.",
        "I know what I will not do in this cycle.",
        "I know where the handoff goes.",
    ]
    return "\n".join(f"- [ ] {item}" for item in items)


def build_readings() -> str:
    return "\n".join([
        "- [`docs/01-system.md`](../docs/01-system.md) — the five layers and the loop.",
        "- [`docs/05-process.md`](../docs/05-process.md) — the seven steps.",
        "- [`methodology/05-icm.md`](../methodology/05-icm.md) — the folder grammar.",
        "- [`methodology/gates/README.md`](../methodology/gates/README.md) — the machine gate.",
        "- [`omp/README.md`](../omp/README.md) — the harness.",
        "- [`examples/beacon/README.md`](../examples/beacon/README.md) — a complete standard-rigor tree.",
        "- [`examples/pocket/README.md`](../examples/pocket/README.md) — a light-rigor tree.",
    ])


def build_next_acts(a: dict) -> str:
    if a["exists"] == "production":
        first = "Inventory the current system and run the baseline verification; record what fails."
    elif a["exists"] == "prototype":
        first = "Inventory what exists, decide what to keep, and pick the next change."
    else:
        first = "Write `AGENTS.md` and `docs/PROCESS.md`, then the first epic and `01-grilling`."
    acts = [
        first,
        "Conduct the first grilling; do not open a sprint before `01` and `02` are accepted.",
        "Write the first spec and declare its verification command.",
        "Run the first slice; record command + observed result, not a narrative.",
    ]
    return "\n".join(f"{index}. {act}" for index, act in enumerate(acts, 1))


def build_scaffold_note(args: argparse.Namespace) -> str:
    if not args.scaffold:
        return "No scaffold was requested. Use `--scaffold <path>` to create one."
    return (
        f"Scaffold created at `{Path(args.scaffold).expanduser()}`. Every file contains `TODO`; the generator "
        "did not choose the result, the stack or the non-goals. Read and edit the files before treating them as "
        "an artifact."
    )


def render(template: str, values: dict) -> str:
    text = template
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value))
    leftovers = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", text)))
    if leftovers:
        raise ValueError(f"template left tokens: {', '.join(leftovers)}")
    return text


def relink(text: str, out_path: Path) -> str:
    """Rewrite repository-relative links for the location of the output file.

    The template lives in onboarding/; the generated reference usually lives in
    onboarding/outputs/ (or another directory). Resolve each link against the
    template directory and re-emit it relative to the output. If the output is
    outside the repository, emit a root-relative path instead of a machine path.
    """
    root = ROOT.resolve()
    template_dir = TEMPLATE.parent.resolve()
    out_dir = out_path.parent.resolve()
    inside = True
    try:
        out_dir.relative_to(root)
    except ValueError:
        inside = False

    def repl(match: re.Match) -> str:
        target = match.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#", "/")):
            return match.group(0)
        clean, _, fragment = target.partition("#")
        if not clean:
            return match.group(0)
        resolved = (template_dir / clean).resolve()
        try:
            resolved.relative_to(root)
        except ValueError:
            return match.group(0)
        if inside:
            new = os.path.relpath(resolved, out_dir)
        else:
            new = os.path.relpath(resolved, root)
        new = new.replace(os.sep, "/")
        if fragment:
            new += "#" + fragment
        return "](" + new + ")"

    return re.sub(r"\]\(([^)]+)\)", repl, text)


def build_values(a: dict, out_path: Path, args: argparse.Namespace, date: str) -> dict:
    slug = slugify(a["name"])
    level = {"light": "light (L0–L1)", "standard": "standard (L1–L2)", "high": "high (L2–L4)"}[a["rigor"]]
    values = {
        "NAME": a["name"],
        "SLUG": slug,
        "DATE": date,
        "MODE": "quick" if args.quick else ("answers" if args.answers else "full"),
        "VERSION": VERSION,
        "RESULT": a["result"],
        "TYPE": a["type"],
        "TYPE_PROOF": TYPE_PROOF[a["type"]][0],
        "STACK": a["stack"],
        "EXISTS": a["exists"],
        "APPROVER": a["approver"],
        "TEAM": a["team"],
        "RISK": a["risk"],
        "RIGOR": a["rigor"],
        "LEVEL": level,
        "TOOL": a["tool"],
        "STATUS_HOME": a["status_home"],
        "DEADLINE": a["deadline"],
        "PRIVACY": a["privacy"],
        "FIRST_DELIVERY": a["first_delivery"],
        "VERIFICATION": a["verification"],
        "OUT_OF_SCOPE": a["out_of_scope"],
        "FORM": build_form(a),
        "TREE": build_tree(a, slug),
        "ROLES": build_roles(a),
        "GATES": build_gates(a),
        "VERIFICATION_SECTION": build_verification_section(a),
        "RISK_SECTION": build_risk_section(a),
        "FIRST_SPRINT": build_first_sprint(a),
        "QUESTIONS": build_questions(a),
        "CHECKLIST": build_checklist(a),
        "READINGS": build_readings(),
        "NEXT_ACTS": build_next_acts(a),
        "SCAFFOLD_NOTE": build_scaffold_note(args),
    }
    return values


def write_project_scaffold(a: dict, path: Path) -> None:
    slug = slugify(a["name"])
    path.mkdir(parents=True, exist_ok=True)
    files = {
        "AGENTS.md": f"""# AGENTS.md — {a['name']}

## What this is
TODO: {a['result']}

## Where each fact lives
- Status: `.pace/` (frontmatter and folder). Never a status table.
- Product: `docs/product.md`
- Decisions: `docs/decisions/` — the folder is the status.
- Process: `docs/PROCESS.md`
- Evidence: the `05-implementation.md` of the current sprint.
- Handoff: `.pace/handovers/`

## What an agent may do
- Read the repository and propose artifacts.
- Implement only authorized tickets, inside the files the ticket names.
- Run the declared verification and record the command and observed result.

## What an agent may not do
- Write `human_check: done`, `status: done`, `state: delivered` or close an issue.
- Edit `.pace/`, accepted decisions, the decision log, `AGENTS.md` or `docs/product.md`.
- Invent a decision, a requirement, a path or a candidate.
- Commit, push or release.
- Switch runtime or toolchain when something is missing. Block and name what is missing.

## Evidence
`reading` is not `execution`. Every claim that something works carries the command and the observed result.

## Privacy
TODO: {PRIVACY[a['privacy']]}.

## State of the work
Run `python3 ../../tools/icm_status.py --root . status`.
""",
        "docs/PROCESS.md": f"""# PROCESS — {a['name']}

## Steps
| Step | Output | Gate | Who closes |
| --- | --- | --- | --- |
| 01-grilling | decisions, discards, open questions | the owner recognizes the decisions | TODO |
| 02-domain | ADRs + glossary | terms and consequences | TODO |
| 03-spec | criteria + target | scope and proof | TODO |
| 04-tickets | slices + owners + edges | granularity and blocks | TODO |
| 05-implementation | code + evidence | the real path was exercised | TODO |
| 06-review | verdicts + handling | accepts the handling | TODO |
| 07-handoff | passage without the conversation | resumable | TODO |

## Status
The enums and transitions are in `methodology/05-icm.md` §5.5. Only the owner closes a gate.

## Decisions
`docs/decisions/_proposed/` → `accepted/` or `_rejected/`; the folder is the status.

## Evidence
TODO: {a['verification']}

## Status home
{a['status_home']}. Do not mirror status in a second tracker.
""",
        "docs/product.md": f"# {a['name']} — product\n\n## Result\n{a['result']}\n\n## First slice\n{a['first_delivery']}\n\n## Non-goals\n- {a['out_of_scope']}\n",
        "docs/glossary.md": "# Glossary\n\n| Term | Definition | Not this |\n| --- | --- | --- |\n| TODO | TODO | TODO |\n",
        "docs/decisions/log.md": "# Decision log\n\n| Date | Id | Verdict | Note |\n| --- | --- | --- | --- |\n",
        f".pace/epics/e01-{slug}/README.md": f"""---
epic: e01-{slug}
title: TODO
state: proposed
---

# e01 — TODO

## Observable result
{a['result']}

## Proof of delivery
{a['verification']}

## Non-goals
- {a['out_of_scope']}

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-{slug} | {a['first_delivery']} | 01 and 02 approved |
""",
        f".pace/epics/e01-{slug}/01-grilling.md": """---
step: 01-grilling
epic: e01-{slug}
status: open
human_check: pending
---

# 01 — Grilling

## Context and sources
TODO

## Decisions
| # | Decision | Origin | Consequence |
| --- | --- | --- | --- |
| 1 | TODO | TODO | TODO |

## Discards
| # | What was discarded | Why |
| --- | --- | --- |
| 1 | TODO | TODO |

## Open questions
| # | Question | What would close it | Who decides |
| --- | --- | --- | --- |
| 1 | TODO | TODO | TODO |

## Non-goals
- TODO
""".replace("{slug}", slug),
        f".pace/epics/e01-{slug}/02-domain.md": """---
step: 02-domain
epic: e01-{slug}
status: open
human_check: pending
---

# 02 — Domain

## Decisions proposed
| Id | Title | Path | Status |
| --- | --- | --- | --- |
| D001 | TODO | `docs/decisions/_proposed/D001-{slug}.md` | proposed |

## Glossary
| Term | Definition | Not this |
| --- | --- | --- |
| TODO | TODO | TODO |

## Consequences
TODO
""".replace("{slug}", slug),
        f".pace/epics/e01-{slug}/sprints/s01-{slug}/CONTEXT.md": f"""---
sprint: s01-{slug}
title: TODO
epic: e01-{slug}
status: conditional
condition: 01-grilling and 02-domain approved
blocked_by: —
opened_on: —
closed_on: —
---

# s01 — TODO

## Outcome
{a['first_delivery']}

## Steps
| Step | Artifact | Gate | Status |
| --- | --- | --- | --- |
| 03-spec | `03-spec.md` | spec | open |
| 04-tickets | `04-tickets.md` | tickets | open |
| 05-implementation | `05-implementation.md` | implementation | open |
| 06-review | `06-review.md` | review | open |
| 07-handoff | `07-handoff.md` | handoff | open |
""",
    }
    step_names = ["03-spec", "04-tickets", "05-implementation", "06-review", "07-handoff"]
    for name in step_names:
        files[f".pace/epics/e01-{slug}/sprints/s01-{slug}/{name}.md"] = f"""---
step: {name}
sprint: s01-{slug}
status: open
human_check: pending
---

# {name}

TODO: fill this artifact from the template in `templates/`.
"""
    for relative, content in files.items():
        target = path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    for relative in ("docs/decisions/_proposed", "docs/decisions/accepted", "docs/decisions/_rejected",
                     ".pace/handovers", ".pace/agents"):
        (path / relative).mkdir(parents=True, exist_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a project-specific ICM reference and, optionally, a project skeleton.",
    )
    parser.add_argument("--quick", action="store_true", help="interactive quick mode (10 questions)")
    parser.add_argument("--answers", help="read answers from a JSON file")
    parser.add_argument("--out", help="output Markdown path")
    parser.add_argument("--scaffold", help="create a project skeleton at this path")
    parser.add_argument("--force", action="store_true", help="overwrite a non-empty scaffold")
    args = parser.parse_args(argv)

    try:
        if args.answers:
            answers = load_answers(args.answers)
            mode = "answers"
        else:
            if not sys.stdin.isatty():
                print("no answers: pass --answers or run interactively", file=sys.stderr)
                return 2
            answers = collect_interactive(args.quick)
            mode = "quick" if args.quick else "full"

        slug = slugify(answers["name"])
        out = Path(args.out).expanduser() if args.out else DEFAULT_OUT / f"reference-{slug}.md"
        out.parent.mkdir(parents=True, exist_ok=True)

        date = __import__("datetime").date.today().isoformat()
        values = build_values(answers, out, args, date)
        template = TEMPLATE.read_text(encoding="utf-8")
        rendered = relink(render(template, values), out)

        if args.scaffold:
            target = Path(args.scaffold).expanduser()
            if target.exists() and any(target.iterdir()) and not args.force:
                print(f"scaffold path is not empty: {target} (use --force)", file=sys.stderr)
                return 1
            write_project_scaffold(answers, target)
            values["SCAFFOLD_NOTE"] = build_scaffold_note(args)
            rendered = relink(render(template, values), out)

        out.write_text(rendered, encoding="utf-8")
        print(f"reference: {out}")
        if args.scaffold:
            print(f"scaffold:  {Path(args.scaffold).expanduser()}")
        return 0
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
