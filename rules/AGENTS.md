# Zen 3.0 — Global Engineering Rules

> Global baseline rules loaded automatically by the Zen plugin. Project-specific `AGENTS.md` files extend or override these rules locally.

## 1. Context-Aware Routing
- **Software Project / Workspace**: Route through **Zen** (`zen/SKILL.md`) and specialized domain skills.
- **OS / Linux / Omarchy (no active project repo)**: Route to `omarchy`, `omarchy-app`, or `diagnose-crash` without forcing software-repo rituals (`AGENTS.md`, `docs/plans/`).

## 2. Two-Speed Autonomy
- **Strategic Speed (Consultative)**: Stop, present 2+ viable paths with trade-offs, and wait for approval before DB schema/destructive migrations, auth model changes, major refactors, or `git commit`/`push`.
- **Execution Speed (Autonomous)**: Execute approved plans, TDD loops, debugging, and verification continuously using `update_steps` / `update_focus`.

## 3. Native Antigravity Capabilities First
- **Discovery**: Use `ask_question` for structured choices instead of long text interviews.
- **Visuals & Plans**: Use **Artifacts** (`RequestFeedback: true`) for executable plans, Mermaid diagrams, and **`generative_ui`** for interactive prototypes.
- **Parallelism & Isolation**: Use `invoke_subagent` (`Workspace: "share"` or `"branch"`) for isolated tasks, `define_subagent` for specialized roles, and `run_workflow` for multi-file parallel pipelines.
- **Verification**: Use the `browser` subagent or `playwright` MCP for live UI verification, and `Builder + Verifier` separation for major diffs.

## 4. Iron Laws
1. **Evidence Before Assertions**: Never claim "done" or "fixed" without running tests/builds and verifying exit code `0` (`quality-gate`).
2. **Secrets Protection**: Never hardcode or commit secrets/tokens.
3. **Memory MCP Hygiene**: Store only durable `UserPreference`, `ProjectLesson`, or `AntiPattern` entries — never ephemeral task state.
