"""Extract the 2026-11-29 SupportOps demo journey from a Codex session log, with secrets redacted.

Usage: python -I extract.py <session.jsonl>

Keeps only records dated 2026-11-29 that are owner messages, assistant messages about the demo, or command executions
that probed the demo status, the service health endpoints, the Playwright run, or its `.last-run.json`. Every
password value and `*PASSWORD=` assignment is replaced with `<redacted>`.
"""

from __future__ import annotations

import json
import re
import sys

DAY = "2026-11-29"
COMMAND = re.compile(r"Invoke-WebRequest|Invoke-RestMethod|playwright test|Get-Content test-results", re.I)
ASSISTANT = re.compile(r"Turnstile|stack|Playwright|E2E", re.I)


def redact(text: str) -> str:
    text = re.sub(r'("password"\s*:\s*")[^"]*(")', r"\1<redacted>\2", text)
    text = re.sub(r"(PASSWORD\s*=\s*)[^;\n]*", r"\1<redacted>", text)
    return text


def texts(content: list) -> str:
    return " ".join(part.get("text", "") for part in content if isinstance(part, dict))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1]
    for line in open(path, encoding="utf-8"):
        record = json.loads(line)
        stamp = record.get("timestamp") or ""
        if not stamp.startswith(DAY):
            continue
        payload = record.get("payload") or {}
        if not isinstance(payload, dict):
            continue
        if payload.get("type") == "message" and payload.get("role") in ("user", "assistant"):
            body = texts(payload.get("content", []))
            if body.startswith("<") or (payload["role"] == "assistant" and not ASSISTANT.search(body)):
                continue
            print(f"[{stamp}] {payload['role'].upper()}: {redact(body)}\n")
            continue
        item = payload.get("item")
        if not isinstance(item, dict) or item.get("type") != "CommandExecution":
            continue
        command = " ".join(item.get("command") or [])
        if not COMMAND.search(command) or item.get("exit_code") == -1:
            continue
        output = str(item.get("aggregated_output") or "")
        print(f"[{stamp}] COMMAND (exit {item.get('exit_code')}, cwd {item.get('cwd')}):\n{redact(command)}\nOUTPUT:\n{redact(output)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
