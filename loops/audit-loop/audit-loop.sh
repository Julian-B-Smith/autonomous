#!/usr/bin/env bash
# audit-loop.sh — run the cross-project AUDIT loop (propose-only by default) at
# each configured parent scope.
#
# For each scope it runs the Claude CLI headless with run-audit-loop.prompt.md in
# PROPOSE-ONLY mode: the model analyses the children and writes a dated proposal to
# <scope>/audit-runs/, but does NOT mutate the authoritative LIBRARY.md / INDEX.md /
# AUDIT-STATE.json. You review the proposal and apply on-demand. This keeps
# promotion into the shared, high-trust store behind human approval — the
# staging-buffer defense from the memory-poisoning literature.
#
# SCHEDULING (Decision 111): run weekly by kit/hooks/audit-loop-weekly-async.sh
# from a session, NEVER from cron or launchd. macOS privacy protection denies a
# scheduler ~/Documents (Decision 42), and the crontab line this replaced failed
# for five months while its log sat unread.
#
# RECEIPT: every invocation, including the ones that exit early on bad config,
# leaves a JSON receipt (default ~/.claude/fleet/audit-loop/receipt.json). The
# session brief reads it through governor/loop_receipt.py and says so when the
# last run is over 8 days old or did not finish a scope. The receipt is the
# failure signal; the per-scope run logs are for diagnosis only.
#
# Configuration (set via environment, or a local `audit-loop.config` next to this
# script — see audit-loop.config.example; that file is git-ignored):
#   AKL_SCOPES       space/newline-separated ABSOLUTE paths to parent scopes  (REQUIRED)
#   AKL_PROMPT_DIR   dir holding run-audit-loop.prompt.md   (default: this script's dir)
#   AKL_CLAUDE_BIN   path to the claude CLI                 (default: first on PATH)
#   AKL_MODEL        model id                               (default: claude-opus-4-8)
#   AKL_RECEIPT      receipt path        (default: ~/.claude/fleet/audit-loop/receipt.json)
#
# Usage:
#   ./audit-loop.sh                 # propose-only for all configured scopes
#   AUDIT_APPLY=1 ./audit-loop.sh   # apply mode — writes to the real store
#
# Exit: 0 = every configured scope finished or was skipped on purpose;
#       1 = at least one scope failed; 2 = misconfigured (nothing ran).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Load optional local config (git-ignored) for machine-specific settings.
[ -f "$SCRIPT_DIR/audit-loop.config" ] && . "$SCRIPT_DIR/audit-loop.config"

PROMPT_DIR="${AKL_PROMPT_DIR:-$SCRIPT_DIR}"
PROMPT="$PROMPT_DIR/run-audit-loop.prompt.md"
CLAUDE_BIN="${AKL_CLAUDE_BIN:-$(command -v claude || true)}"
MODEL="${AKL_MODEL:-claude-opus-4-8}"
RECEIPT="${AKL_RECEIPT:-$HOME/.claude/fleet/audit-loop/receipt.json}"
STAMP="$(date +%F)"
MODE="propose-only"
[ "${AUDIT_APPLY:-0}" = "1" ] && MODE="apply"

