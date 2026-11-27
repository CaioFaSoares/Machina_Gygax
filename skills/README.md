# skills — original capabilities for this method

These are not a scraped library. They are small skills written for the work this repository documents.
Each one is a directory with a `SKILL.md` at the root; the frontmatter says when to use it, and the body says
what to do and what not to do.

| Skill | Use when |
| --- | --- |
| [`icm-conduct/`](icm-conduct/SKILL.md) | you need to know where the work is and what the next authorized act is |
| [`evidence-review/`](evidence-review/SKILL.md) | you are reviewing an artifact against criteria and need a verdict with evidence |
| [`omp-session-forensics/`](omp-session-forensics/SKILL.md) | you need to reconstruct what happened in a harness session, including tools, cost and failures |
| [`dispatch-brief/`](dispatch-brief/SKILL.md) | you are dispatching a subagent and need a brief that cannot be misread |
| [`coolify-https-gateway`](../development/deploy/caddy-gateway/SKILL.md) | a Coolify service must be reached over HTTPS but only a range of ports is open |

## Rules for adding a skill

- The description says **when to use it**, not what it is.
- The body names the files it reads and the output it produces.
- Long reference material goes in `references/` and is loaded on demand.
- A skill that can pass a gate is a defect. Skills prepare; the owner decides.
- A skill that copies a process document is a second home. Point to the path.
- No secret, credential, absolute path from a contributor's machine or private project name.
