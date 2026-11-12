# 5. Programming with the harness

omp has four programmatic surfaces. They are different levels of control, not different agents.

| Surface | Invocation | Lifetime | Use it for |
| --- | --- | --- | --- |
| **Print / text** | `omp -p "…"` | one run | a prompt whose answer you want as text |
| **Print / JSON** | `omp -p --mode json "…"` | one run | a prompt whose events, tools and cost you want |
| **RPC** | `omp --mode rpc` | persistent process | a host that drives many turns, aborts, model changes |
| **ACP** | `omp acp` | persistent process | an editor/client that speaks Agent Client Protocol |

This file shows the primitives. The repository's `tools/` directory contains working wrappers; use them when
you do not need custom behavior.

## 5.1 Print mode

```sh
omp -p "List the Markdown files under docs/"
```

- Reads stdin to EOF when stdin is not a TTY.
- Writes the **last assistant response** to stdout.
- Writes a `Working...` indicator to stderr.
- Exits `0` on a completed turn, non-zero on a terminal failure.
- `--print-thoughts` includes thinking blocks in the text output.

Print mode is single-shot: when it exits, it disposes the session and cancels background jobs. Use
`--wait-async` if the prompt starts a background job whose result should start another turn. Bound the run
with `--max-time`.

## 5.2 JSON event stream

`--mode json` emits one JSON object per line. The stream starts with a `session` header and ends with
`agent_end`. A real minimal run (version 18.18.9) looks like this, abridged:

```jsonl
{"type":"session","version":3,"id":"01a1cd50-...","timestamp":"2026-11-12T01:12:42.936Z","cwd":"/tmp"}
{"type":"agent_start"}
{"type":"turn_start"}
{"type":"message_start","message":{"role":"user","content":[{"type":"text","text":"Reply with exactly: OK"}]}}
{"type":"message_end","message":{"role":"user","content":[{"type":"text","text":"Reply with exactly: OK"}]}}
{"type":"message_start","message":{"role":"assistant","content":[{"type":"text","text":"OK"}],"provider":"opencode-go","model":"deepseek-v4.1-flash"}}
{"type":"message_update","assistantMessageEvent":{"type":"text_delta","contentIndex":0,"delta":"OK"}}
{"type":"message_end","message":{"role":"assistant","content":[{"type":"text","text":"OK"}],"usage":{"input":24490,"output":2,"totalTokens":24492,"cost":{"total":0.0036747}},"stopReason":"stop"}}
{"type":"turn_end","message":{...},"toolResults":[]}
{"type":"agent_end","messages":[...],"isTerminal":true,"yielded":true}
```

Rules for a parser:

- **Use `message_end` for completed messages.** `message_update` is incremental and may omit a full snapshot.
- **Use `agent_end.messages` as a convenience, not as the only transcript.** Oversized events can be compacted;
  the streamed messages are authoritative.
- **Tool calls are in the assistant `content`** as `{type:"toolCall", ...}` blocks; their results arrive as
  `toolResult` messages and, during the run, as tool execution events.
- **The stream may include non-message events** (`advisor_cost_changed`, `notice`, `rpc_chunk` only in RPC
  v2). Ignore unknown `type` values rather than failing.
- **A terminal failure exits non-zero**, even in JSON mode. Check the process exit code as well as the last
  event.

### A Python parser (stdlib)

```python
import json
import subprocess
from pathlib import Path


def run_omp(prompt: str, cwd: str = ".", timeout: int = 300, max_cost: float | None = None):
    cmd = ["omp", "-p", "--mode", "json", "--no-title", "--max-time", str(timeout)]
    if max_cost is not None:
        cmd += ["--max-cost", str(max_cost)]
    cmd.append(prompt)

    proc = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, timeout=timeout + 30)
    events = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue

    messages = [
        e["message"] for e in events
        if e.get("type") == "message_end" and e.get("message", {}).get("role") == "assistant"
    ]
    final_text = ""
    if messages:
        final_text = "".join(
            block.get("text", "")
            for block in messages[-1].get("content", [])
            if block.get("type") == "text"
        )

    usage = messages[-1].get("usage", {}) if messages else {}
    return {
        "exit_code": proc.returncode,
        "text": final_text,
        "usage": usage,
        "events": events,
        "stderr": proc.stderr,
    }
```

The function returns the process exit code and the final assistant text. It does not treat the text as proof;
it is a reading. For proof, inspect the tool result events.

### A tool-call summary

```python
def tool_calls(events):
    calls = []
    for event in events:
        if event.get("type") == "message_end":
            message = event.get("message", {})
            if message.get("role") == "assistant":
                for block in message.get("content", []):
                    if block.get("type") == "toolCall":
                        calls.append({"name": block.get("name"), "args": block.get("arguments")})
    return calls
```

Tool result messages have role `toolResult` and carry `toolName` / `toolCallId`. A useful evidence extractor
pairs them by id and records the command and the output tail.

## 5.3 RPC

RPC is a newline-delimited JSON protocol over stdio. It is **not** JSON-RPC 2.0.

Start it:

```sh
omp --mode rpc --no-ui
```

The first frame is a `ready` frame:

```json
{"type":"ready","protocolVersion":1,"supportedProtocolVersions":[1,2],"maxFrameBytes":1048576,"maxReassembledFrameBytes":67108864,"supportsBashExcludeFromContext":true}
```

A client can negotiate v2, which adds lossless chunking for oversized frames:

```json
{"id":"protocol-1","type":"negotiate_protocol","protocolVersion":2}
```

Then send a prompt:

