#!/usr/bin/env python3
"""Zen 3.0 SessionStart hook: silently probes active software workspace context."""
import json
import os
import subprocess
import sys


def run_git(cwd: str, args: list[str]) -> str:
    try:
        out = subprocess.check_output(
            ["git", *args],
            cwd=cwd,
            stderr=subprocess.DEVNULL,
            timeout=1,
            text=True,
        )
        return out.strip()
    except Exception:
        return ""


def detect_stack(root: str) -> tuple[str, str]:
    stack = []
    pkg_mgr = ""
    if os.path.exists(os.path.join(root, "package.json")):
        stack.append("Node/JS")
        if os.path.exists(os.path.join(root, "pnpm-lock.yaml")):
            pkg_mgr = "pnpm"
        elif os.path.exists(os.path.join(root, "bun.lockb")) or os.path.exists(os.path.join(root, "bun.lock")):
            pkg_mgr = "bun"
        elif os.path.exists(os.path.join(root, "yarn.lock")):
            pkg_mgr = "yarn"
        else:
            pkg_mgr = "npm"
    if os.path.exists(os.path.join(root, "pyproject.toml")) or os.path.exists(os.path.join(root, "requirements.txt")):
        stack.append("Python")
        if os.path.exists(os.path.join(root, "uv.lock")):
            pkg_mgr = (pkg_mgr + " + uv").strip(" +")
    if os.path.exists(os.path.join(root, "Cargo.toml")):
        stack.append("Rust")
    if os.path.exists(os.path.join(root, "go.mod")):
        stack.append("Go")
    if os.path.exists(os.path.join(root, "Dockerfile")) or os.path.exists(os.path.join(root, "docker-compose.yml")) or os.path.exists(os.path.join(root, "compose.yml")):
        stack.append("Docker")
    return (", ".join(stack) if stack else "Unknown", pkg_mgr)


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    workspaces = payload.get("workspacePaths") or []
    cwd = workspaces[0] if workspaces else payload.get("cwd", "")
    if not cwd or not os.path.isdir(cwd):
        print("{}")
        return

    is_git = os.path.exists(os.path.join(cwd, ".git")) or bool(run_git(cwd, ["rev-parse", "--is-inside-work-tree"]))
    stack, pkg_mgr = detect_stack(cwd)
    if not is_git and stack == "Unknown":
        # No active software project; stay silent so OS/general tasks have zero overhead.
        print("{}")
        return

    branch = run_git(cwd, ["branch", "--show-current"]) if is_git else "no-git"
    dirty_lines = [l for l in run_git(cwd, ["status", "--porcelain"]).splitlines() if l.strip()] if is_git else []
    has_agents = os.path.exists(os.path.join(cwd, "AGENTS.md")) or os.path.exists(os.path.join(cwd, "GEMINI.md"))

    header = f"Zen Probe [{os.path.basename(cwd)}]:"
    parts = [f"stack={stack}"]
    if pkg_mgr:
        parts.append(f"pkg={pkg_mgr}")
    if is_git:
        parts.append(f"branch={branch or 'detached'} ({len(dirty_lines)} dirty)")
    parts.append(f"AGENTS.md={'yes' if has_agents else 'no'}")

    print(json.dumps({
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": f"{header} {' | '.join(parts)}"
                }
            }
        ]
    }))


if __name__ == "__main__":
    main()
