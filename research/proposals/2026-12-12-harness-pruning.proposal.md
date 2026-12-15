# Harness pruning and change audit — proposal

> Written by the human 2026-12-12; revised 2026-12-15 by the autonomous
> resident after review (Decision 110). Propose-only: nothing here has been
> applied to `doctrine/`, the kit, or any project. Each task below stays
> staged until the human approves it.

## Goal

Prune the doctrine back to what still earns its place on the current model
(Opus 5.5), and build an instrument that tells the human whether a process or
infrastructure change actually helped. The two go together: a pruning pass
nobody can measure is a matter of taste.

**Source.** Lance Martin, "Unhobbling agent harnesses" (2026-12-08,
https://claude.dev/blog/unhobbling-agent-harnesses/). Thesis: harness
structure added to cover an older model's weaknesses becomes an anti-pattern
as models improve, so the right amount of structure moves with each
generation and a harness needs periodic pruning. Its numbers come from a toy
support-desk benchmark with planted anti-patterns: treat them as hypotheses
to test here, not results to import. The link was not checked by the
resident.

**What already exists, and the real gap.** The doctrine is not without a
deletion path:

- the "Delete stale constraints as aggressively as you add new ones" tenet;
- a 9000-character budget on `DOCTRINE.md`, enforced by `./verify` (8963 on
  2026-12-15, so 37 characters of headroom);
- a DELETIONS section in every monthly landscape audit.

The gap is narrower. Nothing re-tests a rule when the model changes, the
November audit found "No deletions", and no change to the harness has ever
been measured before and after.

**Guiding test for every rule.** Does it enforce a boundary, serve the human
(legibility, reproducibility, alignment), or patch a model weakness? Only
the third kind is a candidate for deletion.

## Order of work

The tasks below are numbered by topic, not by order. Run them in this order,
so the baseline clock starts before anything changes:

| Step | Work | Touches |
| --- | --- | --- |
| H0 | Session rating and automatic signals start collecting (Task 3 B, C) | the private metrics store; `/breakdown` once its survey cap is settled |
| H1 | Rule inventory and classification (Task 1, steps 1–3) | read-only |
| H2 | Replay set frozen (Task 3 D) | worktrees only |
| H3 | Pruned-doctrine diff logged as CHG-001; blind judging page; dashboard (Task 1 step 5, Task 3 A, E, F) | this repo, by PR |
| H4 | Structural proposals (Task 2), each measured as its own CHG | staged per proposal |

## Task 1 — Three-bucket rule audit

Output: a rule inventory and a proposed pruned doctrine, staged and not
applied. Scope:

- global `~/.claude/CLAUDE.md` and the doctrine files it imports;
- the per-project CLAUDE.md template;
- the kit commands (`/spinup`, `/retrofit`, `/wakeup`, `/breakdown`,
  `/reorient`, `/closeout`);
- agent and subagent definitions.

1. **Inventory.** Give every rule a stable ID (`R-###`) with its source
   file, exact text, and the decision or date it came from.
2. **Classify** each rule into one bucket:

   | Bucket | Meaning | Default action |
   | --- | --- | --- |
   | Boundary | Enforces safety, containment, reproducibility or a contract (writes stay home, gates never weakened, seeded RNG) | Keep; one clause on why it exists |
   | Human-facing | Serves the human's legibility, review or alignment (visual-first review, living README, spin-up survey) | Keep; name what consumes its output |
   | Model patch | Compensates for a model weakness (verification rituals, prescribed step order, reasoning scaffolds, boosters, mandatory delegation) | Delete, or rewrite as a goal plus a completion criterion, saying when and why it applies |

3. **Flag the post's anti-patterns** wherever they appear: "double-check"
   rituals, per-step review, "write out your reasoning" scaffolds, fixed
   step order where order doesn't matter, overlapping narrow tools, and
   mandatory delegation. Boosters (MUST, CRITICAL, IMPORTANT) do not appear
   in the doctrine files or the global CLAUDE.md (checked 2026-12-15), so
   look for them in the kit commands, templates and agent definitions.
4. **Cross-check with any built-in audit.** The brief named
   `/doctor prompt-audit` and `/claude-api harness-audit`. Neither is
   confirmed to exist. Confirm them first; if they don't exist, this step
   is dropped rather than worked around.
5. **Propose** a pruned doctrine as a diff, with character and word counts
   before and after. Each deletion cites its rule ID; each kept rule carries
   a one-clause reason. Do not apply it: it becomes CHG-001.

## Task 2 — Structural changes

Five changes, each a short proposal (current state, change, expected signal
in Task 3's terms). None ships before its baseline is captured.

| # | Area | Current | Proposed change | Expected signal |
| --- | --- | --- | --- | --- |
| 1 | Agent rungs and model routing | Each project chooses its rung (doctrine); tiers by role shape (Decisions 16–18) | Re-test the organ-fleet rung against a single agent with skills on two real tasks. Consider routing by the context and effort a task needs rather than by role | Cost and wall time per task at equal or better `./verify` and blind-judge results |
| 2 | Reviewer triage | To be confirmed (open question 6) | Review only finished work against acceptance criteria; return specific failures with a retry cap (start at 2); no per-step review | Review cost per task; same-issue recurrence flat or falling |
| 3 | Distillery lessons | Lessons carry tier, date, evidence and a falsifier, but no model version | Add the model version. On each model release, re-test lessons against the replay set and propose deletions; flag lessons unused for 90 days | Doctrine size; replay results before and after |
| 4 | Unattended trial signals | Budgets not shown to agents | Show real elapsed time and token budget; say whether to finish fast or use the resources; keep hard limits as backstops | Tasks completed versus abandoned; handoff notes actually read |
| 5 | Problem-report tool | Not built | A structured `report_problem` tool for missing files, bad credentials, silent tool failures and blocked approvals | Silent failures caught per unattended run |

**Constraints on these proposals:**

- **Proposal 1 keeps the model-routing tenet intact.** Every agent's model
  is pinned explicitly, nothing goes above the latest Opus, and tier or
  effort changes are the human's call (Decision 16). Routing by effort is a
  change to what gets pinned, never a default.
- **Proposal 5 must not write agent text into the algedonic channel.** That
  channel is deterministic by design: `gh` and `git grep`, no model calls
  (Decision 47). Agent reports are model output. Give them their own channel,
  or admit a report to the algedonic channel only after code has verified
  it.
- **The algedonic channel is itself unread.** It has reported the same five
  pain signals weekly for over five weeks, including a public leak. The
  consumer check below applies to it first.

**Keep unchanged:** the AI/deterministic boundary, oracle discipline,
file-based stigmergic coordination, containment, and narrow tools that
enforce a boundary.

**Consumer check.** For every artifact the session lifecycle writes
(reflection log, breakdown notes, `INDEX.md`, `LIBRARY.md`, the algedonic
run), name the reader. An artifact nothing reads is deleted or wired to a
reader.

## Task 3 — Change-audit instrument

Treat each change as a small single-subject experiment: declare the expected
signal first, capture a baseline, switch the change on and off, and judge
blind where the judgment is by feel. With one person on every project, the
main threat is expectation, not small numbers.

### A. Change ledger

One file per change, `changes/CHG-###.md`: hypothesis; what changed (rule
IDs); scope (projects); expected signal and thresholds, declared before the
change; start and review dates; verdict (keep, revert or extend); evidence
links. Stable IDs tie into `DECISIONS.md`. The ledger may live in this public
repo only if it carries no private content; otherwise it lives with the
metrics.

### B. Automatic signals

Collected per task and session by code, never by a model (AI/deterministic
boundary):

| Signal | Source | Indicates |
| --- | --- | --- |
| Tokens and cost per task | session logs | harness overhead |
| Wall time to done | traces | throughput |
| First-pass `./verify` rate | verify records | quality on arrival |
| Files re-touched within 7 days | git | hidden defects (noisy during active work) |
| Reverts within 14 days | git | bad changes that slipped through |
| Human interventions per session (corrections, interrupts, undo) | deterministic transcript parse | how much the human fought the agent |
| Late gate failures | verify plus traces | whether final-only verification holds |
| Doctrine size | repo | accretion |

### C. Feel, made countable

- **Session rating in `/breakdown`, about 10 seconds:** three 1–5 scales
  (went where I wanted; how much I fought the agent; trust in what was
  built) plus one free-text tag. `/breakdown` currently caps its survey at
  three prompts by design ("THREE prompts, no more"), so the rating either
  replaces a prompt or the cap is raised. That is the human's call, recorded
  as a decision (open question 2).
- **Blind pairwise judging:** the same task built under the old and new
  harness in two worktrees; the human picks between unlabeled outputs;
  preferences accumulate into a Bradley–Terry or Elo score per harness
  version. Blinding works on outputs, not on process: a change that alters
  how a session feels rather than what it builds cannot be judged blind,
  because the human was in the session. Use blind judging for
  output-affecting changes only.
- **Self-consistency checks:** occasionally re-show an already-judged pair.
  The flip rate gives the noise band the ratings sit inside.

### D. Replay set

Freeze 8–12 past tasks with known-good outcomes and written acceptance
criteria, mixed across kinds (a HORDE feature, a generator module, a browser
bench prototype, a spec-writing task), each runnable in a worktree against
any harness version. It is the regression suite for model upgrades and for
Task 2's lesson re-tests, **and the primary evidence for every harness
change**. Week-by-week field signals are secondary.

### E. Design and decision rule

- **Primary design:** replay-set runs, old and new arm, same tasks.
- **Secondary:** alternate the change on and off by week or interleave by
  project, with the schedule declared in the ledger. Week-to-week
  alternation is confounded by task mix, mid-trial model updates and the
  human's own learning, so its results only support the replay result.
- **Before a verdict:** at least 6 sessions per arm. Judge by effect size
  and consistency, not significance tests.
- **Equivalence margin:** "equal" means within a margin declared in the
  ledger before the change. Without one, noise counts as a win for the
  cheaper arm.
- **Keep** when no quality signal worsens beyond the margin and cost, time
  or feel improves. **Revert** when first-pass verify, blind preference or
  trust drops. **Extend** when mixed. Equal results at lower cost, or with
  fewer words of doctrine, count as a win.
- **Cost cap:** each change declares a token budget for its replay runs.
  Running 8–12 tasks under two arms is expensive.

### F. Surface

A visual dashboard reading the ledger and signals: one row per change, arms
side by side, verdict. A weekly digest through `dispatch`. No new text-heavy
reports.

## Constraints

- **Propose, don't apply.** Doctrine diffs and structural changes are staged
  for the human's approval.
- **Writes stay home.** New files live in this repo or the private metrics
  store. Projects only change through `/retrofit` after approval.
- **This repo is public.** Ratings, transcript-derived signals and blind
  preferences are personal data and never land here. The leak gate does not
  catch a person's name; review new paths by hand.
- **Signal collection is read-only** against project repos and must not slow
  sessions noticeably.
- **Works on both of the human's machines** (macOS and Windows).
- **Doctrine budget.** Any doctrine text this work adds must be paid for by
  deletions: the budget has 37 characters of headroom, and open PR #76
  (Decision 109) also edits the doctrine.

## Done when

- [ ] Rule inventory with IDs and buckets (and reconciled with built-in
      audits, if they exist)
- [ ] Pruned-doctrine diff with sizes before and after, awaiting approval
- [ ] Five Task 2 proposals, each with its expected signal
- [ ] Session rating live in `/breakdown`, with at least 1 week of baseline
- [ ] Automatic signals collected for at least two active projects
- [ ] Replay set of 8–12 tasks frozen, with acceptance criteria, runnable in
      worktrees
- [ ] Blind pairwise judging page working on one replay task
- [ ] CHG-001 (the doctrine prune) logged with declared thresholds, an
      equivalence margin and a review date
- [ ] Dashboard showing CHG-001's arms side by side
- [ ] `./verify` green and a trace written

## Open questions for the human

1. Which two projects carry the first signal collection? Default: HORDE plus
   one generator project.
2. Does the session rating replace one of `/breakdown`'s three prompts, or
   does the cap rise? Every session, or only on build days?
3. Where does the metrics store live? Not this repo (it is public). The
   private website repo, next to the session registry, would let both
   machines see it.
4. Which past tasks are known-good enough to freeze into the replay set?
5. Should Prima Materia eventually host this instrument? If so, keep the
   ledger and signal formats harness-agnostic from the start.
6. Which reviewer has "a hidden filter that auto-fixes high-priority
   issues"? This repo's reviewer (`critic`) is read-only.
7. Which project runs the organ-fleet rung that Task 2.1 would re-test?
