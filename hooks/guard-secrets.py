#!/usr/bin/env python3
"""Zen 3.0 PreToolUse hook: asks confirmation before writing/editing sensitive files."""
import json
import os
import re
import sys

SENSITIVE_PATTERNS = [
    r"(^|/)\.env(\.|$)",
    r"(^|/)\.git/",
    r"(^|/)\.ssh/",
    r"(^|/)\.aws/credentials$",
    r"(^|/)\.npmrc$",
    r"\.(pem|key|p12|pfx)$",
    r"(^|/)id_(rsa|dsa|ed25519|ecdsa)$",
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
    path = args.get("Path", "") or args.get("path", "") or ""
    base = os.path.basename(path).lower()

    # Allow safe template files like .env.example or .env.sample
    if base in {".env.example", ".env.sample", ".env.template"}:
        print(json.dumps({"decision": "allow"}))
        return

    for pat in SENSITIVE_PATTERNS:
        if re.search(pat, path, re.IGNORECASE):
            print(json.dumps({
                "decision": "ask",
                "reason": f"Zen Safety Guard: modifying sensitive file '{path}' requires explicit confirmation."
            }))
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
