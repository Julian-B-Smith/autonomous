#!/usr/bin/env python3
"""loop_receipt — is the weekly audit loop actually running? (Decision 111)

The cross-project audit loop (`loops/audit-loop/audit-loop.sh`) ran from a
crontab line for five months and never finished a single audit: macOS privacy
protection denied cron the script, then the script moved and the line pointed
at nothing. Every failure went to a log in ~/Documents that nobody read. The
lesson is Decision 42's, again: a scheduled job whose only failure channel is
a file somebody must open has no failure channel.

So the runner writes a receipt on EVERY invocation (an EXIT trap, so the
early "misconfigured" exits leave one too) and the session brief reads it
through `findings`. The brief speaks only when something is wrong; silence
means the last run is under `MAX_AGE_DAYS` old and finished at least one scope.

ABSENCE IS NOT HEALTH. No receipt on a machine where the loop is installed
(its `audit-loop.config` exists) reads as "never ran", not as "nothing to
report". The one silent absence is a machine where the loop was never
installed and never ran: nagging a machine that does not run the loop would
train the reader to skip the line (Decision 54's noise lesson).

8 days, not 7: the hook runs at most once a week, so a healthy receipt can be
up to 7 days old plus the run itself; 8 leaves one day of slack and still
catches a missed week.

REPORT ONLY, deterministic, no model calls, no writes.

Usage:  loop_receipt.py            # prints findings, exit 0 healthy / 2 not
"""
import datetime
import json
import os
import sys

MAX_AGE_DAYS = 8

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.join(_HERE, "..")
# Same default as audit-loop.sh's AKL_RECEIPT. Outside ~/Documents on purpose:
# a writer that privacy protection blocks must not also lose its receipt.
DEFAULT_RECEIPT = os.environ.get(
    "AKL_RECEIPT", os.path.join(os.path.expanduser("~"), ".claude", "fleet",
                                "audit-loop", "receipt.json"))
DEFAULT_CONFIG = os.path.join(_ROOT, "loops", "audit-loop", "audit-loop.config")


def load(path=DEFAULT_RECEIPT):
    """The receipt as a dict, or None if absent/unreadable. An unreadable
    receipt is returned as {} so `findings` reports it rather than treating it
    as absent (a corrupt receipt is evidence the writer ran and broke)."""
    try:
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return {}


def findings(receipt, today, installed, max_age_days=MAX_AGE_DAYS):
    """Lines saying what is wrong with the audit loop. Pure; [] = healthy.

    receipt   — dict from `load`, None when there is no receipt file
    today     — datetime.date (passed in: no wall-clock read in the core)
    installed — whether this machine is configured to run the loop
    """
    if receipt is None:
        if not installed:
            return []
        return ["no receipt: installed here but has never finished a run "
                "(the weekly hook is missing from settings, or every run died before writing one)"]
    try:
        ran = datetime.date.fromisoformat(str(receipt.get("date")))
    except ValueError:
        return ["receipt unreadable (no valid date): the last run broke while writing it"]

    out = []
    age = (today - ran).days
    if age > max_age_days:
        out.append(f"last run {ran} is {age}d old (limit {max_age_days}d): the weekly hook is not firing")

    exit_code = receipt.get("exit")
    scopes = [s for s in receipt.get("scopes") or [] if isinstance(s, dict)]
    failed = [s for s in scopes if s.get("result") == "failed"]
    done = [s for s in scopes if s.get("result") == "done"]
    if receipt.get("reason"):
        out.append(f"run {ran} did not start (exit {exit_code}): {receipt['reason']}")
    elif failed:
        out.append(f"run {ran} FAILED on " + "; ".join(
            f"{s.get('scope')}: {s.get('detail') or 'no detail'}" for s in failed))
    elif exit_code != 0:
        out.append(f"run {ran} exited {exit_code} without naming a failed scope")
    elif not done:
        # Every scope skipped: exit 0, and still no audit happened.
        why = "; ".join(f"{s.get('scope')}: {s.get('detail')}" for s in scopes) or "no scopes"
        out.append(f"run {ran} audited nothing (all skipped: {why})")
    return out


def main():
    today = datetime.date.today()
    f = findings(load(), today, installed=os.path.isfile(DEFAULT_CONFIG))
    for line in f:
        print(f"audit loop: {line}")
    if not f:
        print("audit loop: healthy")
    return 2 if f else 0


if __name__ == "__main__":
    sys.exit(main())
