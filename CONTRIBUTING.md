# Contributing

Machina Gygax is a public knowledge repository. Its job is to make a way of working legible to someone
who has never seen the practice it came from. That constraint decides most of the rules below.

## The one hard rule

**No private context.** Do not add names, paths, tickets, screenshots, receipts, model identifiers or
anecdotes that only make sense inside a private project. Examples must be synthetic and self-contained.
If a sentence needs a private conversation to be understood, rewrite it.

The repository documents a method and a harness. It does not document a company, a client or a product
roadmap.

## Language

English, always. This includes headings, tables, comments, commit messages, issue bodies, example data
and generated files. Identifiers and API names keep their original spelling.

Quoted output and log lines stay verbatim; translate nothing inside a quote.

## Evidence tags

Claims about how the method behaves carry one of these tags:

| Tag | Meaning |
| --- | --- |
| `[doc] path` | the rule or design is written at that path in this repository |
| `[code] path` | the rule is implemented at that path in this repository |
| `[run] what` | the behavior was observed by executing something; name the command or artifact |
| `[INFERENCE]` | the author's reading, not stated by a source |

Keep **what is written** separate from **what was executed**. "The script exists" is not "the script
ran". A document that only lists invariants hides the failure modes.

## Markdown conventions

- One `#` heading per file; `##` for sections.
- Tables for comparisons, lists for procedures.
- Fenced code blocks always carry a language (`sh`, `python`, `yaml`, `json`, `text`, `mermaid`).
- Relative links only. A link must resolve from the file that contains it.
- No absolute paths from a contributor's machine.
- No emojis in prose. The README icon is the only exception.
- Do not copy a paragraph between documents. Point to the path; one fact, one home.
- Avoid marketing adjectives. State the mechanism, the trade-off and the evidence.

## Directory ownership

| Directory | Holds |
| --- | --- |
| `docs/` | the system, process, lessons and recipe, in the order a reader needs them |
| `methodology/` | the ICM grammar, the gate layer, the interaction model and research |
| `omp/` | how the omp harness works, how to configure it and how to program against it |
| `onboarding/` | the questionnaire, guide, assembly steps and the reference generator |
| `tools/` | small Python programs that read, run or validate the system |
| `examples/` | synthetic projects that apply the method end to end |
| `templates/` | blank artifacts: `AGENTS.md`, `PROCESS.md`, role cards, gate declarations |
| `research/` | comparative notes about other systems, each with a tension |
| `skills/` | original agent skills for this method, not a scraped library |
| `learning/` | the guided path and exercises used by `tools/omp_learn.py` |
| `development/` | generic, reusable development kits, such as `deploy/` |

Every directory has a `README.md` that routes; it does not store the content.

## Python conventions

- Python 3.10+ and the standard library only. No third-party dependency in `tools/`.
- Every tool has `--help`, a `--json` mode where the output is data, and a non-zero exit on failure.
- Tools never write outside the path the user names. A tool that writes receipts must say so.
- Tests live in `tools/tests/` and use `unittest`; they must not call a model, the network or `$HOME`.
- Run `python3 -m unittest discover -s tools/tests -v` before opening a pull request.
- A tool that calls `omp` must work with a fake `omp` executable on `PATH` in tests.

## Adding an example

An example is a **complete, internally consistent project tree**, not a snippet. It must have:

1. a one-paragraph problem statement and an observable result;
2. `AGENTS.md` and `docs/PROCESS.md`;
3. a `.pace/` tree with one epic and one sprint;
4. decisions, a spec with numbered criteria, tickets and an implementation record with commands;
5. a runnable verification when the example contains code;
6. a `README.md` that says which rigor level it demonstrates and what is intentionally missing.

Mark every example as synthetic in its first paragraph. Do not imply that it is a real client delivery.

## Before publishing

- [ ] No private project name, path, ticket or credential. Search the diff before publishing.
- [ ] Every relative link resolves.
- [ ] `python3 -m unittest discover -s tools/tests -v` passes.
- [ ] `python3 onboarding/test_kit.py` passes.
- [ ] The onboarding generator leaves no `{{TOKEN}}` in its output.
- [ ] New claims carry an evidence tag; new examples have a verification command.
- [ ] No secret, token, credential or personal datum.