```json
{"id":"p1","type":"prompt","message":"List the files under docs/ and summarize each."}
```

The response acknowledges admission; the work continues as events. A `prompt_result` frame with the same `id`
finishes the prompt. Other useful commands:

| Command | Effect |
| --- | --- |
| `get_state` | model, thinking level, session file, queue, context usage, todos |
| `get_messages` / `get_messages_page` | the transcript |
| `abort` | stop the run |
| `steer` | add a message while the run is active |
| `follow_up` | add a message after the current turn |
| `new_session` / `switch_session` / `fork` | session transitions |
| `set_model` / `cycle_model` | change the model |
| `set_thinking_level` | change effort |
| `compact` | compact the context |
| `get_subagents`, `steer_subagent`, `cancel_subagent` | subagent control |
| `bash` | run a shell command in the session |
| `export_html` | export the session |

A minimal Python RPC client:

```python
import json
import subprocess


class OmpRpc:
    def __init__(self, cwd="."):
        self.proc = subprocess.Popen(
            ["omp", "--mode", "rpc", "--no-ui"],
            cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, bufsize=1,
        )
        self.next_id = 0
        self._wait_for("ready")

    def _send(self, payload):
        self.proc.stdin.write(json.dumps(payload) + "\n")
        self.proc.stdin.flush()

    def _read(self):
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("omp RPC closed stdout")
        return json.loads(line)

    def _wait_for(self, frame_type):
        while True:
            frame = self._read()
            if frame.get("type") == frame_type:
                return frame

    def prompt(self, message, wait=True):
        self.next_id += 1
        request_id = f"p{self.next_id}"
        self._send({"id": request_id, "type": "prompt", "message": message})
        if not wait:
            return request_id
        while True:
            frame = self._read()
            if frame.get("type") == "prompt_result" and frame.get("id") == request_id:
                return frame
            # handle other events here

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(timeout=10)
```

Real clients must handle `rpc_chunk` (v2), `extension_ui_request`, `host_tool_call`, `host_uri_request`,
`notice` and subagent frames. Use the bundled SDK if you can; the protocol is documented in
`omp read omp://rpc.md`.

## 5.4 ACP

ACP is the Agent Client Protocol. `omp acp` runs omp as an ACP server over stdio; `--mode acp` is equivalent.
Use it when an editor or a host already speaks ACP. The method's contract is the same: the host sees tool
calls and results, and the owner still decides.

## 5.5 Session JSONL

The session file is a tree, not a flat transcript. Current files begin with a 256-byte title slot, then a
`session` header, then entries. A robust reader:

```python
import json
from pathlib import Path


def read_session(path):
    header = None
    entries = []
    with Path(path).open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if obj.get("type") == "session" and header is None:
                header = obj
            else:
                entries.append(obj)
    return header, entries


def assistant_texts(entries):
    out = []
    for entry in entries:
        if entry.get("type") != "message":
            continue
        message = entry.get("message", {})
        if message.get("role") != "assistant":
            continue
        text = "".join(
            block.get("text", "")
            for block in message.get("content", [])
            if block.get("type") == "text"
        )
        if text:
            out.append(text)
    return out
```

The title slot is not a logical entry; the loop above simply skips a line that is not valid JSON. A stricter
reader handles the fixed-width slot explicitly.

Useful session facts:

- `message.role` is camelCase in the persisted file (`toolResult`, not `tool_result`).
- `usage.cost.total` is the recorded cost when the provider reports it.
- `model_change` entries record model transitions.
- `compaction` entries mark a summary boundary; a reader that wants the full history must handle it.
- A session can be moved to a sibling file when another live process owns it. The header records
  `previousSessionFiles`.

## 5.6 Config overlays for reproducible runs

```sh
omp --config ci.yml -p --mode json "Run the verification and report the result."
```

```yaml
# ci.yml
modelRoles:
  default: opencode-go/deepseek-v4.1-flash:low
tools:
  approvalMode: write
```

An overlay is strict: a missing or malformed file fails the run. It is the right way to make a CI run
reproducible without editing the user config. Do not put credentials in it.

## 5.7 Exit codes and failure handling

| Exit | Meaning |
| --- | --- |
| `0` | the run completed |
| `1` | a terminal failure (provider, tool, session) |
| `3` | `--max-cost` stopped the run; no answer is printed |

A JSON stream can end with an error event and still exit `0`? Do not assume. Check both the exit code and the
last event. A `blocked` or `toolResult.isError` in the stream is a failure of the work even when the process
completed.

## 5.8 Idempotency and receipts

If you wrap omp in a script:

- give every run an id;
- save the command, the cwd, the config overlay, the model and the exit code;
- save the final message and the tool calls;
- hash the inputs you care about, not the whole repository;
- never overwrite a previous record; append a new one.

That is the same receipt discipline the method uses for gates, applied to the harness call.

## 5.9 A minimal batch pattern

```python
from concurrent.futures import ThreadPoolExecutor

prompts = ["Summarize docs/01-system.md", "Summarize docs/05-process.md"]

with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(lambda p: run_omp(p, cwd="."), prompts))

for prompt, result in zip(prompts, results):
    print(prompt, result["exit_code"], result["text"][:120])
```

Parallel runs are independent sessions. They do not share context, and they do not coordinate. If the work
needs one writer per file, do not parallelize it without a dispatch plan.

## What this does not cover

The full RPC frame catalog, the ACP schema and the SDK. Read `omp read omp://rpc.md`,
`omp read omp://session.md` and `omp read omp://sdk.md`. The next file,
[`06-recipes.md`](06-recipes.md), turns these primitives into concrete recipes.
