# 05 — Headless omp

## Objective
Run one prompt through the harness without the TUI, capture the event stream, and read the tool calls and the
cost. You are learning to treat a run as evidence, not as a chat.

## Read
- [`../omp/05-programming.md`](../omp/05-programming.md) §5.1–5.2.
- [`../omp/06-recipes.md`](../omp/06-recipes.md) §6.1 and §6.5.
- [`../tools/README.md`](../tools/README.md) `omp_run.py` and `omp_session.py`.

## Do
1. Dry-run first, so you see the command without spending a token:
   ```sh
   python3 tools/omp_run.py --dry-run --cwd my-project "List the Markdown files under docs/ and summarize each in one line."
   ```
2. Run it with a tight budget:
   ```sh
   python3 tools/omp_run.py --cwd my-project --max-time 120 --max-cost 0.05 \
     --out /tmp/omp-run.json \
     "List the Markdown files under docs/ and summarize each in one line."
   ```
3. Read `/tmp/omp-run.json`. Identify:
   - the final assistant text;
   - the tool calls (name and arguments);
   - the usage and cost;
   - the exit code.
4. Open the session with:
   ```sh
   python3 tools/omp_session.py last --cwd my-project --messages 10
   ```
5. Compare the tool calls in the receipt with the tool calls in the session. They must agree.

## Verify
The receipt exists, the final text answers the prompt, and at least one `read` or `grep` call is recorded. The
cost is at or below the cap. The session `show` reports the same model and a comparable token count.

## Reflect
- Did the model read the files you expected, or did it guess?
- Which part of the answer is a reading, and which part is an execution?
- What would you change in the prompt to make the evidence stronger?

## Check yourself
1. What is the difference between `--max-time` and `--timeout` in `omp_run.py`?
2. Why does `--mode json` emit `message_update` events as well as `message_end`?
3. What does exit code `3` mean?

## Done when
You have a receipt with a final text, at least one tool call, a usage record and an exit code, and you can
point to the session entry that proves the tool ran.

## Go deeper
Run the same prompt with two model roles and compare the tool-call count and cost. Do not compare the prose
quality; compare the evidence.
