# onboarding — from zero to a mounted project

This kit is the entry point for someone who has the repository and needs to **understand the method, answer the
essential questions about their own project, and assemble what makes sense**. It is not a replacement for the
grammar; it translates, orders and applies it.

## What you walk away with

| Output | Where | What it is |
| --- | --- | --- |
| A personalized reference | `onboarding/outputs/reference-<slug>.md` | a working document with the shape, tree, gates, roles, risks, questions and first sprint for your case |
| An optional skeleton | the path you pass to `--scaffold` | `AGENTS.md`, `docs/PROCESS.md`, `.pace/`, the first cards, with `TODO` where a decision is yours |
| The vocabulary | this kit | enough to operate without reading 500 pages first |

## The sequence

1. **Read** [`02-guide.md`](02-guide.md) §1–§5 (15 min). It is enough to understand the tree, the steps, the
   gate and the evidence rule.
2. **Answer** the questionnaire. Interactive:
   ```sh
   python3 onboarding/generate_reference.py --quick
   ```
   Or fill [`01-questionnaire.md`](01-questionnaire.md) and pass a JSON with `--answers`.
3. **Read and edit** the generated reference. It is a draft; you are the owner of the decisions.
4. **Assemble** following [`03-assembly.md`](03-assembly.md). Use `--scaffold` if you want the files created,
   then review each one.
5. **Conduct** the first grilling with [`04-first-questions.md`](04-first-questions.md).
6. **Record** what you decided. The next reader must be able to continue without you.

## Files

| File | What it answers |
| --- | --- |
| [`01-questionnaire.md`](01-questionnaire.md) | which project facts matter, and why; Markdown + JSON |
| [`02-guide.md`](02-guide.md) | what ICM is, where it came from, how each part works, what is optional |
| [`03-assembly.md`](03-assembly.md) | how to turn answers into a tree, contracts, gates and a first sprint |
| [`04-first-questions.md`](04-first-questions.md) | the question bank and the 45–90 minute script |
| [`05-reference-template.md`](05-reference-template.md) | the template filled by the generator |
| [`generate_reference.py`](generate_reference.py) | the generator (Python 3.10+, standard library only) |
| [`test_kit.py`](test_kit.py) | the test suite: generator, two modes, scaffold and refusal |
| [`examples/`](examples/) | a complete Beacon case, so you see the output before answering |
| [`outputs/`](outputs/) | where generated references go by default |

## The generator

```sh
# quick, interactive (10 questions)
python3 onboarding/generate_reference.py --quick

# full, interactive (16 questions)
python3 onboarding/generate_reference.py

# non-interactive, from JSON
python3 onboarding/generate_reference.py --answers onboarding/examples/answers-example.json

# choose the output
python3 onboarding/generate_reference.py --answers answers.json --out /tmp/reference.md

# create the scaffold too (refuses a non-empty directory without --force)
python3 onboarding/generate_reference.py --answers answers.json --scaffold ./my-project
```

The generator:

- validates the choices (type, rigor, risk, tool, status home, privacy);
- computes the recommended shape and rigor level;
- chooses the minimum roles and the steps that may be `not-applicable`;
- builds the questions and risks for your profile;
- renders relative links to the repository from the output file;
- refuses to overwrite a non-empty scaffold without `--force`;
- refuses to write a reference that still contains a `{{TOKEN}}`.

It does **not** call a model, access the network, install dependencies or choose your result.

It accepts the legacy Portuguese keys and values (`nome`, `resumo`, `tipo`, `existente`, `aprovador`, `risco`,
`rigor`, `ferramenta`, `primeira_entrega`, `verificacao`, `prazo`, `privacidade`, `equipe`, `fora_escopo`) and
normalizes them to the English schema. The documentation is English; the answers may be in either language.

## What is canonical, and what is adaptation

| Layer | Where | Authority |
| --- | --- | --- |
| The grammar | [`../methodology/05-icm.md`](../methodology/05-icm.md) | normative |
| The seven steps | [`../docs/05-process.md`](../docs/05-process.md) | normative |
| The general method | [`../methodology/icm/`](../methodology/icm/README.md) | reference; this variant is stricter |
| The recipe | [`../docs/08-recipe.md`](../docs/08-recipe.md) | practical reference |
| This kit | `onboarding/` | **adaptation for onboarding**; the grammar wins on conflict |
| The generated reference | `onboarding/outputs/` | a working document; not a gate |

Two conscious adaptations:

1. **Light level.** The full method has seven steps. For small projects, the kit allows `02`, `04` and `06` to
   be `not-applicable` with a reason. The files stay; the work does not disappear.
2. **One status home.** The kit accepts `.pace/` or tracker issues. It does not accept both. A second tracker is
   a second source of truth.

## Testing the kit

```sh
python3 onboarding/test_kit.py
```

The suite runs in a temporary directory and covers: reference without tokens, expected sections, scaffold
`.pace/`, the `--force` refusal, the expected sections, and the legacy answers compatibility.

## Language

English. Method terms (`epic`, `sprint`, `step`, `gate`, `receipt`, `handoff`, `grilling`, `domain`, `spec`,
`tickets`) stay in English because they are file names and frontmatter fields. Do not translate an id or a field.

## Before publishing a change

- [ ] Every relative link resolves from the file.
- [ ] `python3 onboarding/test_kit.py` passes.
- [ ] `python3 onboarding/generate_reference.py --answers onboarding/examples/answers-example.json --out /tmp/x.md`
      leaves no `{{TOKEN}}`.
- [ ] The example reference was generated by the script, not written by hand.
- [ ] No private project name, path or credential appears.
- [ ] The generated reference uses relative links, not machine paths.

## Next

Open [`02-guide.md`](02-guide.md) or run `python3 onboarding/generate_reference.py --quick`.
