#!/usr/bin/env bash
# audit-loop-weekly-async — SessionStart hook: start the cross-project audit
# loop (loops/audit-loop/audit-loop.sh) in the background at most once every 7
# days, and return at once. Decision 111.
#
# WHY A SESSION HOOK, NOT CRON: this loop ran from a crontab line from
# 2026-07-08 and never finished an audit. Cron was first denied the script by
# macOS privacy protection on ~/Documents, then the script moved (Decision 58)
# and the line pointed at nothing; the errors went to a log nobody opened.
# Decision 42 had already ruled the same for launchd, and Full Disk Access for
# a scheduler is the trade the human declined. A session already has the
# access. Cost: the loop runs only in weeks a session opens, and the receipt
# says so when that lapses (governor/loop_receipt.py, read by session-brief).
#
# CADENCE: `last-start` holds the epoch of the last LAUNCH, written BEFORE the
# launch. Two things depend on that order: two sessions opening together do
# not both start a run, and the headless `claude -p` the runner starts is
# itself a session whose own SessionStart lands here and must find the stamp
# fresh, or it would recurse. A failed run therefore waits a week to retry;
# the brief reports the failure in the meantime.
#
# NOT CONFIGURED = NOT RUN: without loops/audit-loop/audit-loop.config this
# machine does not run the loop, and launching would only write a
# "misconfigured" receipt for the brief to nag about.
set -uo pipefail
A="${AUTONOMOUS_HOME:-$HOME/Documents/Claude/autonomous}"
R="$A/loops/audit-loop/audit-loop.sh"
S="${AKL_STATE_HOME:-$HOME/.claude/fleet/audit-loop}"
WEEK=$((7 * 86400))
[ -x "$R" ] || exit 0
[ -f "$A/loops/audit-loop/audit-loop.config" ] || exit 0
now=$(date +%s)
last=$(cat "$S/last-start" 2>/dev/null || echo 0)
case "$last" in ''|*[!0-9]*) last=0 ;; esac   # a corrupt stamp means "never"
[ $((now - last)) -lt "$WEEK" ] && exit 0
mkdir -p "$S"
echo "$now" > "$S/last-start"
# Detached: the session never waits on an audit (minutes of model time).
# CLAUDECODE is unset so the nested `claude -p` does not refuse to start
# inside the session that launched this hook.
nohup env -u CLAUDECODE bash "$R" >>"$S/hook.out" 2>&1 </dev/null &
exit 0
