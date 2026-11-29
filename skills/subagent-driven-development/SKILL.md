---
name: subagent-driven-development
description: Use when executing implementation plans with multiple independent tasks or modules in parallel or isolated subagent contexts.
---

# Subagent-Driven Development (Antigravity-Native)

Execute multi-task plans by dispatching focused **Builder** subagents with isolated workspaces and verifying their output with an independent **Verifier** subagent before integration.

> **Core Principle:** Fresh context per task + `Workspace: "share"`/`"branch"` isolation + independent Builder/Verifier review = high throughput without context pollution.

---

## 1. Choose the Right Execution Primitive

| Workload | Native Tool | Why |
| :--- | :--- | :--- |
| 1-3 independent tasks / modules | `define_subagent` + `invoke_subagent` | Clean per-task context with isolated workspace (`Workspace: "share"` or `"branch"`). |
| 4+ independent files, audits, or staged pipelines | `run_workflow` (read `run-workflow` skill) | Deterministic Python orchestration (`parallel`, `pipeline`, `phase`) without chat bloat. |
| User explicitly invokes `/swarm` or `/teamwork` | `swarm` | Shared board coordination with live UI overview. |
| Tightly coupled single-file edits | Execute inline (no subagent) | Avoids merge/coordination overhead on coupled steps. |

---

## 2. Execution Loop (Continuous)

Track the overall plan in the UI with `update_steps` and `update_focus`. Do not pause between tasks for trivial check-ins; stop only for destructive actions, security-sensitive decisions, or unresolvable spec conflicts.

### Step A: Prepare Workspace & Brief
1. If running parallel writers, pass `Workspace: "share"` (lightweight shared-repo working copy) or `Workspace: "branch"` (isolated clone) to `invoke_subagent`.
2. Give each subagent a self-contained prompt (never assume it sees parent chat history):
   - Exact goal, target file paths, and constraints.
   - Required TDD / verification command (`test` + `lint` + `build`).
   - Use `./implementer-prompt.md` as a reference template when needed.

### Step B: Builder Execution
- The subagent implements with TDD (`test-driven-development`), runs its local tests, and reports modified files + exact command outputs.
- Do not poll subagents in a loop; wait reactively for completion messages.

### Step C: Independent Verifier (Builder + Verifier)
- Never rely solely on the implementer's self-report for major changes.
- Dispatch a read-only verifier (`research` or a dedicated reviewer subagent using `./task-reviewer-prompt.md` / `../quality-gate/references/code-reviewer.md`) to check:
  1. Spec compliance (did it build what was asked, no missing edge cases?).
  2. Code quality & OWASP security.
- If findings exist, resume the implementer with `send_message` to fix, then run a scoped re-review (`./re-review-prompt.md`). Max 3 fix rounds before escalating/ruling.

### Step D: Integrate & Final Gate
1. Merge/apply verified changes into the main workspace.
2. Run **`quality-gate`** on the integrated result (full test suite + build + `../quality-gate/scripts/diff-hygiene.sh`).
3. Mark all steps `done` via `update_steps` and present verified results.

---

## 3. Recommended Project Agent Roster (On-Demand)

Spawn only the roles the task needs via `define_subagent` + `invoke_subagent` (`Workspace: "share"` for parallel writers) or `/swarm`:

| Role | Focus | Primary Skills |
| :--- | :--- | :--- |
| `frontend-engineer` | UI components, state, styling, client perf | `frontend-design`, `vercel-react-best-practices` |
| `backend-engineer` | APIs, business logic, error handling | `clean-architecture`, `resilient-error-handling` |
| `db-architect` | Schemas, indexes, RLS, zero-downtime migrations | `supabase-postgres-best-practices`, `database-migrations-safety` |
| `qa-verifier` | E2E tests, regression checks, spec compliance | `test-driven-development`, `webapp-testing` |
| `security-reviewer` | Read-only diff audit, OWASP, secrets & authz | `quality-gate`, `secure-coding-owasp` |
