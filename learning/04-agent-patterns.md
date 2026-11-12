# 04 — Agent patterns

## Objective
Write one role contract and one dispatch brief. The role is a contract, not a persona; the brief carries only
what is specific to the slice.

## Read
- [`../docs/04-agents.md`](../docs/04-agents.md) §4.2–4.5.
- [`../omp/03-agents.md`](../omp/03-agents.md) §3.2–3.5.
- [`../templates/agent-role.md`](../templates/agent-role.md).

## Do
1. Create `.pace/agents/42-implementation-backend.md`:
   - frontmatter: `name`, `description`, `tools`, `spawns: []`, `blocking: true`;
   - sections: Position, Owns, Do, Do not, Evidence, Return format.
2. Create `.pace/agents/01-reviewer.md` with a read-only tool list (`read`, `grep`, `glob`) and a verdict
   format (`agree|challenge|block`).
3. Run:
   ```sh
   python3 tools/omp_agents.py --root my-project list
   python3 tools/omp_agents.py --root my-project check
   python3 tools/omp_agents.py --root my-project brief 42-implementation-backend
   ```
4. Write a dispatch brief for one ticket. It must have five sections: Role, Owns, Criterion, Evidence
   required, Cannot.
5. Add a concrete model to the implementer role, run `check`, then remove it and use a config alias instead.

## Verify
`check` is clean after the fix. `brief` prints the owned paths, the prohibitions and the return format. The
brief names at least one file and one command.

## Reflect
- Which prohibition was hardest to write? Why?
- Does the role have fewer instructions than prohibitions? If not, what is missing?
- Could a reviewer with this tool list accidentally edit? Good.

## Check yourself
1. Why is a model in a role frontmatter a portability defect?
2. What is the difference between `tools` and `spawns`?
3. Why must the dispatch brief not repeat the whole spec?

## Done when
Two role files exist, `check` is clean, the brief has the five sections, and the reviewer is read-only.

## Go deeper
Add a `00-lead` coordinator with `spawns` for the reviewer and the implementer. Explain why it owns no product
files.
