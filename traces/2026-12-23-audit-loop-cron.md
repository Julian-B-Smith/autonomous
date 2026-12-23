# 2026-12-23 — the audit-loop crontab line that never finished a run

**Decision:** 111. **Found by:** the horde lead session, 2026-12-18, in passing
during its visible-build audit. **Precedent:** Decision 42 (launchd, the same
failure, for the fleet sweep).

## Sequence

| when | act | evidence |
|---|---|---|
| 07-08 | Audit loop installed at synthetic-worlds by hand; a weekly crontab line added (Sunday 09:00) | `AUDIT-STATE.json` `last_audit: 2026-07-08`; the crontab comment "added 2026-07-08" |
| 07-12 | First cron run; the log file is born at 09:00:00 | log birth time |
| 07-12 → | First log line: `bash: …/audit-loop.sh: Operation not permitted` (macOS privacy protection on `~/Documents`) | log line 1 |
| 08-09 | Decision 42 rules launchd out for the sweep for this exact reason; the older crontab line is not revisited | DECISIONS 42 |
| 08-18 | Decision 58 moves the script into `autonomous/loops/audit-loop/`; ONBOARDING's cron example gets the new path; the live crontab (machine-local) keeps the old one | DECISIONS 58; tombstone README |
| → 11-22 | Three `No such file or directory` lines; last write 11-22 09:00:00 | log lines 2–4, log mtime |
| 11-29 → 12-20 | Four more Sundays, nothing logged at all | log unchanged |
| 12-18 | horde notices the log while auditing visible builds | the brief that opened this session |
| 12-23 | Diagnosed; the human picks session hook over cron+Full Disk Access; crontab line removed; receipt + brief check + weekly hook built | Decision 111; this PR |

About 20 Sundays produced 4 log lines. Most runs left nothing, which fits
privacy protection sometimes refusing even the `>>` redirect into
`~/Documents`. That is an inference: cron mail was empty and the system log
does not keep that far back.

## What was behind the path

Fixing the path alone would still have failed, three ways:

- no `audit-loop.config` in the canonical folder, so no scopes (the old
  config stayed in the tombstone);
- `claude` is in `~/.local/bin`, which is not on cron's PATH;
- the standalone CLI's sign-in had expired, and CLI 2.1.258 does not know the
  pinned model id.

The first two are fixed in the config. The third is the human's (credentials,
and a CLI update). Until then, the first hook run writes a FAILED receipt and
the session brief says so. That is the point of the change.

## Why the log was never the signal

Every failure went to a file in `~/Documents` that nothing read. The run had
no receipt, so silence looked the same as health. Decision 42 learned this for
launchd, and here it happened again on the job that rule did not reach. The
receipt is written outside `~/Documents`, so a blocked writer still leaves
one. A missing receipt counts as "never ran" wherever the loop is installed.
