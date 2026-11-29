#!/usr/bin/env python3
"""Zen 3.0 PreToolUse hook: forces confirmation on destructive shell commands."""
import json
import re
import sys

DESTRUCTIVE_PATTERNS = [
    (
        r"\brm\s+(?:(?:-[a-zA-Z]*(?:r[a-zA-Z]*f|f[a-zA-Z]*r)[a-zA-Z]*)|(?:-[a-zA-Z]*r[a-zA-Z]*|--recursive)\s+(?:-[a-zA-Z]*f[a-zA-Z]*|--force)|(?:-[a-zA-Z]*f[a-zA-Z]*|--force)\s+(?:-[a-zA-Z]*r[a-zA-Z]*|--recursive))\s+(?:--\s+)?(/\*?|~(?:/\*?)?|\$HOME(?:/\*?)?|\*)(\s|$)",
        "Destructive recursive rm on root/home/wildcard",
    ),
    (r"\bgit\s+(?:-[Cc]\s+\S+\s+)*push\s+.*(?:(--force|-f)(\s|$)|\s\+\S+)", "Force git push"),
    (r"\bgit\s+(?:-[Cc]\s+\S+\s+)*reset\s+--hard\b", "Hard git reset"),
    (r"\bdocker\s+(system|volume)\s+prune\b", "Docker prune"),
    (r"\bdocker\s+volume\s+(rm|remove)\b", "Docker volume deletion"),
    (r"\bdocker\s+compose\s+down\s+.*(-v|--volumes)\b", "Docker compose volume deletion"),
    (r"\bmkfs(\.[a-zA-Z0-9_+-]+)?\b|\bdd\s+.*\b(if|of)=", "Raw disk write/format command"),
]


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    tool_call = payload.get("toolCall") if isinstance(payload, dict) else None
    args = tool_call.get("args") if isinstance(tool_call, dict) else None
    if not isinstance(args, dict):
        args = {}
    cmd = args.get("CommandLine", "") or ""

    for pat, label in DESTRUCTIVE_PATTERNS:
        if re.search(pat, cmd):
            print(json.dumps({
                "decision": "force_ask",
                "reason": f"Zen Destructive Guardrail ({label}): confirm before executing."
            }))
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