# ---- receipt ----------------------------------------------------------------
# One JSON entry per scope: "<name>|<done|failed|skipped>|<detail>". Scope NAMES
# only (basename), never paths: the brief quotes them into sessions.
RESULTS=()
REASON=""
_json() { # minimal JSON string: drop control chars, escape \ and "
  local s
  s=$(printf '%s' "$1" | tr -d '\000-\037')
  s=${s//\\/\\\\}; s=${s//\"/\\\"}
  printf '"%s"' "$s"
}
_write_receipt() {
  local rc=$? body="" sep="" r name result detail
  # `${arr[@]+…}`: macOS ships bash 3.2, where an empty array under `set -u`
  # is an "unbound variable" — and this runs in the EXIT trap, where that
  # error would lose the receipt the whole design depends on.
  for r in ${RESULTS[@]+"${RESULTS[@]}"}; do
    IFS='|' read -r name result detail <<< "$r"
    body="$body$sep{\"scope\": $(_json "$name"), \"result\": $(_json "$result"), \"detail\": $(_json "$detail")}"
    sep=", "
  done
  mkdir -p "$(dirname "$RECEIPT")" || return 0
  # Write-then-rename: a reader never sees half a receipt.
  printf '{"schema": "audit-loop-receipt.1", "date": "%s", "finished": "%s", "mode": "%s", "model": %s, "exit": %d, "reason": %s, "scopes": [%s]}\n' \
    "$STAMP" "$(date '+%F %T')" "$MODE" "$(_json "$MODEL")" "$rc" "$(_json "$REASON")" "$body" \
    > "$RECEIPT.tmp" && mv "$RECEIPT.tmp" "$RECEIPT" || true
}
trap _write_receipt EXIT
# The reason is quoted into sessions: home folded to `~` (via a variable,
# because bash 3.2 and 5 disagree on a literal `~` in a replacement).
_misconfigured() { local t='~'; REASON="${1//"$HOME"/$t}"; echo "audit-loop: $1" >&2; exit 2; }

# Parse scopes (space- or newline-separated) into an array.
read -r -a SCOPES <<< "${AKL_SCOPES:-}" || true

[ -n "${CLAUDE_BIN:-}" ] && [ -x "$CLAUDE_BIN" ] \
  || _misconfigured "claude CLI not found. Set AKL_CLAUDE_BIN or add 'claude' to PATH."
[ -f "$PROMPT" ] \
  || _misconfigured "prompt not found at $PROMPT. Set AKL_PROMPT_DIR to the dir holding run-audit-loop.prompt.md."
if [ "${#SCOPES[@]}" -eq 0 ]; then
  echo "  example: export AKL_SCOPES=\"\$HOME/projects/group-a \$HOME/projects/group-b\"" >&2
  _misconfigured "no scopes configured. Set AKL_SCOPES (env) or create $SCRIPT_DIR/audit-loop.config."
fi

failed=0
for scope in "${SCOPES[@]}"; do
  name="$(basename "$scope")"
  [ -d "$scope" ] || { echo "skip: $scope (missing)"; RESULTS+=("$name|skipped|missing"); continue; }
  [ -f "$scope/AUDIT-STATE.json" ] || { echo "skip: $scope (no audit loop installed)"; RESULTS+=("$name|skipped|no AUDIT-STATE.json"); continue; }
  mkdir -p "$scope/audit-runs"
  log="$scope/audit-runs/${STAMP}.run.log"
  proposal="$scope/audit-runs/${STAMP}.proposal.md"

  if [ "$MODE" = "apply" ]; then
    directive="RUN MODE: apply."
  else
    directive="RUN MODE: propose-only. Do NOT modify LIBRARY.md, INDEX.md, or AUDIT-STATE.json; write proposed changes to ./audit-runs/${STAMP}.proposal.md and stop."
  fi

  echo "[$(date '+%F %T')] audit ($MODE, $MODEL): $scope" | tee -a "$log"
  rc=0
  ( cd "$scope" && "$CLAUDE_BIN" -p "$(cat "$PROMPT")

$directive" \
      --model "$MODEL" \
      --dangerously-skip-permissions ) >>"$log" 2>&1 || rc=$?

  # A zero exit is not a finished audit. In propose-only mode the deliverable
  # is the proposal file, so its absence is a failure even when claude exited 0
  # (a run that "succeeds" by producing nothing is the shape this loop's whole
  # history had).
  if [ "$rc" -ne 0 ]; then
    detail="claude exited $rc (see audit-runs/${STAMP}.run.log)"
  elif [ "$MODE" = "propose-only" ] && [ ! -s "$proposal" ]; then
    detail="claude exited 0 but wrote no audit-runs/${STAMP}.proposal.md"
  else
    detail=""
  fi
  if [ -n "$detail" ]; then
    failed=1
    RESULTS+=("$name|failed|$detail")
    echo "[$(date '+%F %T')] FAILED: $detail" | tee -a "$log"
  else
    RESULTS+=("$name|done|")
    echo "[$(date '+%F %T')] done: see audit-runs/${STAMP}.proposal.md" | tee -a "$log"
  fi
done

exit "$failed"
