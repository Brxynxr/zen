#!/usr/bin/env bash
# Zen 3.0 Quality Gate: fast diff hygiene scan for secrets, debug statements, and stray files.
set -euo pipefail

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "ℹ️  Not inside a git repository; skipping git diff hygiene check."
    exit 0
fi

DIFF_ADDED="$(git diff -U0 --cached 2>/dev/null; git diff -U0 2>/dev/null)" || true
UNTRACKED="$(git ls-files --others --exclude-standard 2>/dev/null)" || true

ISSUES=0

# 1. Check untracked sensitive files
UNTRACKED_SENSITIVE="$(printf '%s\n' "$UNTRACKED" | grep -E '(^|/)\.env(\..*)?$|\.(pem|key|p12|pfx)$|(^|/)id_(rsa|dsa|ed25519|ecdsa)$' | grep -vE '\.env\.(example|sample|template)$' || true)"
if [ -n "$UNTRACKED_SENSITIVE" ]; then
    echo "⚠️  Untracked sensitive file detected (.env / key):"
    printf '%s\n' "$UNTRACKED_SENSITIVE"
    ISSUES=$((ISSUES + 1))
fi

# 2. Check added lines for likely hardcoded secrets
if printf '%s\n' "$DIFF_ADDED" | grep -E '^\+' | grep -qiE '(^|[^a-zA-Z0-9_])(AKIA[0-9A-Z]{16}|sk-(proj-)?[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{30,})|-----BEGIN ((RSA|EC|OPENSSH) )?PRIVATE KEY-----'; then
    echo "❌ Possible hardcoded secret/token in diff!"
    ISSUES=$((ISSUES + 1))
fi

# 3. Warn on debug prints in added lines
DEBUG_HITS="$(printf '%s\n' "$DIFF_ADDED" | grep -E '^\+' | grep -E 'console\.(log|debug)\(|debugger;|breakpoint\(\)' || true)"
if [ -n "$DEBUG_HITS" ]; then
    echo "⚠️  Debug statements found in added diff lines:"
    printf '%s\n' "$DEBUG_HITS" | head -n 10
fi

if [ "$ISSUES" -gt 0 ]; then
    echo "❌ Diff hygiene check failed with $ISSUES critical issue(s)."
    exit 1
fi

echo "✅ Diff hygiene check passed (no secrets or untracked .env files)."
