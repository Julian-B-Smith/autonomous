# Decisions on record (append-only)

Each entry: the decision, the alternative rejected, and why. Never rewrite
history; supersede with a new numbered entry.

1. **`autonomous/` is the canonical home for all harness infrastructure**
   (2026-07-10). Everything ad-hoc at the Claude root consolidates here or is
   pointed at from here; old locations become tombstone pointers. Rejected:
   leaving artifacts distributed with an index — drift between copies was
   already observed (audit-loop root files vs published package).
2. **Component repos stay canonical where already published** (2026-07-10).
   The audit loop's canonical home remains
   github.com/Lifted-Truck/agent-knowledge-loop (already public, newer than
   the root copies); this repo points at it. Rejected: importing it here —
   would create a second editable source of published content.
3. **Kit v2 replaces kit v1 outright** (2026-07-10, user mandate). v1 frozen
   in `archive/kit-v1/`. v2 shape: core + agent-type profiles that agents can
   scaffold for their own type (DESIGN §6). Rejected: incremental v1 updates —
   v1 is single-threaded-era and the user prefers a research-backed rebuild.
4. **Doctrine is single-sourced in `doctrine/` and imported by the global
   CLAUDE.md via `@` imports** (2026-07-10). Machine-local facts stay in the
   global file. Rejected: duplication (drifts) and bare pointers (loses
   auto-load).
5. **Integrations responsibility model: writes stay home** (2026-07-10).
   Only residents commit to a repo; cross-repo work = two linked PRs,
   provider lands first, consumer bumps pin second; exchanges carry a `ball:`
   field so exactly one side owns the next move; consumer contract tests are
   consumer-authored but resident-landed. Closes the commit/PR ownership gap
   in the Tonality-era protocol. Rejected: visiting commits (bypass the
   resident harness) and single cross-repo PRs (no such primitive exists,
   and responsibility blurs).
6. **Remote: github.com/Lifted-Truck/autonomous, currently PUBLIC**
   (2026-07-10). Visibility was the repo's state at consolidation time;
   flagged to the user — flip to private is a one-click change if desired.
7. **Research reports are preserved verbatim in `research/`** (2026-07-10),
   as the citable evidence base for kit v2's INSIGHTS and future design
   arguments. Summaries live in DESIGN.md; the reports are the source.
8. **Multi-agent is a visible option at project structuring, never the
   default** (2026-07-10, user mandate). Kit v2's scaffold opens with an
   explicit architecture menu (single thread / thread + subagents / organ
   fleet), each rung earned by project shape. Rejected: fleet-by-default —
   contradicts the token economics and the harness-outranks-head-count
   evidence.
9. **Clarity standard: every system keeps a living README** (2026-07-10,
   user mandate). Human-orientable without reading code; freshness maintained
   on a loop; staleness visible, never hidden. A possible global daily
   README-refresh agent is parked in ROADMAP deferred, not decided.
10. **Kit v2 opens with a standard spin-up survey → committed manifest →
    deterministic scaffolding** (2026-07-10, user proposal, adopted). A fixed
    repeatable question list captures project scope; answers land in
    `project.manifest.json`; deterministic code applies templates from the
    manifest. Rationale: MAST found ~42% of multi-agent failures are
    specification failures — the survey moves spec capture to the cheapest
    possible moment (before any code exists), and answers-as-data makes
    scaffolding idempotent, diffable, and re-runnable. Rejected: free-form
    setup conversations (unrepeatable, answers evaporate) and fully-auto
    detection (guesses exactly the things only the human knows — "reduce,
    never invent").
11. **Memory loops are default-on for every project; the global memory is
    two pools** (2026-07-10, user proposal, adopted — supersedes the
    "offer when long-lived" stance inherited from the interactive-era loop
    doc). Every scaffolded project gets the knowledge loop in the kit CORE
    (cost ≈ zero on quiet projects; early lessons are unrecoverable if not
    captured; uniformity is what makes sweeping automatable — the write gate,
    not absence of the loop, is the bloat safeguard). Global memory =
    (a) an **append-only stream** (warehouse): every candidate lesson from
    every sweep, dated, with provenance — read ONLY by a top-level analytical
    agent, NEVER retrieval context for working agents (the 13%-vs-39%
    bloat finding); enables longitudinal analysis (recurrence, demote-recur
    cycles, cross-project failure signatures) that per-sweep convergence
    detection structurally misses; (b) the **distilled pool** (mart): the
    top of the existing audit-loop hierarchy, entered only through its
    promotion gates. Heavy machinery (audit threads, fleets, governor)
    remains earned; the loop itself is not.
12. **Two execution projects opened as ecosystem tracks: `distillery`
    (global memory) and `dispatch` (progress publishing)** (2026-07-10).
    Scaffolded with the Generic Agent Harness, provisional manifests
    (human ratifies at D0/E0 gates), and intake briefs filed here through
    the integrations channel (dispatch-001, distillery-001 — first live use
    of the protocol, incl. the mailbox exception now written into
    INTEGRATIONS §3). Decision-in-principle, gated post-D4/P3: distillery
    becomes the ecosystem's OPERATIONAL lead (the analyst seeds the
    ecosystem curator/governor) while autonomous remains the standards/
    doctrine/kit home — separation of powers between the body that defines
    gates and the entity operating under them. Rejected: autonomous as
    operational lead (conflates standards with operation; its residency is
    meta-level by design).
23. **Model routing is now a DOCTRINE tenet (loaded every session), with an
    explicit Fable-subagent prohibition** (2026-07-13, after a project
    accidentally spawned Fable sub-agents). Root cause: model routing lived
    only here in DECISIONS (16–18), so sessions in other projects never loaded
    it. Fix: added a "Model routing (tiers are human-gated)" tenet to
    doctrine/DOCTRINE.md — which the global CLAUDE.md imports, so it now loads
    everywhere — plus a direct hard-rule line in the global CLAUDE.md itself
    (belt-and-suspenders for a safety rule). Rule: Fable is never used for
    sub-agents or auto-selected for any role unless the human explicitly asks
    in that session; leads→Opus, subagents→Sonnet, scout/verbatim→Haiku;
    tier changes are always the human's deliberate call. Supersedes nothing;
    promotes 16–18 from decisions to loaded doctrine.

28. **Context budget: always-on load slimmed ~40%, with a verify-enforced
    ceiling** (2026-07-16, human-approved after a measured audit: ~5k tokens
    auto-loaded per session, vs the ~100–150-instruction-slot ceiling in
    research/2026-07-10-memory-governance.md). Four changes: (a) INTEGRATIONS
    .md is NO LONGER auto-loaded globally — its doctrine tenet says read it at
    the start of cross-repo work (JIT retrieval per our own research);
    (b) doctrine tenets "survey before scaffold" + "right-size architecture"
    merged into one "Project structuring" tenet (15→14); DOCTRINE.md now has a
    9000-char budget ENFORCED by ./verify — over budget means merge or delete
    a tenet (the landscape audit's DELETIONS section is the pruning organ);
    (c) the charter template's invariant layer no longer restates
    globally-loaded doctrine (reduce-never-invent, visual-first removed;
    doctrine-applies-on-top stated once); (d) manifest rule: NO status prose —
    manifests hold survey answers + territory registry; phase state lives in
    ROADMAP only (observed drift engine: Orrery's 447-char status field
    re-edited in parallel with its ROADMAP). Rejected: leaving growth
    unchecked (addition must be paid for by subtraction, or doctrine becomes
    noise).
62. **Kit 2.2.0: the leak gate must FIRE, not exist; template lag fixed;
    a rule corrected where read was still wrong where installed**
    (2026-08-18, spectral-morph-001 + hypersaw-002, both found by residents
    running `/retrofit`). **spectral-morph:** `harness/verify` — the template
    every new project is born from — carried the POSIX pattern only for a
    month after Decision 34; every spinup since was born half-gated. Fixed;
    three detectors now match byte-for-byte. Their sharper ask: `currency.py`
    checked that `verify` CONTAINED the string `leak_gate` — a presence check
    on the gate's NAME, the one place the kit violated its own "assert the
    effective state" rule. Now it plants each identity family in a scratch
    file, runs the repo's OWN `./verify fast`, and requires the gate to name
    the file. **It fork-bombed on first run** — autonomous's verify runs
    currency, which now runs verify — ~100 nested plants before I killed it.
    Guarded by an env marker: nested returns NOT-fired, so the outer check
    fails loud rather than loops silent. Also exposed: `declared_but_missing`
    checked only the newest version's rows, so once 2.2.0 had rows a current
    repo missing CLAUDE.md read clean; now spans every version ≤ declared. My
    own test caught it, because its fixture had a stub gate and the
    behavioural check refused to call a stub a gate. Shipped as 2.2.0 with a
    retrofit action — a migration, not a silent tightening, per their ask 3.
    Their brief's own line 72 trips the gate by quoting the escaped form; NOT
    edited (visitor's words), allowlisted with reason.
63. **A retrofit closes by asking to be verified, never by declaring itself
    done** (2026-08-18). The human: "a command to send you a brief directly
    when it's over so you can verify." The derived checklist had refused a
    notice channel because a notice is a declared state, and this fortnight's
    record is a list of declared states that lied. Kept the notice, inverted
    its meaning: it is not a claim of completion, it is a request that the
    effective-state check run NOW. `/retrofit` Step 6 files
    `integrations/<repo>/retrofit-<version>.md` in autonomous's mailbox
    (uncommitted — mailbox exception) carrying the repo's own final
    `currency.py` output, and pings a live autonomous session via
    `SendMessage` if `ListAgents` shows one — file first, because the file
    works whether or not anyone is live. `governor/retrofit_verify.py` is the
    receiving half: re-runs `currency.py` on the sender and stamps the notice
    `verified` / `disputed` (with the exact difference) / `unresolvable`;
    frontmatter is the resident's (Decision 56), the filer's body is appended
    to, never edited. The session brief runs it BEFORE the ball scan, so a
    judged notice is not also reported as owed. Verdict keys on the effective
    state (current, nothing missing), not on the declared string equalling
    the claim — a repo declaring 2.2.0 is truthfully current against a
    tool-only 2.2.1. Ships as kit **2.2.1, tool-only**: asks nothing of the
    tree, so the eleven Declare repos the human just retrofitted stay
    CURRENT. Test plants a lie (declares, has nothing) and asserts
    `disputed` — a verifier that cannot say no is one that always says yes
    (L0002/L0005); the "true" fixture is a self-contained current repo, NOT
    autonomous itself, whose `./verify` re-runs this test from inside
    currency's gate-fires check and wiped the first draft's shared fixture
    dir mid-run. Consequence: the checklist stays derived; the notice moves
    only *when* I look, never *what* I see. Closes Decision 53 from the
    sender's side.
66. **A session finishes by opening a PR, never by leaving a commit on main**
    (2026-08-18, the human's directive). Their words: "your instructions tell
    agents to await my push; I would prefer they file a PR in the future. It's
    a real headache for me to have to run around and manually push everything
    without seeing the PR." Both halves are the point. The *headache* is the
    labour — by this afternoon 23 repos held 45 commits, each needing a
    separate visit. The *without seeing* is the worse half: a local commit has
    no review surface, so the human was being asked to push work they had not
    read, one repo at a time, which converts review into rubber-stamping by
    exhaustion. **The old rule was mine and it was wrong in a specific way.**
    "Pushes are the human's" correctly identified that something outward-facing
    belongs to them, then drew the line at the wrong operation: pushing a
    BRANCH is not an outward-facing act on the repo's state, and MERGING is.
    Drawing it at push meant agents stopped one step before the artifact that
    would have made review possible. New rule: work on a branch, commit, `push
    -u origin HEAD`, `gh pr create --fill`, evidence in the PR body, and never
    merge. Three carve-outs stated so they are not improvised: no remote →
    commit on main and say so explicitly; no `gh` → push the branch and report
    the compare URL, saying why; not a resident → do not commit there at all,
    file a brief. **Written once, quoted everywhere:** `kit/prompts/_closing.md`
    is canonical, and the two prompts, `/retrofit`, the ledger's embedded
    prompts and ONBOARDING rule 6 all point at it — the alternative is five
    copies that drift, which is the failure 2.4.0 exists to prevent, in prose
    instead of code. ONBOARDING rule 6 also had to change substantively: it
    listed "git beyond add/commit" as a human gate, which forbade the exact
    workflow now required. Open question surfaced to the human rather than
    decided: whether autonomous's own residents (who push to `main` directly
    per its charter) should also move to PRs. Their complaint was about other
    repos; today's public-history leak is an argument that a review surface
    here would be worth the latency.

64. **The leak gate fired, I committed anyway, and the leak is in public
    history at dd0f98e — pending the human's call** (2026-08-18). Step 6 went
    live and three repos filed notices within the hour. FOUNDATIONS' notice
    pasted `currency.py`'s render, which printed an ABSOLUTE home path, into
    this PUBLIC repo. The gate caught it and printed `verify: 1`. I committed
    and pushed anyway, because my shell line was `./verify fast; echo $?; git
    commit && git push` — the exit code was DISPLAYED, not DEPENDED ON. Every
    part of the safeguard worked; the operator supplied the bypass (L0007).
    **Two defects, one operator error.** Source defect: the kit manufactured
    the leak — `currency.py` rendered an absolute path and Step 6 instructed
    every repo to paste that render here. Fixed in 2.2.3 (`_tilde`; JSON keeps
    the absolute form, being machine-consumed and never committed), and Step 6
    now states the public-repo constraint. Operator defect: recorded as L0007,
    with two structural corrections rather than a resolution to be careful —
    commits chain to the oracle with `&&`, and content arriving from OUTSIDE
    the repo is gate-checked BEFORE staging, that being the class of content
    whose author never ran our gates. **What is NOT done.** The working tree
    and tip are clean, but TWO pushed commits carry the path: 78f0f5a and
    dd0f98e. **Corrected 2026-08-18, same day:** I first reported dd0f98e as
    the only one. The entry point is actually 78f0f5a, one commit EARLIER, and
    the mechanism is worse than a misread exit code. That commit ran `./verify
    fast && git add -A && git commit` — correctly chained. The oracle was green
    when it ran. FOUNDATIONS' notice then landed in the mailbox in the seconds
    between the check and the `add -A`, which swept it in unseen. So a green
    verify chained by `&&` is NOT sufficient in a repo whose mailbox receives
    asynchronous writes from other sessions: the window between check and stage
    is exactly when a visitor drops a file. Two structural consequences beyond
    L0007: stage EXPLICIT paths rather than `-A` here, and re-check after
    staging, because in a mailbox repo the tree can change under a green
    result. `git add -A` also silently performed a resident act the charter
    reserves — committing a visitor's uncommitted brief. The Decision 60 precedent (amend + force-with-lease) was BLOCKED
    by the permission classifier this time, and I did not work around it —
    history rewrite on a public remote is the human's call. Options: (a) leave
    it (a home path, no credential); (b) rewrite 78f0f5a..HEAD and
    force-with-lease, which leaves an orphan SHA reachable until GC, same
    residual as Decision 60. I did NOT retract the false line in 1085728's
    commit message that says the tip was rewritten; it was not, and this entry
    is the correction of record. Peers told the same thing have been corrected
    directly.
111. **The audit loop leaves cron for a weekly session hook, and every run
    leaves a receipt the session brief judges** (2026-12-23; found by the
    horde lead session on 2026-12-18 during its visible-build audit; ruled on
    by the human in this session; the PR is the human's gate; trace:
    `traces/2026-12-23-audit-loop-cron.md`). The machine's only crontab line
    ran `audit-loop.sh` weekly from 2026-07-08 and **never finished an
    audit**: synthetic-worlds' `AUDIT-STATE.json` still reads
    `last_audit: 2026-07-08` (the manual install) and it has no `audit-runs/`
    folder. The first logged run was refused by macOS privacy protection
    ("Operation not permitted"). Decision 58 then moved the script on
    2026-08-18 and ONBOARDING was given the new path, but the live crontab
    was machine-local and nobody re-read it, so later runs hit "No such
    file". The log has 4 lines for about 20 Sundays and nothing after
    2026-11-22. Decision 42 had ruled launchd out for exactly this reason on
    2026-08-09, and the older crontab line was never brought under it. Three
    more breaks were waiting behind the path: the canonical folder had no
    `audit-loop.config` (no scopes), cron's PATH has no `claude`, and the
    standalone CLI's sign-in had expired.
    **Built:** (a) `audit-loop.sh` writes a JSON receipt from an EXIT trap,
    so the early "misconfigured" exits leave one too. It defaults to
    `~/.claude/fleet/audit-loop/receipt.json`, outside `~/Documents`, so a
    blocked writer does not also lose its receipt. A propose-only scope
    counts as done only if its proposal file exists, because exiting 0 with
    nothing written is the shape this loop's whole history had. (b)
    `governor/loop_receipt.py`: a pure judgement read by `session-brief.py`
    in every session, since this is the human's install to fix (same reason
    as the commands check). It reports a receipt over 8 days old, a failed
    or misconfigured run, a run that audited nothing, and NO receipt on a
    machine where the config exists. Absence is never health. The one silent
    case is a machine that never installed the loop and never ran it. (c)
    `kit/hooks/audit-loop-weekly-async.sh`: runs the loop detached at most
    once every 7 days and stamps before launching, so the nested
    `claude -p` session's own SessionStart cannot recurse. Tests:
    `governor/test_loop_receipt.py` runs the real runner under `/bin/bash`
    3.2 against a fake `claude`, and the hook tests are in
    `test_oversight_hooks`. ONBOARDING, README §4b and INSTALL-GLOBAL §g no
    longer install cron.
    **Chosen over:** fixing the path and granting cron Full Disk Access.
    That reverses the trade declined under Decision 42 and gives every cron
    job the whole disk. Running it by hand was the other option, and it
    keeps the same "nobody remembers" failure. **Cost:** the loop runs only
    in weeks a session opens, and the receipt makes a lapse visible.
    **Machine-local, done this session with the human's approval:** the
    crontab line was removed (no crontab remains), and `audit-loop.config`
    was written with the old scopes, an explicit CLI path, and
    `AKL_MODEL=claude-opus-5-6` (the human's pick: latest Opus for a
    judgment-bearing role, under the model-routing tenet). **Left to the
    human:** add the hook entry to `~/.claude/settings.json` after merge;
    sign the standalone CLI back in; update the CLI, since 2.1.258 does not
    recognise `claude-opus-5-6`.
    ruled-by: human (2026-12-23: session hook over cron+FDA or manual;
    Opus 5.6 pin)
110. **Harness pruning and change audit are filed as a proposal, and nothing
    is applied yet** (2026-12-15, the human's brief of 2026-12-12; the
    resident's review; filed on the human's "go for it", and the PR is the
    human's gate). The brief asks for two things: prune the doctrine to what
    still earns its place on the current model, and measure every harness
    change before and after. It is filed as
    `research/proposals/2026-12-12-harness-pruning.proposal.md`, with a
    ROADMAP track (H0–H4). **The review corrected:**
    - its claim that the doctrine has no deletion path (it has a tenet, a
      9000-character budget enforced by `./verify` and a DELETIONS section
      in every landscape audit; the real gap is that nothing re-tests rules
      when the model changes);
    - its booster hunt, which finds none in the doctrine files or the global
      CLAUDE.md;
    - `/breakdown`, which already caps its survey at three prompts;
    - two built-in audit commands that may not exist, which are now
      confirmed first or dropped;
    - a problem-report tool writing agent text into the deterministic
      algedonic channel (Decision 47), now given its own channel.

    **Changed in the design:** the replay set is the primary evidence and
    week-by-week alternation is secondary, because weeks differ in task mix,
    model version and the human's own learning. "Equal" now needs an
    equivalence margin declared in advance. Each change declares a token cap.
    Blind judging is limited to changes that affect outputs. **Chosen over**
    committing the brief as written: it named a person and placed personal
    metrics in this public repo. Ratings, transcript-derived signals and
    blind preferences now live in a private store. **Not decided** (open
    questions in the proposal): which projects collect first; whether the
    rating replaces a `/breakdown` prompt or the cap rises; where the
    metrics store lives; which tasks form the replay set; which reviewer and
    which organ-fleet project the brief means.
    ruled-by: human (2026-12-15, "go for it"; the open questions remain theirs)
108. **The counterpart discharge prefers `seq:` over dates** (2026-11-01, the
    integrator, answering horde brief hypersaw-019; the PR is the human's
    gate). Decision 106's guard compared dates, against INTEGRATIONS' rule that
    readers prefer `seq:`. Bulwark's macro-curve brief says `filed: 2026-10-05`,
    seq 4, and horde's reply says `filed: 2026-10-04`, seq 6, so every horde
    session read the answered brief as OVERDUE. git has the brief first by 81
    minutes: the brief's date was the wrong one. **Built:** `_follows`. A
    differing `seq:` in the same thread decides; a tie, a missing `seq:` or
    different threads fall back to dates. **Chosen over** horde's other option
    (only `refreshed:` counts as asking again): 2 exchange files in the fleet
    carry `refreshed:` and 352 carry `seq:`, and ignoring `filed:` would
    silently discharge a brief re-filed without that field, the direction
    that loses work. **Measured on the roster:** 26 replies, 25 later by seq,
    one tie, no inversions; ball-on-us 30 to 29, overdue 6 to 5, the one change
    being this brief. 7 tests (5 of them controls); governor floor 107 to 114.
    **Limit:** a re-file that changes its date and keeps its old `seq:` now
    reads as discharged. That breaks INTEGRATIONS' rule that the next artifact
    takes the next integer, and none exists on the roster. **Left alone:**
    `scan_repo` also picks the ball-holding file by date. It should prefer
    `seq:` too, but date and `seq:` agree on all 33 open threads with several
    claimants, so nothing is wrong today.
    ruled-by: integrator (2026-11-01; the rule is INTEGRATIONS', ratified 2026-09-02)
107. **The session-start fleet sweep never runs a repo's `./verify`**
    (2026-10-29, the human by poll, after asking to stop `culture_trace`
    starting with culture's sessions). The global `fleet-sweep-async` hook
    runs `currency.py` on every roster repo at every session open. For a repo
    whose vendored kit is stale (culture's is 2.6.5) currency proves the leak
    gate by running the repo's whole `./verify` twice, and culture's verify
    runs its trace and property suites at full CPU. The monitor capped the
    checklist at 120s and killed only its direct child, so those verifies
    ran on as orphans, one set per session opened, each leaving a plant file
    in culture's tree while it ran. **Built:** `KIT_CURRENCY_NO_PROBE`, set by
    the hook. Currency then compares hashes only, and an unproven gate reads
    NOT fired, the conservative state: a stale repo reads BEHIND in STATUS
    until it syncs (the weekly batch) or someone probes it by hand. The fleet
    checklist now takes about 5s. Test: no verify runs and no plant is
    written, with a control that the probe still runs without the variable.
    **The integrator's miss, the same day:** while diagnosing this it ran
    currency on culture by hand, started one more probe, and stopped it
    mid-run. That left culture's `.harness/last-verify.json` reading red
    (exit 1, the planted gate firing) with no way to restore the record the
    probe had snapshotted. culture's next session will be asked to run its
    verify, which writes a true record. The plant file was removed.
    ruled-by: human (poll 2026-10-29)
106. **A ball held by us is discharged by our reply in the counterpart's slot**
    (2026-10-28, the human: "yes, draft the hook fix in autonomous", from
    Shriek's session). Some channels are split across two directories, against
    Decision 105: horde files briefs into the receiver's tree (Maw's, Scape's,
    Sluice's `integrations/hypersaw/`), and the receiver answers in horde's
    slot with `in-reply-to:` the brief. `scan_repo` read one tree, so every such
    brief read as owed forever: Shriek's session brief showed horde's
    engine-rebuild brief as `ball on us` for eleven days after the answer.
    **Built:** `scan_repo(..., peers=)` follows reply edges into the peer's slot
    for us; a reply no older than the ball-holding file, whose `ball:` is not
    us again, discharges it. The session brief, monitor and threads board pass
    the roster. Measured on the roster the day it was built: ball-on-us 36 → 21,
    15 discharges, each checked against the reply that discharged it. 8 tests
    (a red-by-design case without `peers` and four controls); governor floor
    92 → 107. **Not decided here:** whether horde should stop filing openers in
    receivers' trees (Decision 105 says it should). The scan now tolerates the
    split; it does not adopt it.
    ruled-by: human (2026-10-28, to draft; the PR is the ratification)
105. **A mailbox is keyed by correspondent name, and the provider's slot
    carries traffic both ways** (2026-10-27, the human by poll, answering
    horde brief hypersaw-018). Sluice's seq-47 notice opened a thread with
    `ball: HYPERSAW` in Sluice's own `integrations/hypersaw/` and went unseen
    by horde for three days. horde proposed moving thread-openers to the
    receiver's tree, and widening the scan beyond replies. The scan already
    read openers. The miss was the name: the session brief looked the repo up
    by folder (`horde`, renamed 2026-10-04), and siblings write to its
    correspondent name (`HYPERSAW`). Measured the same day: horde's brief saw
    3 of its 13 owed items in its own mailbox and none of the 5 in siblings'
    trees. **Built:** `ball_scan.correspondent_names` (folder plus manifest
    `name`), used by the session brief, the monitor and the threads board,
    with the seq-47 shape as a fixture and a `ball: none` control.
    **Doctrine:** INTEGRATIONS §3 says in one paragraph that the provider's
    slot carries the whole exchange, openers included, and that `<my name>`
    is the correspondent name. **Declined:** openers in the receiver's tree.
    It would split one channel across two directories, and the scan fix
    alone closes the gap.
    ruled-by: human (poll 2026-10-27)
104. **Arp and Echo are registered and stay PUBLIC; autonomous recommends
    PolyForm Noncommercial for both** (2026-10-27, the human by poll,
    answering briefs arp-001 and echo-001). Both are horde libraries created
    public by the human's choice (Echo 2026-10-19, Arp 2026-10-21), after
    Decision 88 ruled their siblings Scape and Bulwark private for now. The
    later choice reads as deliberate, so it stands. They join Tonality and
    Audiology as kept-public music devices in VISIBILITY.md. The license is
    each repo's to adopt; the recommendation follows "public → license it"
    and matches the public showcase.
    ruled-by: human (poll 2026-10-27)
103. **A private repo's name is not sensitive; its content is** (2026-10-27,
    the human, answering queue item `private-names`: "I think only content
    needs to be sensitive. Names are subject to change, and they really don't
    mean anything to anybody. I will probably tighten this up in the future
    but it isn't imperative now"). The charter line that said this repo names
    no private repos is amended to match practice: 510 mentions of 21 names
    stand. What stays forbidden in a public repo is a private repo's CONTENT,
    the class of leak the distillery had (Decision 102). **The fleet check for
    private content in public repos is deferred,** at the human's word: not
    imperative now, and the human may tighten the rule later. The
    distillery's own guard (it will not publish unless private) covers the
    one known source.
    ruled-by: human (chat 2026-10-27)
102. **The distillery is private: its public stream had published private
    repos' lessons since 2026-08-12** (2026-10-25, human ruling via poll, then
    the human's own `gh repo edit`; distillery decision 24). Found while
    opening the first daily sweep's PR (Decision 101). The distillery repo
    was PUBLIC, and the stream on its `main` carried the text of lessons from
    about 25 private repos and 9 records from local-only resume-workshop,
    whose D-005 keeps client PII off every remote. A pattern scan of those 9
    found no contact data: all 25 phone-shaped matches were ISO dates. A scan
    cannot prove an absence, and the names and lesson text were public either
    way. **Nothing from the 2026-10-25 sweep was pushed before the flip**: the
    sweep holds its push for a week, and the integrator checked visibility
    before opening the backlog PR. That check was not in the design. Designing
    the publish path without asking where it published was the integrator's
    miss, caught one step before it shipped. **Built:** the distillery's
    `daily.publish` now holds unless GitHub confirms PRIVATE, and an
    unreadable visibility counts as public (its PR #7). What was public for
    ten weeks may have been seen or cached; nothing recalls it.
    **The wider question, raised and not acted on** (queue item
    `private-names`): the leak gate looks for home paths, and nothing checks
    whether a public repo publishes a private repo's CONTENT. Counting
    private-repo NAMES in public repos found 510 mentions of 21 names in this
    repo's own files, against its charter line "Nothing here names private
    repos". Public horde names its private FX modules 2,699 times. Whether a
    name is sensitive, or only content is, is the human's call.
    ruled-by: human (poll 2026-10-25)
101. **The distillery sweeps itself daily: started by a session-start hook,
    written in its own worktree, delivered as one PR a week** (2026-10-25,
    human rulings via poll: "Session-start hook", "One PR a week", "Me, now,
    as PRs there"). The human noticed the distillery had never run on its
    own. The record agreed: the ingest was built and gated on 2026-07-11, a
    daily sweep was ruled on 2026-07-10, and the stream was last written on
    2026-08-18. A trial run on a copy found 176 lessons from 26 projects
    waiting. Three things had blocked automation:
    - its own Decision 10 required a writer lock before any automated writer,
      and none was built;
    - launchd cannot read ~/Documents (Decision 42);
    - nothing said how automated appends reach the committed stream when
      merges are the human's.

    Built in distillery (its PR #5, decision 23): the lock, and `bin/daily`,
    which ingests once a day in a worktree outside ~/Documents and publishes
    through `act`. One PR opens when the oldest unpublished sweep is a week
    old, and later days push into it. Its first real use exercised `act
    push`'s path for repos without the 2.9 tree fingerprint. Built here: the
    hook, which starts `bin/daily` detached and costs nothing on a day it
    already ran. The hook joins `~/.claude/settings.json` after both PRs
    merge; picking it in the poll was the approval for that settings change.
    **Next:** D3, the analyst. Until it exists the distillery collects lessons
    but does not learn from them.
    GATE-CHANGE: `verify` hook-tests floor 8 to 11. A new hook, with tests.
    ruled-by: human (poll 2026-10-25)
100. **New Mindlathe plugins take the AU manufacturer code `Mndl`; every
    plugin that already declares a code keeps it** (2026-10-17, human ruling
    via poll, answering horde's brief hypersaw-017). horde asked for a fleet
    code derived from the name, as the human had asked in horde. Checking the
    brief's facts turned up one it got wrong. It said no sibling declares a
    code, but the fleet already carries THREE: `LfTk` (horde, Sluice,
    SWARM-FX, the horde 2 preview), `Lftk` (six JUCE plugins) and `Mrph`
    (Morphos). Codes are case-sensitive, so the two Lifted Truck spellings
    are two manufacturers to a host. Nine of these plugins are installed on
    this machine (read from `auval -a`), so the human's own sets bind to them.
    For a JUCE plugin the code also feeds the VST3 class ID, so the frozen
    identity is wider than AU. Hence the rule keys on "already declares a
    code", not on "released": a public release is not the only thing that
    binds a session. horde 2 is a new identity (a new CLAP id, ADR-235, and a
    separate component from the installed preview), so it takes `Mndl`
    without orphaning anything. Recorded in `doctrine/CONVENTIONS.md`
    §Audio plugins. Not verified: whether another vendor uses `Mndl`. Apple
    keeps no public registry to check, and a collision matters only together
    with the same subtype.
    ruled-by: human (poll 2026-10-17)
99. **The plan map's first instance is autonomous itself; format `kit.plan/0`
    is a draft, open to horde's objection** (2026-10-17, integrator, at the
    human's request: "Please run a plan map yourself for autonomous").
    `kit/plan/plan.py` builds `PLAN.md` and `plan-map.html` from one
    `parts.json` and one `queue.json`, and checks them headless in
    `./verify fast`: records exist, the graph is acyclic, the views are fresh,
    every status cites a record, code paths exist. Each check has a must-fail
    control. Autonomous's plan holds 49 parts, every status cited, and 6
    decisions waiting on the human, which is Decision 90's queue in its first
    form. **What the map found on its first run, stated, not acted on:** the
    ROADMAP's current-phase marker still points at C0, while every phase built
    since 2026-08-17 runs in parallel tracks, so the stated spine (P0 to P4)
    has not moved; K4 is closed though it cites the unbuilt K2 as a
    prerequisite; the live landscape audit is filed under Deferred; T2's
    declaration form is the decision queue. Two of these are now queue items
    for the human (`c0-spine`, `t2-queue`), and none changed a status. **A
    design change from horde's map:** the critical path counts cited edges
    only. On the first run an inferred edge decided it, which let the plan's
    own guess choose what was critical. **Order:** this moves ahead of what
    response-017 promised (schema first, then building), because the human
    asked for the map today. The module stays draft, offered to no other
    repo, until thread plan-map has had its say (response-018).
    GATE-CHANGE: `verify` gains `plan-tests` and `plan-check`. Both add checks.
    ruled-by: integrator (at the human's request)
98. **Phase A0 built: `kit/act/`, kit 2.10.0; the next batch runs through it**
    (2026-10-17, integrator, building what Decision 96 ratified). `act push`,
    `act pr-open`, `act pr-close` and `act batch`. Each refusal is a pure
    contract with the incident that earned it written beside it, and each is
    a planted case in `kit/act/test_act.py`. Seven mutations of the contracts
    each fail the tests. **The ratification's batch gate is met:**
    classifying the live fleet with the 2026-10-12 plan sorted every repo the
    way that run recorded, with zero mismatches. The comparison had to use the
    per-repo kinds printed when that batch finished: the script and its
    results file were gone from the scratch folder within the week. That is
    the proposal's point, made by the evidence. **Two design calls, stated
    for objection.** (1) A repo with no `./verify` may push: the contract says
    "no oracle" in its reason, and does not refuse. Refusing would push agents
    back to the raw path, and writing a record for a verify that never ran
    would bless bytes nothing judged. (2) The deny-rules step adds the
    denies only where a `.claude/settings.json` already exists. Creating
    settings is a larger change, which the closing-gate step makes only under
    Decision 92. The next batch's plan is `kit/act/plans/2026-10-19.json`. It
    supersedes the 2026-10-12 PRs still open, so each repo gets one PR.
    GATE-CHANGE: `harness/.claude/settings.json` (5 deny rules added),
    `.claude/settings.json` here (deny rules added, including direct pushes to
    `main`), `verify` (new `act-tests` gate), `kit/currency.py` (the 2.10.0
    requirement). All four add checks; none removes one.
    ruled-by: integrator (building Decision 96)
97. **horde's plan map becomes an opt-in kit module, designed together with
    the decision queue after Phase A0** (2026-10-17, human rulings via poll,
    answering brief hypersaw-016). horde keeps a plan of record and a map of
    its parts, each part citing the rows and ADRs that govern it, with five
    self-checks. It asked the kit to generalize it. **Placement:** an opt-in
    module in the kit, offered by `/spinup` for multi-part projects and
    drafted by `/retrofit` on request. Rejected: required in every repo (a
    parts graph is ceremony for a single-purpose tool) and a separate skill
    outside the kit's versioning. **Freshness:** the plan shows how many rows
    and decisions landed since it was last verified, and nothing turns red at
    first; a threshold earns blocking later (Decision 84). **Order:** with the
    decision queue, after A0. The plan's "open human decisions" list IS the
    queue of Decision 90, so the queue file becomes its source and the map
    links to it, rather than two designs that drift. The integrator's
    leanings, stated in the reply and open to objection: a JSON source, and a
    plain-paths code layer before any loupe adapter. horde's rule that a part's
    status changes only with a cited record is adopted. It is Decision 87's
    `ruled-by:` idea carried to plan parts.
    ruled-by: human (poll 2026-10-17)
96. **Outward actions go through harness-owned commands: Phase A ratified,
    A0 before the decision queue, and this repo is PRs only** (2026-10-16,
    human rulings via poll on `briefs/2026-10-16-harness-owned-actions.
    proposal.md`). The human asked whether "agents aren't allowed to call
    tools themselves; build the tool call contract into the harness" should
    be implemented here. The answer is the proposal's: Claude Code already
    mediates every call, so the principle is read as ending AMBIENT authority
    for the few actions that leave the working tree. Push, open a PR, close a
    superseded PR, a fleet batch and a mailbox filing each get a tested
    command in `kit/act/`. Reads, builds, tests and local edits stay free.
    The record behind it: six incidents in a week, each a check that lived in
    nobody's code, the largest being 49 PRs opened from a scratch-folder
    script. **Rulings:** (1) the observe hook installs globally on this Mac
    (the human approves the settings change by this ruling, applied after
    merge); (2) this repo is **PRs only**, matching what every change here
    did this fortnight, so the charter's direct-push line is retired and
    `act push` has no exception; (3) deny rules for `gh pr merge` and for
    repo edit and delete ship in the next kit batch. "Merges are the human's"
    was prose, and the template's deny list did not include it; (4) A0 comes
    first, so the next fleet batch runs from tested code, then the decision
    queue. **Limit, stated:** until A3, a command-text hook is best effort,
    and the wall is a shell with no credential.
    ruled-by: human (poll 2026-10-16)
95. **The weekly batch carried kit 2.8.0, 2.9.0 and 2.9.1 to the fleet, and
    did the mechanical half of the closing-gate retrofit with it**
    (2026-10-12, human rulings via poll: "Everything mechanical" and "Close
    them as superseded"). A kit-files-only batch would have left every repo
    with a closing gate or a `./verify` reading behind on 2.9.0, so the batch
    also made the two changes that need no judgement, each anchored and never
    guessed: a closing gate byte-identical to the old template is replaced by
    the shim (25 repos); a repo with a `./verify` and no closing gate gets the
    shim and two Stop entries in its settings (19 repos). Anything else is
    named in that repo's PR and left alone: two repos carry their own variant
    of the gate, and one gitignores its settings file. **Result:** 49 PRs,
    one per repo, each opened only after the kit gates passed on the branch,
    the shim ran, the wiring check passed and the repo's own `./verify fast`
    was green or equally red before and after (45 green, 2 with no verify, 2
    already red). The 37 kit 2.7.0 PRs still open from 2026-10-05 were closed
    as superseded, each with a link. One repo's push was blocked by its own
    pre-push build, for the dependency pin already filed in its mailbox; its
    gate was not bypassed. 29 roster repos have no remote and 2 were already
    current. **What changes for a repo that gained a gate:** a session there
    is now blocked once from ending while its last `./verify` is red. That is
    Decision 92's point, and each of those PRs says so. Merges are the
    human's.
    ruled-by: human (poll 2026-10-12)
94. **Kit 2.9.1: the tree fingerprint keeps the index's own time, closing a
    silent allow horde found in a day** (2026-10-11, integrator, answering
    report hypersaw-014). The fingerprint copied git's index with a plain
    `cp`. The copy's new timestamp switched off git's re-read of entries as
    new as the index, so a same-size edit made in the same second git
    recorded the file left the fingerprint unchanged. Reproduced here, 8 of 8
    missed. horde's one-word fix (`cp -p`) is adopted; 0 of 8 after. The
    lesson is about the tests, not the word: 41 rows, three controls and
    twelve mutations all passed, because none arranged the clock. A property
    that depends on timing needs a test that sets the timing up and checks it
    held, or it is tested by luck. The new test does both and fails if it
    cannot. Found by the pilot repo, which is what a pilot is for, and before
    the fleet batch, so no other repo ran the faulty version.
    GATE-CHANGE: `kit/vendor/kit-gates.sh` `kit_tree_hash`, `cp` to `cp -p`.
    Stricter: it removes a false pass.
    ruled-by: integrator (fix to a shipped gate; horde's report and measurement)
93. **This machine's GitHub token covers all repositories, with its
    permissions unchanged** (2026-10-11, human ruling via poll, then
    confirmed in chat: "I'm comfortable with showing all repos"). The token
    had been narrowed to 32 selected repositories during horde's security
    work, and the integrator's fleet checks and kit-sync PR batches then
    covered only those. 29 roster repos were unreachable, among them three
    with open threads here. The human was told before choosing that there is
    one GitHub login per machine, read by every session and sub-agent, so
    widening it for this role widens it for all of them, client-confidential
    repositories included; and that a second token used only by this repo's
    sessions was the alternative. Chosen: all repositories, because new repos
    are then covered without a token edit. What still limits an agent is the
    token's permission list, which the human owns and which a token cannot
    report about itself. Verified after the change: 67 repositories visible,
    all 53 roster repos with a remote among them. First full run of the fleet
    checks: no new landing findings, no default branch with red CI, and 37 of
    the 47 kit 2.7.0 PRs opened on 2026-10-05 still open.
    ruled-by: human (poll 2026-10-10, confirmed 2026-10-11)
92. **Two rulings that follow from Decision 89: a repo with a `./verify`
    must carry the closing gate, and the clean-branch rule is decided on a
    week of data** (2026-10-10, human rulings via poll). **Required where
    verify exists.** Measuring for Decision 89 showed 50 of 82 roster repos
    with no closing gate; 20 of them have a `./verify`, so a session there
    could end on unverified work with nothing to say so, and currency had
    never asked for one. The requirement checks that the Stop hook actually
    reaches the kit's gate (the shim hands off, and `settings.json` runs the
    shim), because a shim nothing invokes is a gate that never runs. The 30
    repos with no `./verify` read n/a: they are the standing retrofit backlog
    (Decision 68) and marking them behind twice adds nothing. Rejected:
    requiring it everywhere, and leaving it optional. This repo was one of
    the 20; it now carries the shim and a `.claude/settings.json` with the two
    Stop entries, observing like every other repo. **Clean, pushed, never
    verified here.** A session on a branch that is fully committed and pushed,
    in a checkout where verify never ran, blocks today, as horde built it.
    Letting it stop would rest on CI, and `verify full` runs only locally.
    Ruled: keep it as it is in horde, read the `clean` and `pushed` fields of
    a week of observe events, then rule on numbers.
    GATE-CHANGE: `kit/currency.py` gains the `closing-gate` requirement
    (stricter); `.claude/settings.json` and `.claude/hooks/stop-gate.sh` are
    new in this repo.
    ruled-by: human (poll 2026-10-10)
91. **horde's P0 security report adopted into the method: its catalogue
    shape is the schema's starting point, and four lessons become rules**
    (2026-10-10, integrator, under Decision 85, which said to build the schema
    from what the first instance needed; report hypersaw-008). Adopted in
    `kit/security/README.md`: (1) a gate counts as coverage only if `./verify`
    or a CI workflow is PARSED and found to invoke it. horde's lead, writing
    from memory, counted a validator only a human runs. (2) An `approved:`
    field cannot tell a human from an agent, and the method now says so. The
    decision queue (Decision 90) is where an approval an agent could not have
    typed would come from. (3) Parallel lanes need an integration pass that
    runs every new gate against every other lane's output. (4) A committed
    generated report breaks parallel PRs: generate on demand, or stack the
    producers and check where a stacked PR landed. The landing check
    (Decision 90) is that check, automated. horde's fifth item, a finding
    about inbound mailboxes, arrives as its own brief.
    ruled-by: integrator (under Decision 85)
90. **Observability is built as extensions of what exists, in this order:
    verify receipt and landing check now, decision queue next, run ledger
    after horde pilots the first two** (2026-10-10, human rulings via poll,
    answering brief hypersaw-010). horde listed a week of events nobody could
    see at the time: stalled agents, a PR merged to a dead branch, CI green on
    47 of 74 oracles, a parity gate green on an empty corpus. **Built (kit
    2.9.0):** the receipt (`gate`, `record`, `governor/receipts.py`, a line in
    the session brief) and the landing check in `algedonic.py`. A "fewer cases
    than the run before" comparison was built and removed the same day: a drop
    showed for one run and then became the new normal. The floor
    (`gate --min-cases`) does that job and fails the run. **Ruled for the queue:** one small
    committed file per repo lists what is waiting on the human, each item with
    a recommendation, the date raised and what it blocks. An item leaves the
    file when ruled, and DECISIONS.md stays a record of rulings only. A third
    board renders the roster's items oldest first. **Run ledger, deferred:**
    the hooks reference (read 2026-10-10, not tested here) documents agent id,
    type, model and duration on SubagentStart, SubagentStop and the Agent
    tool's PostToolUse. It documents NO run-total token count on any hook, and
    none at all for a background launch, so cost per dispatch has to come from
    Claude Code's telemetry export. A brief's hash is a position, not content,
    and is acceptable in the central log. Scope globs are not a field anywhere
    and would need a convention horde should propose. **Found while building:**
    the landing check's first run flagged 49 lines, 46 of them noise. Asking
    whether the PR's HEAD reached the default branch (horde's wording) and
    printing one line per branch left 3. And the `gh` credential on this
    machine is now a fine-grained token that sees 32 repositories, so every
    local `gh`-based sweep and any kit-sync PR batch covers only those. That
    scope is the human's to set.
    GATE-CHANGE: `kit/vendor/kit-gates.sh` (`gate`, `record` writes `tree` and
    `gates`) and this repo's `verify` (suites wrapped, each with a floor).
    Both add checks; neither removes one.
    ruled-by: human (poll 2026-10-10)
89. **The closing gate becomes kit-owned and judges the tree by an exact
    fingerprint; the new test observes fleet-wide for a week while horde
    blocks** (2026-10-10, human rulings via poll, answering brief
    hypersaw-009; kit 2.9.0). horde found that the Stop gate could be passed
    without `./verify` ever running, and it reproduced here on the template: a
    shell edit with no record, and a shell commit after a green record, both
    exit 0. The gate trusted a marker only two tools set. **Kit-owned**,
    because it was a project-owned copy in 32 repos, the shape the leak gate
    had before it drifted into ten implementations. **Fingerprint, not file
    times:** horde's fix compares modification times and cannot see a
    deletion. `record` now stores a hash of the working tree as content and
    the gate recomputes it, so deletions are seen, an edit reverted to the
    verified bytes passes, and verify-then-commit passes. **Observe first**
    (Decision 84): repos with no remote or a non-`main` default branch are
    where a false block is likeliest, and the table covers both, but a table
    is not a week of real sessions. horde opts in to deny through its shim.
    **Answer to horde's question 3:** yes, `gate-change.py` covers that hook.
    The log shows horde's edit as a would-deny at 11:46Z, and under the rule a
    GATE-CHANGE line was due. Nothing blocked because the gate observes.
    **Reviewed before commit** by a fresh-context critic (same lineage, so
    one more read and not an independent one). It reproduced four defects that
    would have made deny wrong: a stale record blocked a session that had only
    pulled; a record made invalid by `cases=007` read as green; the gate ran
    from the session's current directory; a failed `git add` fingerprinted the
    old index. All four are fixed, the table grew from 25 rows to 41, and
    eleven mutations of the gate each fail it. One rule is kept as horde built
    it and is open for the human: a clean, pushed branch that was never
    verified in this checkout blocks. Each observe event records `clean` and
    `pushed`, so that rule can be judged on a week of data.
    **Three things this exposed, none fixed here.** (a) `gate-change.py` has
    the same blind spot it was asked about: it fires on Edit and Write only,
    so a shell edit to a gate file is not logged. The close-time check
    belongs in O1 (gate files changed since the session opened, with no
    GATE-CHANGE line). (b) **50 of 82 roster repos carry no closing gate at
    all**, and currency never required one. Whether it becomes a baseline
    requirement is the human's call. (c) 30 of the first week's 46
    gate-change events were filed under worktree folder names; fixed here
    (`fleet_events.repo_name`), and most of the 46 were ordinary additions to
    `verify`, which is evidence for that gate's own flip review.
    GATE-CHANGE: `kit/vendor/stop-gate.sh` (new), `harness/.claude/hooks/
    stop-gate.sh` (now a shim to it), `kit/hooks/gate-change.py` and
    `fleet_events.py` (repo label only). The two existing Stop tests keep
    their authority; the third is added in observe.
    ruled-by: human (poll 2026-10-10)
88. **Bulwark (formerly Dynamite) and Scape registered; both ruled private
    for now** (2026-10-08, human ruling via poll, answering briefs
    dynamite-001 and scape-001). Both are horde FX libraries spun out like
    Sluice and MAW, and both were created PUBLIC with no LICENSE. VISIBILITY.md
    makes novel music devices private by default and says a public repo must
    carry a license. Asked to choose between keeping them public under a
    license and flipping them, the human said "we should probably switch both
    temporarily to private". The word *temporarily* is recorded: this is a
    hold that keeps the patent and licensing options open, not a final call.
    The flip itself is the human's act (charter). Dynamite was renamed Bulwark
    before this reply. The thread keeps its id `dynamite-001`, because ids are
    frozen, and its file moves to `integrations/bulwark/`, where Bulwark's
    next brief will land.
    ruled-by: human (poll 2026-10-08)
87. **Structural Caution conflicts (b) and (c) ruled: no bookkeeping denies,
    and unsigned decisions notify rather than block** (2026-10-08, human
    rulings via poll, as recommended in
    `briefs/2026-09-26-structural-caution.response.md` §3). **(b)** Both
    proposed denies are dropped: blocking the first write until a wake-up
    marker exists, and blocking writes while another session is open. O0's
    hooks write and close session records themselves, so an open record now
    means a crash, and a crash elsewhere must never block work here. Stale
    records accrue to the dashboard and are told to the next session in that
    repo. This keeps the 2026-08-17 rule that a session never blocks on
    bookkeeping. **(c)** `git push` is never denied, because pushing is how
    work reaches review (Decision 66). Instead every decision from this one
    on carries a machine-readable last line, `ruled-by: human (…)` or
    `ruled-by: integrator (…)`. O1 counts the ones with no human ruling, and
    past the threshold O2 notifies the human. Entries before Decision 86 are
    not backfilled: their prose says who ruled, and a guessed marker is worse
    than none. All five Structural Caution conflicts are now ruled.
    ruled-by: human (poll 2026-10-08)
86. **K6 ships observing: the contract check rides `kit_integrity` in every
    repo, and reports instead of blocking until it earns deny** (2026-10-08,
    human ruling via poll; kit 2.8.0). Decision 82 made K6 wait for Orrery,
    Lathe and unified-pm to answer their notices, due 2026-10-05. None has
    had a session since 2026-08-28, so the silence is dormancy, not
    disagreement. Shipping in observe mode, the Decision 84 path, removes the
    wait without letting the gate fail a repo nobody is looking at. Each repo
    sees the would-fail line the next time a session runs verify there. The
    check lives inside `kit_integrity` because every verify already calls it
    by name, and a new function would need 70 project-owned files edited.
    Measured at release: 3 of 6 composites pass. Orrery and unified-pm lack a
    version line. **Lathe's `composite.contract` is a prose sentence naming
    Orrery's file, not a path.** That is exactly the "the gate is wrong for
    our shape" answer Decision 82 invited, so the flip to deny waits for
    Lathe's answer as well as a clean week. Ships in the weekly batch on or
    after 2026-10-12 (Decision 68).
    ruled-by: human (poll 2026-10-08)
85. **The fleet adopts a security method: inventory trust boundaries,
    catalogue vulnerability × surface pairs, guard each one with a guard proven
    to fire, pentest independently — housed in `kit/security/`, domain packs
    beside it, audio plugins first** (2026-10-05, human rulings by poll on
    horde's brief hypersaw-005, all four as recommended). The human opened it
    in horde: "I haven't nearly enforced enough security measures over the life
    cycle of this build … I'm not an expert in this matter and will need you to
    guide me to best practices", and asked for the method to live here for the
    whole fleet. Rulings: (1) **location** — `kit/security/` holds the method,
    catalogue schema, coverage gate, drill harness and templates; DOCTRINE gets
    one line (it sat at 8,840 of 9,000 bytes); `governor/REPO-HYGIENE.md` stays
    the leak and secrets spec. (2) **packs** — in `kit/security/packs/`,
    versioned with the kit, the audit loop carrying a finding in one project up
    to its pack. (3) **gate scope** — `security_coverage_check` is required for
    repos that ship binaries to others or parse untrusted input, opt-in
    elsewhere, and enters observe-first (Decision 84). (4) **pentest floor** —
    independence means a different model family AND prompt lineage; a human
    expert or public disclosure path before any binary ships to strangers;
    triggered by change, with a quarterly floor. The method is adopted from
    the brief nearly verbatim; its strongest idea is the one this repo keeps
    relearning — every guard ships with a planted case that turns it red, and
    re-runs it, because a guard can rot and stay green. Kit deliverables are
    ROADMAP Phase S; horde runs the method first (its B446 P0) and reports
    what it gets wrong. The audio pack seed is unverified until that pass.
    Same day, from horde's brief hypersaw-004: kit 2.7.0, the leak gate sees
    the dash-encoded home path (CHANGELOG).
84. **Gates earn the authority to block, one at a time; O0.5's three gates
    ship in observe** (2026-09-28, human ruling by poll, resolving Decision
    78's open question (a)). Every gate starts by logging `would-deny`; after
    it has fired correctly on a planted case and run a clean week, a PR with a
    signed `GATE-CHANGE:` decision flips it to `deny` in the versioned
    `kit/hooks/gate_modes.json`. Every block names the fact that lifts it, and
    the agent can produce that fact itself (run verify, write the rationale),
    so no block waits on the human; destructive git stays a hard permission
    rule, outside this ladder. Built the same day, all in observe, all logging
    to `~/.claude/fleet/events.jsonl` (outside every repo, beside the O1
    snapshot): `hook-selftest.py` (SessionStart — a configured kit hook whose
    script is gone is named once instead of silently doing nothing, the
    install shape the Structural Caution packet caught in our own O0 hooks);
    `config-guard.py` (ConfigChange — `disableAllHooks`, or a drop in kit
    hooks); `gate-change.py` (PreToolUse — editing `./verify`, `.kit/`, hook
    scripts, settings or thresholds without a `GATE-CHANGE:` line added to
    DECISIONS in the working tree). Seven tests, wired into `./verify fast`.
    Still open from Decision 78: (b) the bookkeeping denies and (c) unsigned
    decisions vs push — proposed in chat 2026-09-27, not yet ruled.
    GATE-CHANGE: this repo's `./verify` gains `test_oversight_hooks`, and
    `kit/hooks/` gains three observe-mode gates.
83. **A thread is a shared id OR an explicit reply edge; an explicit answer
    discharges the ball even when it says `ball: none`** (2026-09-28,
    integrator, FOUNDATIONS brief foundations-002). `ball_scan.scan_repo`
    grouped files by `id:` alone, so a reply carrying its own id opened a new
    thread and the original read unanswered forever: FOUNDATIONS measured 27
    false balls on itself burying one real item for six weeks. Edges now:
    `in-reply-to:` / `answers:` naming another file's id or filename, and
    `answered_by:` naming the answer (all already written by the fleet — 161
    uses). Not edges: `thread:` (a topic label spanning distinct threads) and
    `re:` (prose). An explicit answer to the ball-holding file discharges it
    even at `ball: none`; an unlinked `ball: none` note still moves nothing, so
    the FYI-masking rule stands. Guards: a reference to a file's own id is not
    an edge, and an id naming several files resolves to the thread's first
    (without this, HYPERSAW's ack "answered" a file filed six weeks later and
    a genuine FOUNDATIONS obligation read discharged); same-day order is causal
    from the edges before mtime. Measured across every mailbox: owed 43 → 16,
    overdue 4 → 2; FOUNDATIONS owed 28 → 2, both standing by their own text.
    Deferred: `frontmatter_lies`, a blocking gate, still groups by id — widening
    it is its own measured change.
82. **foundations-001 closed: the contract-version gate LANDED on
    2026-08-09 (Decision 43); what never happened was distribution — it is
    vendored in the next weekly kit batch, after the three composites that
    fail it have been told** (2026-09-28, integrator, answering FOUNDATIONS'
    correction-foundations-001-ball.md). FOUNDATIONS wrote that the gate was
    accepted and never landed, citing "#37" (which is library-entry.2). The
    record says otherwise: `kit/gates/contract_gate.py`, Decision 43, and our
    response-002 said so the same day. But the correction's substance holds:
    the gate predates 2.4.0 vendoring and is not in `.kit/kit-gates.sh`, so
    only repos that wired it by hand run it. Measured across the five composite
    repos: FOUNDATIONS and refraction-bench run it and pass; Orrery, unified-pm
    and Lathe do not run it and all three FAIL it — Orrery on the exact gap
    Decision 43 named as its evidence seven weeks ago and never delivered to
    Orrery (LIBRARY L0019). Action: notices filed in those three repos'
    mailboxes today (respond-by 2026-10-05); the gate joins the vendored script
    in the next weekly batch (Decision 68) so every composite runs it; Lathe's
    reply decides whether a consuming composite whose contract is its
    provider's needs the gate at all. Rejected: declining the gate as a
    one-origin practice (the integrator's first recommendation, withdrawn —
    built on the correction's premise, and contradicted by Decision 43's
    empirical second consumer); switching it on fleet-wide today (turns three
    repos red with no warning).
81. **CI is required only where there is a remote; a general per-repo
    exemption from kit requirements is deferred; ungated CHANGELOG actions are
    now listed, not left invisible** (2026-09-28, integrator, from
    resume-workshop's retrofit-2.6.4 notice; kit 2.6.5, tool-only).
    Resume-workshop is local-only by its own ratified D-005 (client PII), so
    "CI workflow" could never be met, and the notice asked for a declared
    exemption mechanism. The narrower fact: a workflow mirrors what gets
    pushed, and a repo with no remote pushes nothing — `monitor.py` has always
    scoped NO-CI that way, `currency.py` did not. So the requirement kind is
    now `ci-if-remote`: n/a only when git POSITIVELY reports a repo with zero
    remotes (a folder git cannot read keeps the requirement), rendered and
    listed as n/a even when CURRENT. Two repos affected (resume-workshop,
    showcase). Deferred, not rejected: a declared per-repo exemption, because
    anything a repo can write to switch a requirement off is a gate that can be
    switched off — that is the human's policy call, and one case is not yet a
    pattern (Decision 73's independence rule). The same notice found that
    2.1.0's `## Mailbox` charter section, having no requirement row, is
    invisible: twelve repos lack it and read CURRENT, so no retrofit would ever
    point at it. `monitor.py` now lists it at INFO (never a gate — 2.1.0's own
    reason stands), and `/retrofit` states that ungated entries carry actions
    the checker cannot show.
80. **The brand is one name in every new form: "Mindlathe" displayed,
    `mindlathe` lower-case, `com.mindlathe.<plugin>` for new bundle IDs and
    CLAP ids** (2026-09-27, human: "I've decided I prefer the single name").
    Decision 79 had already made the displayed name one word; what remained
    two-part was the prefix CONVENTIONS prescribed for new plugins,
    `com.mind-lathe.<Plugin>`. Existing identifiers are untouched, hyphen or
    not: Sluice's frozen `com.mind-lathe.sluice` (its CLAP id derives its VST3
    class ID), horde's `com.lifted-truck.hypersaw`, and every shipped bundle
    ID. `mind-lathe` remains the name of the website repo, which is a repo
    name, not the brand. Rejected: renaming shipped identifiers for
    consistency (orphans saved sets for a string no user sees).
79. **The Ableton browser vendor is "Mindlathe" across the installed fleet;
    the integrator made the change in seven idle plugin repos as a ONE-TIME,
    human-granted exception to writes-stay-home** (2026-09-27, human request
    "switch the developer name in the Ableton browser from Lifted Truck to
    Mindlathe"; route chosen by poll: exception for idle repos, relay prompt
    for the two with residents mid-work — HYPERSAW, 16 uncommitted files on
    main; Sluice, a live session, which had already shipped "Mindlathe" under
    its own D-089). How the exception was kept honest: every edit on a fresh
    branch in a separate worktree from `origin/main`, never touching a
    resident's working tree or branch; one display field per plugin
    (`COMPANY_NAME`), plus `BUNDLE_ID` pinned where JUCE had derived it from
    the company name (AURICLE, Orrery); each built Release from its worktree
    reusing the resident's own dependency sources; installed only after the
    old bundles were backed up; VST3 class IDs and AU codes compared
    byte-for-byte against a pre-change snapshot; one PR per repo for its
    resident's record and the human's merge. Result, same day: 7 repos, 12
    installed bundles (AURICLE, CATENA, EDGEWISE, Morphos, Orrery, TRIBOS,
    curvsynth), every VST3 class ID and AU code identical before and after,
    all five AUs passing `auval`, the replaced bundles kept at
    `~/.claude/plugin-backups/2026-09-27-before-mindlathe/`. HYPERSAW got a
    brief in its mailbox (`integrations/autonomous/brief-002-vendor-mindlathe.md`,
    four display fields, the frozen CLAP ids named), and its lead session
    shipped it the same afternoon (horde PR #794; AU triples unchanged, `auval`
    passing, class ID shown to derive only from the untouched CLAP id; noted
    that parked SWARM-FX's bundle ID moved because a five-week-stale install
    was rebuilt against the current clap-wrapper, not because of the vendor
    edit). With Sluice's own D-089, every installed plugin now reads
    "Mindlathe"; what remains is the human's Ableton rescan. Spelling: "Mindlathe", one word,
    superseding CONVENTIONS' "Mind Lathe" — the human's spelling, the org's,
    and Sluice's. Not a precedent: a session may not cite this to edit another
    repo on its own judgment; the next cross-repo change goes through the
    mailbox unless the human grants another exception by name.
78. **The Structural Caution packet is folded into Phase O as one plan; three
    of its conflicts with rulings on record are open for discussion, not
    decided** (2026-09-26, human ruling by poll on the unified plan; the
    other three questions answered "let's discuss"). Packet:
    `briefs/2026-09-26-structural-caution.md`; triage:
    `….response.md`. Phase O now runs O0 (done) → O0.5 gates on the gates
    (SessionStart hook self-test, ConfigChange guard, `GATE-CHANGE:` token
    rule, per-repo JSONL event log) → O1 engine + budgets + thresholds file →
    O2 delivery + interrupts → O3 setpoint audit (weekly, fresh context,
    three-list diff) + monthly regulator review → O4 both dashboards, empty
    when healthy → O5 HALT. What the packet adds that Decision 77 lacked: a
    check on the system's own reference drifting (setpoint audit), a gate on
    the gates, and the rule that a mechanism must not be skippable by
    forgetting, must not need judgment to evaluate, and must be silent when
    healthy. **Open, pending discussion:** (a) blocking at launch vs Decision
    77's report-only; (b) the two bookkeeping denies (first write until a
    wake-up marker; any write while other sessions are open) vs the
    2026-08-17 rule that a session never blocks on bookkeeping; (c) unsigned
    decisions denying `git push` vs Decision 66. O0.5's guards wait on (a);
    nothing blocking is built until it is ruled. Verified the same day
    against the raw hooks reference: every blocking claim in the packet holds,
    with two refinements — `TaskCompleted` fires only for task-list work, and
    Stop hooks are capped at 8 consecutive continuations by default.
77. **Session oversight, VSM-shaped, is ratified: start and end hooks keep
    each session's record, a deterministic engine checks every live session
    against the whole system, each session is told only its own drift, and
    two dashboards read one snapshot** (2026-09-26, human ruling by poll on
    `briefs/2026-09-26-session-oversight.proposal.md`: design as proposed;
    authority REPORT-ONLY at launch; dashboards BOTH a standalone app in this
    repo and a fleet page in LifeOS — the human's amendment to a
    one-or-the-other option; global hooks installed by the integrator after
    the O0 merge). The three chat asks it answers: a dashboard outside the
    Claude app, boundaries that need no manual command, and automated
    oversight over active sessions. VSM mapping: sessions are S1; collision
    and sync signals delivered through the prompt hook are S2 (stigmergic —
    every signal is a file a hook reads, so Decision 73's line on live
    messaging holds); `governor/oversight.py` is S3\*, reading trees,
    records and event logs, never an agent's account of itself; threshold
    findings are algedonic; the human at the dashboard is S3. No model in the
    checking path. Phases O0 (hands-off boundaries) → O1 (engine + snapshot,
    one planted fixture per check) → O2 (in-session delivery, deduped) → O3
    (both dashboards; artifact boards and `fleet-boards` retire) → O4
    (escalation; HALT armed only by the human), each gated on a week the
    human judges. Rejected: an agent as overseer (a monitor the agent can
    reach is not a monitor, Decision 73); halting on alarms at launch (a false
    positive stopping real work before noise is measured); a launchd-served
    dashboard reading `~/Documents` directly (TCC, Decision 42) — the
    snapshot lives under `~/.claude/` for that reason. O0 shipped the same
    day as kit 2.6.4.
76. **K5's first routine: the boards republish on a cadence from a local
    scheduled task, deterministic code decides what changed, and a board
    counts as published only after the publish is confirmed** (2026-09-26,
    human chose the cadence by poll: every 3 hours, 9:00–21:00 local).
    Mechanism: `kit/session/boards.py` renders both boards, compares each to
    its own marker with the page's clock (and, for the Session Board, row
    ages) stripped, writes pages only for boards that changed, and logs every
    run to the registry's `boards.log`; the scheduled Claude session only
    performs the publish the script names — the AI/deterministic boundary
    applied to bookkeeping. **Confirm-after-publish** was forced by the first
    live run: recording the digest at render time left a failed or forgotten
    publish reading as published forever, which is silent staleness; now a
    forgotten confirm costs one redundant republish, the safe direction.
    **Where it runs:** the Claude app's scheduled tasks on this Mac. Rejected:
    GitHub Actions (cannot publish an artifact), a cloud routine (cannot see
    this machine's registry or sibling working trees, which are what the
    boards show), launchd (lost `~/Documents` access, Decision 42). "On merge
    touching `integrations/`" is delivered as "within one tick of any mailbox
    change": there is no inbound path to this machine, and the page says so.
    The three session commands now publish through the same script, so there
    is one publishing path. Known limits, stated: runs only while the app is
    open; the task's model is the app default, since the scheduling tool
    cannot pin one — a scout-class job under the routing tenet, so the human
    may set it lower in the app. Gate: one week of runs the human actually
    read, measured by the human, not asserted by the log.
75. **/wakeup runs a repo's routine auditor when its last report is stale;
    the dirty-marker hook ignores writes outside the repo** (2026-09-19,
    HYPERSAW's harness-kit thread — notice B158, brief hypersaw-003 — adopted
    as filed; kit 2.6.3, tool-only). The audit finding that earned the step:
    13 regression checks built, green, and never wired into `./verify`, two
    guarding shipped defects — debt no oracle sees because nothing was
    weakened, only never strengthened. Cadence hangs off the session-open
    routine, by STALENESS (default 7 days, manifest-overridable), not off a
    calendar nobody reads: the human's own framing, "worth telling autonomous
    since it isn't a terrible idea for every repo." The auditor charter does
    not enter the kit: one repo's sweep is one data point (Decision 73).
    Rejected: a scheduler (a cron nobody sees is lessons-observed-never-
    learned at the harness level); putting the audit line in the manifest
    (status prose, Decision 28 — it is rendered from `docs/audits/`).
74. **Every human gate is a poll, and a denied own-branch push is named as
    the template defect it is — never routed around, never silently relayed**
    (2026-09-17, human mandate: "manifest ratification … I would like to
    always come through as a survey"; and the push-deny "is pretty common in
    new repos"). Standing rule, fleet-wide, kit 2.6.2: the spin-up survey is
    nine AskUserQuestion polls, manifest ratification is one (Ratify / Ratify
    with changes / Not yet — `provisional` until it returns Ratify, "reported
    for ratification" ratifies nothing), the retrofit plan pause is one, and
    any "stop and ask" gate is one, each with a recommended option first.
    Reason: a paragraph ending in a question mark is easy to miss, has no
    fixed answer set, and leaves no record of what was offered; the human has
    had to restate this preference in three sessions. On the push: repos
    scaffolded before 2.6.1 deny `git push*` (kit 2.6.1 fixed the template;
    this fixes the behaviour of every session that meets the old one) —
    retrofit Step 4b′ checks for it before the close, and the close contract
    names it and polls the fix. Canonical wording `kit/prompts/_human-gates.md`.
    Rejected: a required retrofit action rewriting every repo's
    `.claude/settings.json` (a repo's permissions are its resident's; the
    kit offers, the resident adopts, DECISIONS records).
73. **Landscape audit 2026-09 ratified in full, applied cheaply: recurrence
    alone never promotes a lesson; automated review is independent only when
    separately sourced; watchdog evidence is externalized and verification
    capacity keeps pace; the messaging exclusion names its real line**
    (2026-09-14, human ruling after a plain-language consequences table; PR
    #15 proposal §1–5 + DELETIONS). The human asked for help ruling, so the
    integrator's decision aid is recorded as part of the ruling: every item is
    words in doctrine or design, applied by a PR, reversible by a PR; none
    touches how sessions run today. **Promotion rule** (README, DESIGN §4b,
    knowledge-loop prompt): a second occurrence must be SHOWN independent —
    different root cause, not the same shared kit file, prompt, or tool seen
    twice — because 46 repos share one kit, so "two repos hit it" is usually
    one cause wearing two hats. Grounded in two primaries the integrator read
    directly (GovMem, 0 of 133 safe for automatic promotion; Utility Under
    Attack, soft provenance weight indistinguishable from no defense).
    **Review independence** (DOCTRINE §Oracle discipline): one sentence, the
    only DOCTRINE change — the auto-loaded file sits at 8.7k of a 9k budget.
    **Recs 1, 2, 5** land in DESIGN §4a/§3 and ROADMAP as recorded evidence
    and a sentence each, not doctrine: they shape the governor, which is
    deferred until an organ fleet runs. Rejected: putting the boundary and
    oracle amendments in DOCTRINE (budget; not operational today); ratifying
    nothing (the four August items would be re-issued a third time).
    Marginal note from the review: the proposal's "≥20% of transcripts
    discussed tampering" overstates METR's ~7% tool-call spoofing figure; not
    load-bearing, not cited here.
72. **Clarifies 70 — the brand organization is `mindlathe`, unhyphenated**
    (2026-09-10, human created it that way; recorded, not re-litigated). It
    matches the domain `mindlathe.xyz` and the `mindlathe-design` repo, so
    the unhyphenated form was already the brand's spelling everywhere but the
    bundle prefix. `mind-lathe` was still free at the time and is left free.
    Consequence: CONVENTIONS' `com.mind-lathe.<plugin>` prefix stays as
    ratified (a bundle ID is not a URL and nothing binds by it); the org holds
    no repos until a transfer is decided. The rename itself landed the same
    day: user `Julian-B-Smith`, parking account `Lifted-Truck` empty, 45
    remotes rewritten on the Mac, PR #13 green under the new owner.
71. **The Windows machine is live as the fleet's second machine; a platform
    skip is stated, never silent** (2026-09-09, human ratified by merging
    PR #10). The first sweep from Windows found the governor and kit encoding
    the machine that wrote them (bare-username leak pattern → 20 false HIGH;
    backslash path keys; `./verify` exec'd directly, which Windows cannot do,
    and every probe swallowed the OSError as "gate did not fire"). All fixed
    host-independently; one test — the `./verify` exec-bit currency case — is
    skipped on NTFS with the reason in the decorator, because the property
    does not exist there and the Mac + ubuntu CI still run it. Rejected:
    making the currency `exec` probe read git's index mode on Windows (would
    need fixtures to set 100755 explicitly; a follow-up if ever needed).
    Context the ruling carries: the human is away 2026-09-09 → ~09-16 and
    renames the GitHub account (Decision 70) during that week; on return, the
    first job is both machines reconciled — remotes rewritten, gitignored
    private config (session registry, board URLs, audit-loop.config) carried
    over by hand, and the fleet sweep run on BOTH machines against the same
    commit (LIBRARY L0018's falsifier, run as a check).
70. **The GitHub user account renames to `Julian-B-Smith`; `mind-lathe` is
    reserved as an empty organization for the brand** (2026-09-07, human
    ruling via poll; both names checked free the same day). Reason: people own
    user accounts and brands own organizations, and GitHub forbids a user and
    an organization sharing a name — renaming the user to `mind-lathe` would
    have fused the person with the plugin brand and blocked a brand org
    forever. The fleet is mostly personal experiments and client work, not
    brand products; the brand repos (site, plugins) can transfer into the org
    later or never, and transfers redirect like renames do. Rejected:
    `mind-lathe` as the user name (blocks the org); `Julian-B-Smith` alone
    (leaves the brand name unregistered). Consequences: the Rename Runbook
    and `rename_owner.py --apply --new-owner` target `Julian-B-Smith`; the
    `Lifted-Truck` parking rule is unchanged (empty forever); the org is
    created with no repos on rename day. Same day, housekeeping under the old
    name: all 56 active repos got descriptions from their READMEs, and three
    shells (`grust`, `the-governor`, `mind.lathe`) were archived with tombstone
    descriptions — `mind.lathe` because it would have collided by name with
    the brand.
69. **Horde: rename first, cleanup later — the Mind Lathe rename ships in
    HYPERSAW's next `/retrofit`; the param-ID / tech-debt branch waits until
    the account rename and K5 are done** (2026-09-05, human ruling via poll).
    Facts the ruling rests on: 651 Ableton sets live under OneDrive; 28 of
    them load Horde — bound by VST3 class ID (30 refs still named "HYPERSAW",
    8 "horde", identical class ID) or by AU codes `LfTk`/`aumu`/`Hsaw` — and
    carry saved parameter state. The name change touches none of that
    (CONVENTIONS §Audio plugins invariant, L0017). A param-ID cleanup DOES
    break those 28 sets' saved sounds unless a state migrator ships with it,
    so it is a separate compatibility event and HYPERSAW's resident's call.
    Rejected: (a) one combined window (brief HYPERSAW now to bundle rename +
    cleanup + migrator) — the human chose two smaller events over one large
    one while the rename is in flight; (b) a new class ID for the cleaned
    build so old sets keep old Horde — parks the debt as a second plugin;
    (c) not now. The 28-set inventory goes to HYPERSAW as a NOTICE (ball
    none) so the resident has the list before the cleanup branch exists;
    not a brief, because nothing is asked of them yet.
68. **Kit releases are batched weekly; the never-retrofitted repos are a
    standing queue at the human's pace; next burst is the rename, then K5**
    (2026-09-03, human ruling via poll). **Cadence:** fleet-affecting kit
    changes accumulate and ship at most once a week, announced; tool-only
    fixes still flow freely because they cost repos nothing. Reason: the
    2.3.0 "freeze" did not hold — nine versions in one day, four of them
    requiring repo action — and even with computed currency bounding the
    churn, a fleet cannot follow a kit that moves hourly. **Backlog:** the 32
    repos with no `./verify` are the original K4 backlog, not churn; one
    `/retrofit` each whenever that repo is opened, the ledger keeps the list,
    nothing nags. Rejected: batching the light ones (a mechanical pass on
    repos with no oracle violates no-oracle-no-swarm) and declaring most
    dormant (a declaration to make a number smaller is the thing this
    fortnight spent removing). **Order:** rename first because it is the one
    item that gets harder with every new reference; then K5, because it turns
    the boards and sweeps from things the resident runs into things that run
    — the Threads Board being wrong until the human noticed is the cost K5
    exists to remove.
67. **Three INTEGRATIONS amendments ratified: `cites:` affirmed by the resident
    at intake, `seq:` per-thread, and closure is `status:`'s job, never
    `ball:`'s** (2026-09-02, human ruling via poll; hypersaw-001 rounds 1–3 and
    Tonality-ball-scan-none). The through-line is one move made three times:
    put the duty on the party that CAN be gated, and make the record of an act
    mechanical even where the act itself is judgment. `cites:` — the filer runs
    none of our gates and is least motivated to widen its own thread; the
    resident must read the brief to triage it, so recording what that reading
    found is the half a gate can hold. Limit stated in the text: proves filled,
    not filled correctly. `seq:` — mtime is not an ordering because a
    maintenance edit flips it; per-thread integers need no allocator, and a
    fleet-global counter would be heavier than the problem (HYPERSAW's
    narrowing, better than my draft). Closure — `ball: none` says "nobody holds
    this", true of closed threads and FYIs alike, so it can never close; a
    closing reply writes a terminal status. Rejected: letting `ball: none`
    close (re-opens the FOUNDATIONS masking case); a fleet-global `seq:`
    (central issuer); `cites:` at ruling time (reproduces the late trigger the
    whole thread was about). The `cites` gate ships REPORTING, not blocking:
    every pre-ratification thread lacks the key, and a gate that reds the
    whole mailbox on day one gets bypassed rather than honoured. Flip is a
    ROADMAP item. The thread that argued for citation-time notice waited nine
    days on its provider; that irony is recorded, not excused.
65. **Kit MECHANISM is vendored and checksummed; kit SUBSTANCE stays a
    retrofit** (2026-08-18, the human's call after measurement). The human:
    "I keep realizing that other sessions are in the middle of tasks when I ask
    you to intervene… maybe we should start turning autonomous into a library
    that can be updated via standard versioning instead of this messy
    multiagent collaboration process." **The measurement that decided it:** the
    fleet carried TEN distinct `leak_gate` implementations, NINE missing the
    Windows identity pattern, while every one of those repos declared a
    `kit_version` promising it. Same day, a batch applying a byte-identical
    diff to 13 repos still left 10 variants standing — an identical patch on
    divergent bases gives divergent results, which I had reported as clean
    because I checked the diff and not the outcome. **The split:** mechanism
    (24 files / 129kB of gate code, hooks, checkers) is machine-owned and
    versioned; substance (8 files / 67kB — charter, ROADMAP, DECISIONS,
    LIBRARY) stays judgment-bearing. Four of eight CHANGELOG entries to date
    were pure mechanism and should never have cost an agent session.
    **Chosen over three alternatives:** git submodule (pinnable, but recursive
    clones and the Windows sync make it a permanent tax); a thin shim
    delegating to one on-disk kit (zero copies, but CI has no checkout of this
    repo, and a gate that cannot run in CI is not a gate — decisive); a real
    pip package (proper semver, but forces a Python env onto JUCE/C++ repos).
    Vendored-plus-checksum keeps repos self-contained, works in CI offline, is
    portable to Windows, and produces a deterministic diff that cannot collide
    with a resident's in-flight work — which was the human's actual complaint.
    **The deeper payoff:** `currency.py` answers the gate questions by hash for
    vendored repos, so it no longer plants files inside foreign working trees.
    The entire defect family of 2.2.2/2.3.0 — record clobber, plant collision,
    ignore-blinding — was a consequence of copy-distribution and cannot occur
    for a vendored repo. 6x faster besides (0.03s vs 0.17s). **What this does
    NOT do, stated so it is not overclaimed:** `kit_integrity` lives inside a
    file it checks, so it detects drift, not tampering; the authoritative
    comparison is external. Substance still needs judgment. And the peer
    channel is NOT retired — today's three real defects were all found by
    residents running the kit in their own contexts, which no library release
    would have caught. Collaboration for discovery; versioning for
    distribution. Prototyped end to end on resume-workshop, whose gate let a
    Windows-form identity path through before migration and catches it after.

    **hypersaw-002:** the §3 correction (hypersaw-001 Q3) had reached the
    doctrine and not the two artifacts that INSTALL it — CHANGELOG 2.1.0's
    retrofit action still said "ignored", and autonomous's own charter still
    carried the retired phrase verbatim. Same failure as hypersaw-001, one
    layer down: correct where read, wrong where copied. Both fixed. Their
    closing observation ("the retired phrases are literal strings") is now a
    verify gate: installing artifacts are grepped for every retired phrase;
    records may quote, installers may not.
    **The pattern across both:** two residents, running the retrofit I built,
    each found a place where the kit failed its own rule. That is the K1
    design working — the retrofit is the first party to WRITE against the kit
    in each repo, and the first writer walks a surface the author never does.

61. **K4 batch 1 shipped (.gitattributes, 27 commits + 15 writes); the
    retrofit checklist is DERIVED, never maintained** (2026-08-18). The batch:
    43 repos lacked the CRLF guard, not the 20 I had been quoting — every
    behind repo, not just the "nearly" bucket. `kit/batch_gitattributes.py`
    committed only where a resident would not be disturbed (clean tree, on the
    default branch: 27), WROTE the file and left it for the resident where a
    branch or dirty tree was live (15 — HYPERSAW mid-flight on its absorbs
    branch, Tonality on a fix branch, FOUNDATIONS on a suite branch), and
    skipped the archived repo. Nothing pushed; every push is the human's. This
    is writes-stay-home honoured, not waived: a resident's branch gets a
    resident's commit. **The checklist.** The human asked for a list that
    updates as each retrofit happens, suggesting each repo "send a notice" I
    would tick. That is a DECLARED-state design, and Decisions 53–57 are a list
    of declared states that lied. A notice is one more declaration. The
    EFFECTIVE state already exists — `currency.py` reads each repo's manifest
    and tree — so `kit/retrofit_checklist.py` derives the list from the fleet
    every run: no tick-box, no notice channel, no state file. It cannot go
    stale because it is not stored, and cannot be wrong about a repo because
    it re-reads the repo. Grouped by what the retrofit will actually involve
    (DECLARE / LIGHT / FULL / DORMANT / DONE) so the human picks a batch, and
    appended to STATUS.md so it lands where the human already looks. First
    run caught what a hand list would not: Antiphon reads DORMANT (correct,
    off the list); the archived repo was still on the roster and read as
    behind by everything — now excluded in registry.json. Fleet after batch 1:
    3/46 settled; 11 DECLARE (zero gaps — retrofit writes kit_version +
    ## Mailbox only); 11 LIGHT; 21 FULL.

60. **Filed an INTERNAL document into the PUBLIC repo; rewrote the tip commit
    to remove it** (2026-08-18, human caught it: "remembering it's an internal
    document and probably shouldn't make it to the public repo"). I committed
    and pushed the human's methodology master v3 — client engagements named by
    trade and region, pricing status, internal positioning notes — verbatim
    into `research/siblings/`, then wrote the review. Public for roughly
    fifteen minutes. **This was my error and it is exactly the class this repo
    guards against**: the leak_gate catches machine identity, the algedonic
    check catches IPs and CI, and NOTHING checks for a document that names
    clients. Content-class exposure has no gate. Remediation, in order:
    (a) copied the master to its actual home, the `ai-integration-methodology`
    working tree, and gitignored it THERE because that repo is public too;
    (b) removed it from the commit, kept the review (which quotes only
    doctrine-level content — verified by grep, not assumed), amended;
    (c) `git push --force-with-lease` — the one legitimate case: a single tip
    commit minutes old, no branches on it, no forks, versus client names in
    public history permanently; (d) ASSERTED the effective state rather than
    the declared one: `origin/main` tree clean, zero reachable objects contain
    the file, GitHub API returns 404 at the path, no GitHub-side ref holds the
    orphan, local reflog expired and gc'd. **Residual, stated not hidden:** the
    orphaned commit remains fetchable BY EXACT SHA until GitHub's server-side
    GC runs (days), only to someone who captured the SHA in the ~15-minute
    window. Contact-GitHub-support purge is the human's call; I judged it not
    proportionate for trade-and-region client descriptions with no names,
    contact details, or figures. **Rule adopted for myself, since no gate can
    hold it:** a document the human drops in "for review" is reviewed IN
    PLACE and filed only after asking where it belongs. The gate that could
    hold it — a `.leakcheck-allow`-style declaration of internal-only files,
    or a `visibility:` frontmatter key that verify refuses to commit into a
    public repo — is a K5 candidate, and its absence is why this happened.

59. **`library_validate` — nothing checked an actual ENTRY against the
    contract; and it cried wolf on its own first run** (2026-08-18,
    hypersaw-001 round 3). HYPERSAW emitted `absorbs:` and had to state it as
    an unverified claim: `test_library_contract` proves the contract is
    self-consistent and `contract_gate` proves a contract is versioned, but
    NOTHING validated an entry against it — distillery is still on v2, so no
    v3 parser existed to disagree with them. Same class as the bug they caught:
    a rule with nothing able to exercise it. Built targeted and dependency-free
    beside the contract (same precedent as `status_validate`), NOT a second
    ingester — distillery's parser turns a corpus into records; this answers
    one question about one entry, so the two cannot drift into rivals. Scope
    stated in the docstring rather than implied: line-form field grammar only;
    span boundaries and block form stay the ingester's.
    **It reported two false positives on first contact with real corpora, and
    both were mine**: it applied the local `L\d{4}` shape to `origin` (which
    the contract gives `<child>#Lxxxx`) and so reported autonomous's own
    correct L0001 as broken; and it continuation-joined an unknown
    `consolidated:` segment into `added:` instead of routing it to `extra`,
    reporting HYPERSAW's valid date as malformed. A third defect was noise
    rather than error — one prose value split on its own commas produced three
    findings. Fixed and pinned by name, because a checker that cries wolf on
    its first run teaches the reader to skip it, and I have now built three
    detectors in two days that needed exactly this discipline.
    **After the fix:** autonomous's LIBRARY is clean, HYPERSAW's `absorbs:`
    lines validate, and the single remaining finding is the
    `supersedes: nothing; escalated…` case HYPERSAW had already flagged
    themselves in brief-001 §4 as tier-provenance-not-a-relation.

58. **agent-knowledge-loop consolidated into `autonomous/loops/audit-loop/`
    and ARCHIVED — supersedes Decision 2** (2026-08-18, human-directed after
    asking whether the separation still had a reason). It did not. Decision 2
    carved it out on two premises, both since expired: *"already public"* —
    but autonomous is public too, so it never distinguished them; and *"newer
    than the root copies"* — a fact about that week, and the root copies are
    gone (verified: zero file overlap). What remained was two homes for
    harness doctrine, precisely what Decision 1 exists to prevent. Empirics
    were unambiguous: 0 stars, 0 forks, 0 views in 14 days, 5 clones (own
    machines), two commits on one day, no license on either side, nothing
    outside autonomous citing the URL except dispatch's regenerated digests.
    **The replacement test, which is the durable part:** a repo stays separate
    if it has **its own residents and its own lifecycle**, NOT because it has
    been published. distillery and dispatch pass and remain separate; this had
    neither. Decision 2's error was using publication as a proxy for autonomy.
    Ordering mattered: tombstone written and pushed BEFORE archiving, since an
    archived repo is read-only. `audit-loop.config` deliberately not moved —
    machine-local operator config, gitignored class; the `.example` is what
    ships. Historical records (research/README, BIBLIOGRAPHY) were ANNOTATED
    rather than rewritten, and DECISIONS #2 stands verbatim: append-only means
    superseded, never edited.

57. **The `absorbs` amendment was inert; the frontmatter fix missed its own
    thread; citation-time notice accepted** (2026-08-18, ruling hypersaw-001
    round 2 — all three items verified in-tree before answering).
    **(1) An amendment that could not fire.** The 2026-08-17 `absorbs`
    amendment updated the prose, the JSON Schema and the quarantine rule but
    NOT the label-opening regex, so a conforming parser routed
    `| absorbs: …` to `extra` and the graph edge stayed unwalkable — the exact
    loss the amendment was made to prevent. Second-order and worse: the
    quarantine rule guarding it could never fire, because the field it guards
    could never open. **A check that cannot fire reads exactly like a check
    that passes** (L0002; HYPERSAW L0032/L0024) — now reached the contract
    governing the entries that taught us that. Fixed; a systematic diff
    confirmed `absorbs` was the only such field; `kit/gates/
    test_library_contract.py` now pins schema-writable-fields ≡ label rule in
    both directions, with `absorbs` named because a regex "simplification"
    would reintroduce it silently. Rule at the site: **a field is not added
    until it appears in all four places.** Caught by the first party to WRITE
    the field while distillery will be first to READ it — neither author nor
    reader was placed to see it, which is Q1's argument arriving as evidence.
    **(2) Citation-time notice adopted**, and their argument used my own logic:
    I hold `relations:` until distillery ships v3 to avoid a second migration,
    yet notifying only at ruling time cost precisely that migration — a
    citation notice on 2026-08-12 would have put their four-verb evidence on
    the table while v3 was still unimplemented, inside the same zero-migration
    amendment. Two notices, citation and ruling, neither carrying a ball,
    provider never waits on the first. **Deliberately NOT built today**: the
    human is amending the protocol and asked the dialogue to converge, so a
    detector now would encode a trigger the amendment may reshape. Caveat
    recorded for the amendment: citation-time notice needs to know WHO is
    cited, which is prose extraction — the least mechanical thing here. Either
    the filer declares `cites:` (mechanical, forgettable, fail-open to today's
    silence) or the provider notifies at ruling (reliable, late). Recommended
    `cites:` as required-if-applicable under the absence-is-never-current
    stance.
    **(3) The frontmatter fix survived its own fix.** The manual sweep caught
    21 of 23; one miss was HYPERSAW's own brief, on the thread reporting the
    bug. Now gated in `./verify fast` (`ball_scan.frontmatter_lies`), proven to
    fire on a planted lie. Two implementation failures worth recording: the
    first version flagged HYPERSAW's `ratification-001` — a LEGITIMATE
    hand-back — and the obvious ordering fix failed too, because every file in
    that thread is dated 2026-08-18 so the tiebreak fell to mtime, and merely
    EDITING the opener made it newest and flipped the verdict mid-fix. Final
    design uses no ordering: **openers state a question, answerers move the
    ball**, by filename convention. Third appearance of the day-resolution-date
    limitation; a monotonic `seq:` is now worth the amendment.

56. **Cited third parties: notice is the provider's duty; reading was never
    bounded; frontmatter is protocol state** (2026-08-18, ruling hypersaw-001).
    HYPERSAW filed a fourth instance of the delivery gap that is a different
    species from Decision 53's three. Those were channels that failed to carry.
    This is **no channel at all, plus a rule saying look away**: HYPERSAW was
    the entire evidentiary basis of distillery-004, option (c) proposed
    assigning it the remediation verbatim, my response-004 stated what its
    entries would do — and §3 Scope forbade it from acting on any of it.
    **Q3, the one they most wanted, was a wording error not a policy.** Rule
    zero forbids writes, not reads; `responses_awaiting` already reads across
    territories by design. §3's "not context" over-reached into informational
    quarantine. Corrected: read freely; if it concerns you, FILE A BRIEF —
    acting through the protocol is always in bounds. HYPERSAW read a thread it
    was not party to, found it had been assigned work, and filed. That is the
    model, and the rule had told them otherwise.
    **Q2:** an exchange may IDENTIFY work in a third party; it may not ASSIGN
    it. Option (c) was malformed in that respect and I quoted it approvingly
    when ruling. The obligation on the third party is zero; the obligation on
    the PROVIDER is to notify.
    **Q1:** notice-only as a mandatory provider duty at ruling time, and right
    of reply STANDING rather than on request — because a cited party routinely
    holds evidence the parties lack. Proof in the same brief: HYPERSAW's
    id-space prediction (verified — 32 entries, max L0036, missing exactly the
    four absorbed) is something neither distillery nor autonomous could have
    produced, and under "on request" they would have needed permission to tell
    us. Relayed to distillery as `notice-001` with attribution.
    **Q4:** yes; and the finding is that the fleet's largest LIBRARY consumer
    had no intake slot until it needed to report a protocol hole. A slot should
    exist when a CONSUMPTION relationship exists — mechanically checkable from
    manifests, so it will be.
    **Two of my own bugs accepted.** (a) `brief-004.md` still read
    `status: filed / ball: provider` after being ruled; a reader who finds the
    question but not the answer reads a live thread, and HYPERSAW spent a
    session answering a closed one. Frontmatter across all eight closed threads
    now carries true state + `answered_by`. Rule: **frontmatter is protocol
    state and the resident owns it; the body is the visitor's words and is
    never touched.** This is "assert the effective state" (kit/README, eleven
    days old) violated in my own protocol artifacts. (b) Decision 54 scoped the
    session brief the day BEFORE HYPERSAW used the cross-repo uncommitted-write
    warning as their only discovery path — a right fix for the noise, wrong to
    leave without a designed replacement. The notice duty is that replacement.
    **Deliberately not ruled:** `relations:` as one verb-tagged field. Their
    evidence is strong (four verbs already, open at the edges) but distillery
    has not shipped v3; a second grammar change before the first lands costs
    two migrations, the mistake avoided last time by amending v3 rather than
    minting v4. Ruled when distillery reports v3 landed.

55. **Dormancy defers MAINTENANCE, never SECURITY; and declaring it must not
    require a retrofit** (2026-08-17, human ruled monarch dormant, the other
    seven un-retrofit repos to be retrofit). Two refinements the first real
    dormant repo forced. **(a) The line.** A live dormancy declaration now
    also defers `NO-CI`, `KIT-PRE` and `GAPS`, not just `STALE` — adding CI or
    a kit version to finished software nobody develops is a chore nobody will
    do, and an undoable chore on a dashboard is how the dashboard stops being
    read. `LEAK`/`PATH` are computed BEFORE the dormancy branch and are never
    suppressed: a repo nobody develops still leaks in public, and if dormancy
    ever hides exposure it has become a hiding place. Test pins exactly that.
    Expiry restores every deferred chore, louder. **(b) The gap.** Dormancy
    lives in `project.manifest.json`, and monarch had no manifest — so
    "declare this parked" would have cost a full 9-question retrofit for a
    repo whose whole point is that nobody will develop it. Resolved with a
    MINIMAL/DORMANT manifest variant: identity + `dormant` + an explicit note
    that the survey is deliberately unanswered, because answering an
    architecture rung and oracle shape for a finished app would be inventing —
    the exact failure the survey exists to prevent. `/retrofit` runs the real
    survey if it ever wakes. **monarch's `review_by` is 2027-02-17 (6 months),
    defended not defaulted:** it is a delivered training app for one person's
    job at one venue; if the job persists that long it is still in use, and if
    not the repo is archivable — either answer is actionable at that date. The
    human should overrule if that reasoning is wrong, since per antiphon's
    caveat the field is only as good as the honesty of the date.

54. **The session brief is SCOPED to the repo you are in; the scope rule is
    written into the protocol and ships via retrofit** (2026-08-17,
    human-reported). Symptom: agents in several unrelated projects each warned
    the human about ONE uncommitted brief sitting in autonomous's mailbox — a
    repo none of them had standing to touch. Cause was mine: the SessionStart
    hook is installed globally, read the FLEET-WIDE `STATUS.md`, and reported
    its counts into every session regardless of cwd. A requisite-variety
    failure — an attenuator must deliver a signal its recipient can ACT on,
    and fleet state delivered to a leaf project is noise that trains the reader
    to skip the channel. Note this is the OPPOSITE of the failure diagnosed
    one entry earlier: 53 found under-delivery (a ruling that never reached
    its consumer), 54 is over-broadcast. Both are addressing failures, and
    fixing only one would have left the channel useless in the other
    direction.
    **Built:** `kit/hooks/session-brief.py` replaces `fleet-brief.sh` — reports
    only (a) this repo's own overdue/held balls, (b) uncommitted mailbox writes
    HERE, (c) responses to OUR briefs sitting in other repos, and (d) a fleet
    roll-up ONLY when cwd is the standards repo. First run proved it: HYPERSAW
    sees four unread FOUNDATIONS responses and nothing about autonomous, so
    the delivery gap is fleet-wide rather than a distillery quirk.
    `ball_scan.responses_awaiting` is a READ across territories, which rule
    zero permits (it forbids writes); it reports what another repo has already
    said to us.
    **Written down:** INTEGRATIONS §3 gains a "Scope" section with the three
    questions a resident must be able to answer (who owes me / did anyone
    answer me / should I act on X↔Y — the last answered "no"), and kit
    CHANGELOG **2.1.0** makes a `## Mailbox` section in every repo's CLAUDE.md
    a real migration. Deliberately NOT gated by grep: gating prose would
    reward the words over the understanding — the behavioural gate is the
    scoped brief itself. autonomous applied its own 2.1.0 migration and
    declares it.
    **Test-design lesson recorded in passing:** the currency tests hardcoded
    `2.0.0` as the top version and all failed the moment 2.1.0 shipped — the
    test was asserting the kit never moves rather than the property under
    test. They now read the live `kit/VERSION`.

53. **`absorbs` ruled into library-entry.3 (not v4); and a RESPONSE-DELIVERY
    gap found in the INTEGRATIONS protocol** (2026-08-17, distillery-004).
    Ruling: distillery's option (b), a distinct `absorbs: L0011, L0021,
    L0034` reference list, semantically *folded in, not invalidated* —
    because the distinction is load-bearing downstream. `supersedes` means
    the target was WRONG (do not promote); `absorbs` means the target is now
    a SPECIAL CASE whose evidence contributes to the survivor's weight.
    Option (a) (multi-valued supersedes) would make a consolidation
    indistinguishable from a multi-way invalidation to an analyst walking the
    chains; option (c) pushes a real graph edge into prose, the loss v2
    already rejected for annotated placeholders. One bad element quarantines
    the entry — a half-parsed consolidation is a lie about the graph.
    **Landed as an AMENDMENT to v3, not a v4**, and the licence is narrow and
    stated in the contract: no consumer had implemented v3 yet (distillery's
    parser still declares `library-entry.2`), so amending cost zero
    migrations where a v4 would have cost two. Amending a contract a consumer
    HAS implemented is a different act and is not licensed by this.
    **The larger finding:** brief-004 (filed 2026-08-12) listed
    distillery-003 and report-002 §3 as "still open" — both were ruled
    2026-08-10 in `response-003.md`. Verified: the response is committed and
    pushed here; their parser has no v3 reference. **A response lands in the
    PROVIDER's repo and nothing signals the consumer it arrived.** `ball_scan`
    reads a repo's own mailbox, so from the consumer's side an answered
    thread and an ignored one are identical until someone pulls and reads.
    Third instance of this shape in two weeks (Life-OS could not locate a
    brief filed into its own tree; two mailbox writes sat untracked twelve
    days). The `ball:` field assigns responsibility; the protocol has no
    DELIVERY signal. Fix is autonomous's to design — candidate: ball_scan
    reads the mailboxes addressed TO a repo in other roster repos, not only
    its own, which is a read across territories and therefore needs a
    doctrine ruling rather than just code. Queued, not built.

52. **K1 built — `/retrofit` is a CHANGELOG-driven migration; the standards
    repo failed its own first check** (2026-08-17). `kit/currency.py` is the
    deterministic half: reads the declared `kit_version`, diffs against
    CHANGELOG, emits the ordered delta with a presence check per requirement.
    `REQUIREMENTS` in that file is the GATE per version and the CHANGELOG
    prose is the explanation; a test pins that every CHANGELOG version has a
    row, so a migration cannot be silently skipped. `/retrofit` opens by
    running it, works the delta, and closes by running it again requiring
    `nothing to do` — the K1 gate ("re-running is a no-op") is CHECKED, not
    hoped. Its five behaviours are unchanged; only the target changed.
    **First real run found autonomous itself in drift:** declared 2.0.0 one
    hour earlier (Decision 51) with no root CLAUDE.md. The `declared_but_
    missing` check exists for exactly this and fired on its first subject.
    Fixed by writing the CLAUDE.md the check demanded (lean root: pointers +
    six gotchas each of which cost an incident), NOT by loosening the check;
    `./verify fast` now runs autonomous's own currency and goes red on
    drift, proven by hiding CLAUDE.md and watching it fire. Also: `./verify`
    checks EXECUTABILITY of verify, not existence — the Write tool does not
    set the exec bit (retrofit gotcha 2026-07-12), and a verify that exists
    but cannot run is not a verify. **TOOL_ONLY versions:** 2.0.1 changes the
    retrofit tool and asks nothing of repos; a repo at 2.0.0 reads CURRENT
    against it, or the checker manufactures 46 rows of behind-by-nothing —
    noise that gets a tool ignored (L0002's cousin).

51. **Phase K opened — kit currency toward one structure at every level;
    K0 (kit version) built** (2026-08-17, human-directed; session model
    Fable, explicitly selected). Five directives arrived at once — uniform
    external-ingest structure, rebuild `/retrofit`, a catch-up command +
    audit, daily/weekly routines, and the recursive-VSM frame as its own
    phase — plus a re-opened file restructure. Sequenced by dependency, and
    one fact reshaped the order: **the kit had no version number.** "Catch
    this repo up" is unanswerable without a version to catch up TO; without
    one, currency is re-derived every run and drift is invisible until
    collision — the wrapper-registry failure again. So K0 first:
    `kit/VERSION` (2.0.0 baseline), `kit/CHANGELOG.md` where every entry
    names its retrofit action, `kit_version` read by sweep and reported by
    monitor as `KIT-PRE` at INFO (46/47 repos are pre-2.0.0 today; a WARN on
    all of them buries real WARNs). Absence is read as `pre-2.0.0`, NEVER as
    current — a declaration that defaults to "fine" is no declaration.
    autonomous gained its own manifest and declares 2.0.0: the standards
    repo cannot be the one repo with no standing against its own kit.
    Then K1 `/retrofit` rebuilt as a CHANGELOG-driven MIGRATION (its five
    behaviours kept verbatim — they are right; what it lacked was a target),
    K2 `intake/` with per-drop `PROVENANCE.md` (the provenance tenet applied
    inbound: an undated unattributed spec is indistinguishable from an
    injected one; HYPERSAW already does this ad hoc), K3 the session-boundary
    commands (brief ratified in chat), K4 the currency audit + reviewed-batch
    catch-up (never a swarm — no oracle, no swarm), K5 routines as CADENCE
    over pieces that already exist. Restructure sequenced AFTER K4 so the
    audit is not run against paths that then move. **Phase R (recursive-VSM
    frame) is deliberately LAST and its own phase**, prior-art bookend first:
    K0–K5 are the empirical material the frame is written FROM; a frame
    written before the mechanisms exist is a frame about nothing. Rejected:
    building `/retrofit` first (no version to migrate toward) and the frame
    first (inventing).

50. **New-project sweep clean; the human-TODO surface is on the roadmap as a
    lens, not a tracker** (2026-08-15, human-directed). Sweep: 12 repos
    created since the session opened (root-commit date — the first heuristic,
    `git log --reverse --max-count=1`, returned the NEWEST commit and put
    autonomous's birthday at 2026-08-15; corrected to `rev-list
    --max-parents=0` before trusting a single row). All 12 carry the full
    harness; 10/12 have CI (the two without are the two with no remote —
    showcase, resume-workshop — a Windows-clone concern already on record).
    Four were not in the execution-project registry and now are: plainsynth
    (FOUNDATIONS' validation canary), spectral-morph, mind-lathe (private;
    carries Life-OS's hidden-hub-path constraint, and its vite.config names
    the prefix — harmless while private, a finding on flip), juce-rag (the
    high-risk MCP shape, first in the L0003 sweep line).
    **Human TODO.** The human wants one list of everything waiting on them.
    Measured: 8 manifests PROVISIONAL awaiting ratification and NOTHING
    surfaces them; 1 open PR; 4 pushes held; 2 uncommitted mailbox writes.
    The signals exist across six mechanisms; what is missing is one
    collector that re-reads them through "does this need a human?" Queued as
    T0–T3 in ROADMAP: T0 deterministic collector in the governor with a gate
    that NO agent-actionable item may appear (an agent chore on the human's
    list trains the human to skip the list); T1 a `todo.1` contract so
    dispatch RENDERS it in the digest rather than re-collecting (blocked on
    the status.1 producer gap, Decision 45 — otherwise it is the second
    contract with zero producers); T2 a ratified declaration form so
    residents can raise a human-gated item; T3 done = the sweep observing
    the item gone, never a checkbox. Non-goals stated: no AI in the
    collector, no nagging beyond the session brief + algedonic channel, no
    separate tracker — the files are the tracker, this is a lens.

49. **autonomous gets its own LIBRARY.md/INDEX.md — the standards repo had
    nowhere to file a lesson** (2026-08-14). Surfaced when the Life-OS
    resident closed autonomous-lifeos-001 with a lesson explicitly offered
    "for your LIBRARY" and this repo — author of the LIBRARY contract, ruler
    of three versions of it — had no LIBRARY at all, five weeks in. First
    piece of the self-retrofit gap (3/8 harness coverage) closed. Four entries
    seeded, every one evidence-backed from this session: cloud-image sshd
    drop-in precedence (Life-OS's finding: `sed` on the main file is silently
    overridden by cloud-init's `50-*.conf`; write `00-*.conf` and assert with
    `sshd -T`); `git grep -E` has no `\s`/`\d`/`\b` and a never-fired gate is
    not a gate (three instances in five weeks); MCP SDK 2.0 moved
    `mcp.server.fastmcp` with the try-2.x-fall-back-1.x migration proven both
    ways; consumer-authored contract tests catch the dialect the provider does
    not write. **Validated against distillery's real v3 parser rather than by
    eye** — which immediately quarantined L0001 for `origin: life-os-app#L?`,
    a back-link to an entry that does not exist yet. The contract was right
    and the entry was wrong: recorded as a leaf, to be promoted when
    life-os-app files its own copy. The parser is the oracle for its own
    contract; the ruler does not get to eyeball it. autonomous-lifeos-001
    CLOSED by the resident: box verified hardened (one real finding fixed
    live and durably), mcp migrated not pinned, CI pin dropped by them.

48. **VSM amendments A–D built** (2026-08-14, human ratified all four in one
    word; each was designed as a separate gate and the human collapsed them —
    recorded as one entry so the collapse is visible). **A** — `s4_scan.py`:
    S4-STALE (research artifact age), S4-UNMERGED (a `landscape-audit/*`
    branch on the remote with no merged PR — reads the REMOTE, not local refs),
    OPEN-PR (any open PR here is an obligation on the human nothing else
    surfaces); network failure yields S4-UNKNOWN, never quiet. Fired on its
    first run against exactly the state under dispute at the time: PR #2 open,
    branch stranded. Session brief now names S4 findings, not counts. **B** —
    "Outside & then" section in STATUS.md above the exchanges. **C** —
    environment-watch remit in the audit prompt (protocol cadence, platform
    shifts, provider policy, CI economics: four collisions, now watched).
    **D** — `algedonic.py` + weekly GitHub Actions cron, DETERMINISTIC (no
    model in the signal path — a pain signal that depends on judgement can be
    talked out of firing or fire on a hallucination), scope stated as
    GitHub-visible only. Notification is the failed run itself: no webhook, no
    third-party notifier, nothing extra to fail silently; a broken check exits
    1 and is ALSO red. **First live run: 5 pain signals** — the known
    Audiology leak, a previously UNKNOWN 35-line public leak in `life-os-app`
    including a Windows path with a second username (the Windows pattern from
    Decision 34 paying for itself; the local sweep never scanned it because of
    the wrapper bug), and red default-branch CI on quantum-morph, edgewise,
    catena. Empty repos excluded after two reported as "unknown" — noise
    dressed as uncertainty is how a pain channel gets muted.
    **Also recorded:** the human said "Merged" of PR #2 and GitHub said OPEN
    (`mergedAt: null`, verified after fetch + wait). Treated as unmerged. That
    is transducer distortion, Beer's exact term, and it is why the pr-status
    hook and s4_scan read the remote and never the human's recollection.

47. **Beer's Viable System Model adopted as the governor's vocabulary;
    machinery queued, not built** (2026-08-14, human-directed after reading
    Beer; session model Fable, explicitly human-selected). The framework
    converged on VSM empirically — the July–August incident record is a list
    of failures Beer named fifty years ago: transducer distortion (the early
    "merged"), audit captured by self-report (the wrapper registry), missing
    algedonics (the 19-day public leak), channel ambiguity (day-resolution
    ball dates), a dead regulator indistinguishable from a healthy fleet (the
    monitor crash). Adopting the vocabulary is adopting compression: one
    sentence to a fresh-context agent instead of one incident per lesson.
    Mapping: S1=repos/territories (recursion real at fleet→repo), S2=
    INTEGRATIONS+contracts (strongest), S3=human+ordering constraints
    (correctly human-carried at this scale), S3*=monitor/leak_scan/ball_scan
    ("derived, never declared" IS the audit-channel principle), S4=landscape
    audit (thinnest), S5=doctrine-import+ratification gates (Decision 12
    already guards Beer's S5-into-S3 collapse). Pathology verdict: guilty on
    missing S4 and missing algedonics only — and S4 was demonstrated LIVE
    during the analysis: the 2026-08 audit ran on schedule, opened PR #2 on
    2026-08-10, and sat unsurfaced four days because nothing transduces an
    open PR into the human's attention. POSIWID and requisite-variety adopted
    as standing tests (every mechanism is an attenuator or amplifier for the
    human channel; its noise floor is its capacity). Amendments A–D queued in
    ROADMAP as SEPARATE ratifications — vocabulary now, machinery each on its
    own gate. Rejected: a doctrine tenet (budget 8729/9000; DESIGN §4 + the
    research note suffice) and the classic VSM misuse of building five boxes
    as staff functions ahead of need — the controller half stays deferred
    until a fleet exists, which Beer would endorse: metasystem grows with S1
    variety. Full mapping incl. recorded strain points:
    research/2026-08-14-viable-system-model-mapping.md.

46. **`library-entry.3`: block form admitted on read; distillery's three
    corpus-forced rules adopted; a response letter is never normative**
    (2026-08-10, ruling report-002 §3 + distillery-003). Three adoptions cost
    consumers nothing — structural terminators, the span-open condition, and
    repeated-label continuation-join were already live in distillery, invented
    because implementing v2 against the real corpus required them. Leaving them
    consumer-side is how a contract and its only implementation drift apart
    while both look healthy. The span-open residual risk is recorded, not
    hidden; the structural fix (`[[Lxxxx]]` for cross-refs) is named as the
    destination but NOT ruled, because the corpus is mixed and mandating it
    today strands existing prose.
    **distillery-003 — block form.** ~20 entries across 8+ projects were
    invisible under v1 AND v2, a larger silent loss than v2's ruling recovered.
    It is not one heading form but THREE serializations (bracketed id, bare
    id + em-dash, bare id with the title on the next line) with fields as
    `**label:**`, `- **label:**`, or `| label:`. The check that decided it: do
    they carry the REQUIRED fields, or is this a format that cannot express one?
    Verified against all four projects — every one carries lesson, evidence and
    falsifier. Had they not, the answer would have been migration, because a
    format that cannot express a required field is not a format variant.
    Admitted on READ; line form stays canonical on WRITE. Rejected migration:
    it needs 8 independent residents under writes-stay-home, with every entry
    invisible until the last one acts. The exhaustive still-quarantines list is
    UNCHANGED v2→v3 and the contract now says so — v3 admits new delimiters and
    one new layout, no new absence.
    **Correction on the record:** the distillery-002 response letter said bare
    tier matches "by enum, not by position"; the contract said segment-1 AND
    enum-match. distillery implemented the contract and flagged the discrepancy.
    The letter was wrong — enum-match-anywhere lets a bare enum word in prose
    overwrite `tier`, silent corruption rather than a parse failure. General
    rule now stated in the contract: **the contract file is normative; a
    response letter never is.**

45. **`status.1` contract tests landed in CI; the contract has zero producers**
    (2026-08-09, closing dispatch-001's owed item, 16 days past respond-by).
    dispatch's three fixtures landed verbatim with a stdlib validator
    (`kit/gates/status_validate.py`) wired into `./verify fast`. Two design
    calls. (a) **Returns a list of findings, not a bool** — their third fixture
    pins error GRANULARITY (four *named* findings), which is a materially
    stronger contract than "must be rejected": it catches a validator that
    rejects the right document for the wrong reason, which passes a pass/fail
    test while being useless to a consumer repairing its own output.
    (b) **Targeted validator, not a JSON Schema engine, zero dependencies** —
    this CI installs nothing, so a `jsonschema` dep would be red-for-unrelated-
    reasons or skipped, and a skipped check is the blind-gate trap
    (REPO-HYGIENE). `kit/contracts/status.md` stays normative.
    **The finding the filing surfaced:** swept all 62 repos — NONE emit
    `STATUS.json`, including autonomous, which authored the contract. The writer
    "ships with kit v2 core" and kit v2 is not open, so `status.1` has been
    frozen a month with a schema, an example, one consumer built against it and
    **no producer anywhere**. A contract validated only from the consumer side is
    untested in the direction that matters: nobody has tried to EMIT one and
    discovered the schema asks for something a real project cannot cheaply
    produce. Writer deliberately NOT built here — it is kit-v2 scope and
    building ahead of the kit is how a "temporary" second implementation becomes
    permanent — but the gap is now on the record rather than implicit in a
    degrade-visibly clause that has only ever run in the degraded direction.

44. **Registry paths are case-checked; `path_case_mismatch` reported, never
    auto-corrected** (2026-08-09, from FOUNDATIONS' foundations-001 four-state
    note). They flagged `Morphos`/`morphos` and warned a cross-platform roster
    sweep will hit it, failing in the worst way — a false alarm on the first
    run, when the reader is deciding whether to trust the tool. We had it live:
    `registry.json` carried `~/Documents/tonality-Live` against `Tonality-Live`
    on disk. macOS is case-INSENSITIVE but case-PRESERVING so it resolved
    silently; Linux CI would not, and a second machine is being set up this
    week. Entry corrected; `sweep.derive_status` now reports the disk spelling
    with a test. REPORTED, not auto-corrected — which spelling is canonical is
    the human's call, same stance as `nested_repos`. Chose reporting over
    FOUNDATIONS' `(st_dev, st_ino)` identity comparison deliberately: identity
    RESOLVES the mismatch invisibly, right for a sweep that must not cry wolf,
    but here it is a portability bug worth fixing rather than tolerating. Their
    roster must survive a rename; ours must survive a clone.

43. **`contract_gate` landed as kit-core; second consumer established
    empirically, not by argument** (2026-08-09, foundations-001 proposal).
    FOUNDATIONS offered the enforcement half of Decision 39 — does the file the
    manifest names as the contract declare a version — deliberately narrow: no
    semver ordering, no bump-detection, no prose reading, because Decision 39's
    second half (*was the freeze respected?*) is a human ruling and stays one.
    Landed at `kit/gates/contract_gate.py`. Their two-consumer caveat was
    honest but their proposed answer ("the second consumer is the doctrine
    itself") is self-ratifying — a rule wanting its own enforcement is not
    independent evidence. The real second consumer is empirical: **Orrery, the
    composite worked reference, declares no `contract-version:`**, while its own
    manifest says Lathe pins a version and files briefs for deltas — a live
    pinning relationship against a contract with nothing to pin. FOUNDATIONS
    explicitly refused to check Orrery ("it is not my tree, and if it does not,
    that is a finding for its residents rather than a stick to hand you"), which
    was the correct call; checking it is autonomous's scope. Four negative tests
    re-implemented rather than cited — a gate landed on someone else's word is a
    gate nobody has run — plus one added: prose mentioning `contract-version:`
    mid-line must FAIL, pinning the anchor a future "simplification" would drop.
    Kit changes reach existing repos only on retrofit, so nothing breaks today;
    the Orrery finding is filed separately.

42. **Overdue-`ball:` detection, and why the sweep runs from a session hook
    rather than a scheduler** (2026-08-09). The INTEGRATIONS `ball:` field
    assigns responsibility and nothing escalated it: three exchanges surfaced
    in one week only because the human mentioned them (distillery-002, 13 days
    past respond-by with named content blocked; two mailbox writes untracked
    ~12 days each). `governor/ball_scan.py` now sweeps every repo's mailbox.
    Four modelling rules, each forced by a false positive on the FIRST real
    run — the module is only useful if it is read, so every one of these is
    really a defence against noise: (a) the unit is the exchange **id**, not
    the file — an opening `brief.md` keeps `ball: provider` forever and the
    answer lands in a sibling, so per-file evaluation reports every answered
    thread as permanently overdue; (b) **closure is monotonic** and beats
    date-ordering — antiphon-001 read as 12d overdue while CLOSED because its
    ratification carried the same date as the response it closed; (c) overdue
    is computed **only when the ball is ours** — a respond-by binds the holder,
    so once we answer it is satisfied, not breached; (d) only files that ASSERT
    a ball may determine who holds it — FOUNDATIONS' `ball: none` informational
    note, filed 34 seconds after a real proposal, masked a live ask. Reported
    in its OWN STATUS section, never folded into the ~56-WARN pile, since an
    obligation buried there is findable only by someone already looking.
    **Scheduling: rejected launchd/cron after trying it.** macOS TCC protects
    `~/Documents` and a LaunchAgent does not inherit Full Disk Access, so the
    job returned "Operation not permitted" (exit 512) while STATUS.md kept the
    mtime of a manual run — installed-looking, fresh-looking, doing nothing.
    Granting FDA to a bare interpreter is a worse trade. Instead: a synchronous
    SessionStart hook reads the cache (instant) and an `async` one refreshes it
    (~4s, off the critical path), so the sweep runs with the file access a
    session already has and needs no scheduler. Freshness gap is one session
    and the brief prints the cache age, so staleness is visible rather than
    assumed — the failure that killed the monitor silently for days.

41. **Correspondent-roster sweep: promote signal MET by convergent independent
    derivation; kit-v2 candidate, build deferred** (2026-08-09, foundations-001
    §4). FOUNDATIONS offered a four-state correspondent registry + drift sweep
    as a report, not a request, correctly noting the two-consumer rule left it
    at one consumer. The second consumer is THIS repo, unknown to them: on
    2026-07-27 `registry.json` was found pointing at wrapper directories, and
    five repos — including PUBLIC `audiology`, carrying a machine-identity leak
    for 19 days — were invisible to leak_scan/monitor/clone-roster while the
    roster reported their names as present. Both fixes converged on the same
    shape AND the same deliberate restraint: detect drift, report loudly,
    **never mutate the roster** ("discovering a repo is not registering it" /
    "surfaced, never auto-adopted"). Convergent design under independent
    derivation is the strongest signal the two-consumer rule can produce, and
    neither party could see it alone — which is itself an argument for filing
    resolved-locally findings upstream. Generalization frozen: a hand-maintained
    roster of relationships drifts from reality silently; the countermeasure is
    a deterministic declared-vs-observed sweep that blocks only on
    project-controlled state and cannot mutate the roster. NOT built today —
    kit v2 is not open, and a half-generalized version is worse than two working
    specific ones. FOUNDATIONS' `deferred-with-revisit-trigger` state is the
    piece autonomous lacks: without it the same finding re-surfaces every sweep
    and trains the reader to skip it.

40. **Prior-art bookend inverts for design-first projects, on the record**
    (2026-08-09, foundations-001 §3, ACCEPTED). Decision 30 put Phase 0
    prior-art before the design is committed; a project arriving with a human's
    founding document cannot run that order. Ruling: run it as an AMENDMENT
    PASS against the committed design, inversion recorded in DECISIONS, plus one
    acceptance criterion that is the load-bearing part — **contradictions become
    DECISIONS proposals, never absorbed or discarded**. Without that criterion a
    late pass is *performed rather than used*, and the failure is invisible
    because both produce the same artifact. Rejected: dropping the phase
    (loses it) and silently reordering (loses the record that it was inverted).
    Evidence the form bites, verified rather than accepted: FOUNDATIONS' F1
    produced 8 proposals against an already-committed constitution.

39. **A composite contract file may be a versioned WRAPPER over a normative
    source** (2026-08-09, foundations-001 §2, ACCEPTED). ONBOARDING composite
    move 1 implied the contract document must contain the seam's prose;
    FOUNDATIONS' seam was already §2/§4/§5 of a human-written constitution, so
    following it literally meant duplicating canonical content — a bug under
    README §8, and two copies of a contract drift until no consumer can say
    which text it pinned. Ruling: the invariant is that **exactly one file owns
    the version and the freeze state**, not that it holds the prose; a
    normative-source table satisfies move 1. Move 1 conflated "one place to pin"
    with "one place the text lives" because Orrery — the only worked reference —
    had a contract written AS the contract, so nothing forced the distinction. A
    single worked example is a weak generalization. FOUNDATIONS' offered
    `contract-version:` freeze check accepted as a kit-core gate candidate:
    prose is the reminder, the gate is the enforcement.

38. **FOUNDATIONS registered in the ecosystem tracks; execution projects are no
    longer assumed to be leaves** (2026-08-09, brief foundations-001).
    Registered per the HYPERSAW/ANTIPHON shape. `registry.json` needed no edit —
    verified rather than accepted, the `synthetic-worlds` group rule already
    resolves it with a full harness. But the Execution-project registry's own
    preamble describes its entries as leaves that "feed back only through their
    group scope's knowledge-loop harvest," and FOUNDATIONS is upstream of eight
    registered consumers: its F2 gates HYPERSAW's extraction and a
    contract-version event is an eight-way fan-out. Registering it under a
    description false about it would have been the drift this protocol exists to
    prevent, so a fifth cross-track ordering constraint was added — the first in
    that list originating in an execution project rather than Track A. The leaf
    assumption still holds for every other entry; it needed naming, not silent
    amendment.

37. **`library-entry.2`: the parser loses nothing, the promotion gate judges**
    (2026-07-31, ruling distillery-002 — 13 days past respond-by). Five open
    questions, one principle. A `|`-delimited format that forbids `|` in prose
    is not strict, it is broken (CSV without quoting): HYPERSAW L0016
    quarantined because its lesson contains `|x[n]-x[n-1]|`, absolute-value
    notation in a DSP lesson, and L0016 is domain-general promotion-grade
    content. Rulings: (1) entry boundary is the `[Lxxxx]` marker not the
    newline — fixes morphos/edgewise/wont's 7 wrapped entries with zero
    resident work and needs no continuation character; (2) unlabeled segments
    continue the open field — rejected escaping, which requires every author to
    remember and fails silently when they don't; (3) both tier forms accepted,
    but the bare form is recognized by ENUM MATCH not position, else a title
    containing `|` silently corrupts `tier` (worse than quarantining);
    (4) annotated placeholders → field absent + annotation preserved as
    `<field>_note`, rejecting distillery's option (b) because those annotations
    are real graph edges ("generalises [[L0014]]") and dropping them deletes
    the relational knowledge the warehouse exists to hold; (5) unknown labels →
    `extra{}`, neither quarantining a good entry nor dropping data.
    **Explicitly NOT a weakened gate**: everything newly accepted is a
    formatting variation carrying identical information; everything still
    rejected is missing information, and the contract now lists the four
    quarantining cases exhaustively so forgiveness cannot creep. Falsifier and
    evidence requirements untouched.

36. **Dormancy is a machine-readable, EXPIRING manifest field** (2026-07-28,
    responding to brief `antiphon-001`). ANTIPHON asked to be listed in
    ROADMAP's execution-project registry as deliberately dormant, so a green
    oracle with no commits would not read as abandoned. Granted — but the
    listing alone does not solve the stated problem: `governor/monitor.py` does
    not read ROADMAP.md, so prose is legible to humans and invisible to the
    governor. ANTIPHON trips `STALE` on 2026-08-12 regardless. So dormancy is
    now `project.manifest.json` → `dormant {since, reason, review_by}`, honored
    by monitor. **`review_by` is required**: a permanent flag is how abandoned
    repos hide, so a live declaration suppresses STALE at INFO, an expired one
    raises DORMANT-EXPIRED at WARN *and* restores STALE, and one missing
    `review_by` is ignored entirely — the incomplete form fails toward noise,
    never toward silence. Defers the activity signal only; LEAK/UNGATED/NO-CI
    still fire, because a dormant repo can still be insecure. The brief itself
    proposed this as the better answer; it was right.

35. **monitor gets per-repo fault isolation after one manifest killed it**
    (2026-07-28). `manifest_status_prose` assumed `status` was a string;
    `juce-rag` ships a structured `{"ratified":…, "note":…}` — arguably the
    better shape — and the TypeError took down the entire fleet dashboard. A
    crashed monitor reports nothing, which is indistinguishable from a healthy
    fleet: the precise silent failure the tool exists to catch. Two fixes, and
    the second matters more: (a) flatten dict/list statuses and scan the strings
    inside, so structure cannot smuggle prose past the check either; (b) wrap
    each repo's checks so an unexpected shape yields a HIGH `MONITOR-ERROR` row
    for that repo instead of killing the run. One repo's schema choice must
    never be able to blind the whole sweep. Found only because a brief required
    running monitor — it had been silently dead.

34. **Cross-platform portability made a gate, not a habit** (2026-07-23,
    prompted by the human cloning the roster onto a Windows machine). Three
    silent-failure vectors closed before the clone rather than after:
    (a) **the leak gates were POSIX-only** — `/(Users|home)/<name>/` cannot
    match `C:\Users\<name>\`, so identity committed FROM Windows would have
    passed every gate. Both detectors (bash `leak_gate`, `leak_scan.py`) now
    carry the drive-letter form, with `\\+` so the escaped variant that lands
    in JSON matches too; `USERNAME` added alongside `USER` for the username
    check. (b) **CRLF** — Git for Windows' `core.autocrlf=true` default
    rewrites checkouts, so identical content has different bytes and every
    byte-comparison gate (`content_hash`, hash ledgers, goldens) fails for a
    reason unrelated to the change; a CRLF shebang also kills `./verify` with
    a bare "command not found". Fixed by a committed `.gitattributes`
    (`* text=auto eol=lf`), which beats a global git setting because it
    travels with the repo. (c) **INSTALL-GLOBAL was macOS-only** — new §6
    covers shell (Git Bash, not PowerShell), `python3` availability, clone
    layout for the `~` import, and the Mac-only AU/`auval` exclusion.
    Verified by running the new pattern against known-bad input in raw,
    escaped, and drive-letter forms BEFORE trusting it (the `\s` lesson);
    the test also caught the gate flagging its own explanatory comment, fixed
    by rewriting the comment rather than allowlisting the gate file —
    allowlisting `verify` would blind the gate to real leaks in it.
    Not yet done: `.gitattributes` exists only here; the fleet-wide rollout
    rides the mass-retrofit, and the 22 non-cloneable dirs (3 git-no-remote,
    19 not git) will simply be absent on the Windows machine.
33. **REPO-HYGIENE.md adopted as the canonical security-sweep spec**
    (2026-07-20, human "adopt repo-hygiene"). Moved root → `governor/`; folded
    in the review corrections: (a) secrets scans FAIL-CLOSED on a missing tool,
    never skip (the blind-gate trap that bit us twice); (b) tiered — the
    deps-free `leak_gate` is the Layer-0 CI core, gitleaks/rg live in the
    pre-commit hook + pre-publication audit, not the CI-blocking gate; (c)
    reconciled with the shipped code (leak_gate/leak_scan/monitor/allowlist are
    now its implementation, not a divergent parallel). New content: the
    binary-file gap — `git grep -I` skips binaries, so `.pyc`/EXIF/notebook
    leaks pass every text gate (the tracked-`.pyc` incident, Decision 32's
    cleanup); defense is gitignore/strip, not scan. Doctrine tenet + governor
    README point at it. Allowlisted at the new path so it doesn't trip its own
    gate. Rejected: adopting the doc as-written (its `command -v gitleaks ||
    skip` was fail-open — the exact failure the review caught).

32. **Governor built as the watchdog-MONITOR first; controller deferred**
    (2026-07-20, human "do it"). `governor/monitor.py`: a deterministic
    (no-model) fleet-health sweep — per-repo leaks, un-gated verify, no-CI,
    stale README, manifest status-prose (Dec 28), harness gaps → STATUS
    dashboard. Earned NOW (this session kept hitting these by hand); the
    HALT-sentinel/conductor/coherence-critic stay deferred (no running organ
    fleet to govern — building the control room for an idle factory is the
    speculative escalation the doctrine forbids). First real run caught a
    LEAK regression: Tonality's paths, fixed at commit ca47050, were
    REINTRODUCED by later CLAUDE.md regeneration and went uncaught because
    Tonality is UN-GATED — validating both the monitor and "un-gated repos are
    where leaks recur." Fixed a consistency bug: `leak_scan.py` had drifted
    from the `./verify` leak_gate (missing the `%`/`@` placeholder filters +
    the .leakcheck-allow honoring) → the monitor false-flagged repos the gate
    passed; re-synced, with a comment that the two detectors must stay
    consistent. STATUS.md gitignored (it names private repos — committing it
    to public autonomous would be the cross-repo leak the monitor hunts).

31. **CI-minutes budget: economical triggers, cancel superseded, heavy builds
    stay local** (2026-07-20, after the human hit the free-tier private-repo
    Actions limit). Only PRIVATE repos spend minutes (2000/mo free; public
    unlimited); the drain is private + heavy (JUCE/C++/`auval` — macOS runners
    at ~10× Linux). Kit CI template now defaults: triggers = PRs + push-to-main
    only (feature-branch feedback still via the PR), `concurrency` cancels
    superseded runs, `paths-ignore` skips docs-only, and `verify full` (auval/
    codesign) stays out of CI (local/human). Contrast Decision 26 (get CI
    running everywhere) — this is HOW, economically. Rejected: on-every-push
    everywhere (what exhausted the quota) and moving heavy repos public just
    for free minutes (visibility is an IP decision, not a CI one — VISIBILITY.md).
    Retrofit propagates the economical template; existing repos' agents adopt it.

30. **ROADMAP carries Prior-Art bookend phases (agent swarm)** (2026-07-18,
    user). Every scaffolded ROADMAP includes an EARLY "Phase 0 — Prior-art
    landscape" (fan-out research before the design is committed: existing
    solutions, papers, patents, competing products, failure modes → reflected
    in design + DECISIONS) and a LATE "pre-ship Prior-art & IP re-scan"
    (re-run before public release; patent/IP landscape for anything
    commercializable, per the disclosure-timing asymmetry in VISIBILITY.md).
    Findings live in `docs/prior-art.md`, dated + cited. In the ROADMAP
    skeleton (kit/scaffold-agentic-harness.prompt.md). Rationale: the swarm
    reaches adjacent domains a single searcher misses (basin-escape, per the
    methodology research); early prevents reinventing/landmines, late catches
    drift + protects IP before the irreversible act of disclosure. Kit-level,
    not a doctrine tenet (budget; it's a ROADMAP-artifact rule).

29. **Foreign-scaffold override clause: standard mechanisms, project
    substance** (2026-07-16, user). Chat-exported kits (a Claude session
    exporting a starter scaffold) conflict with the spinup/retrofit protocol.
    Reconciliation rule, now in ONBOARDING + /retrofit: for any function the
    ecosystem kit provides, the kit's mechanism REPLACES the exported one
    (two half-compatible mechanisms = drift by construction); the exported
    kit's project-specific substance is MIGRATED into standard slots
    (§Domain, ROADMAP, DECISIONS, LIBRARY seeds, bespoke checks → verify
    targets) BEFORE anything is deleted; unmappable content is surfaced to
    the human, never silently discarded. Map first, replace second, delete
    only what has been mapped. Rejected: letting exported conventions stand
    alongside kit conventions (dual mechanisms) and wholesale replacement
    (destroys idiosyncratic project value — often the bespoke checks).

27. **Privacy is enforced by a gate, not a sweep** (2026-07-13). `leak_gate` is
    now kit-core: a self-contained bash function in every project's `./verify`
    (so it blocks the Stop hook AND CI from one artifact — a repo must be
    verifiable without autonomous cloned, hence the deliberate copy rather than
    a shared import). Doctrine tenet added: "Never commit machine identity."
    `governor/leak_scan.py` demoted to fleet *backstop* (un-gated repos +
    cross-repo private-name exposure, which a per-repo gate structurally cannot
    see). Rationale: a monthly sweep leaves a leak live for up to 30 days; a
    commit-time gate makes it zero. History remediation: see
    governor/HISTORY-REMEDIATION.md — verdict is "don't, except dispatch (whose
    bad blobs are unpushed, so rewriting is free)"; a rewrite cannot un-expose
    what is already public, so it buys little at real cost.
    **Self-audit (uncomfortable, recorded):** autonomous itself is 3/8 on the
    harness it defines — missing CLAUDE.md, manifest, knowledge loop, traces,
    hooks — violating its own Decision 11. Retrofitting the standards repo is
    now a tracked task; the session's real lessons (exec-bit, bare-except
    swallowing an import error, `\s` dead in POSIX ERE) currently have no
    durable in-repo home, which is exactly what a LIBRARY is for.

26. **CI is a kit-core property: GitHub Actions runs `./verify fast` on every
    push/PR** (2026-07-13, user goal "every project runs CI"). Not new checks —
    the cloud runs the project's one oracle, mirroring the local Stop-hook gate.
    Reference workflow added to autonomous (`.github/workflows/ci.yml`);
    template at `kit/templates/ci.github.yml` ships via `/spinup`, retrofits
    via `/retrofit`. Nuances recorded: needs a remote; `verify full` runs in CI
    only where the runner supports it (audio-plugin auval/codesign is macOS-only
    + human-run → CI `fast` only); private repos draw Actions-minutes quota.
    Rollout respects writes-stay-home: each repo's residents add their own
    workflow (autonomous done as reference; others via their agents or explicit
    human authorization). This is also the required-checks foundation the P2
    merge queue assumes.

25. **Model-routing rule generalized: pin explicitly + cap at Opus**
    (2026-07-13, human — "better than 'never Fable'"). Supersedes the
    Fable-specific framing of #23. Two rules attacking the actual failure mode
    (silent inheritance): (1) every agent's model is PINNED at spawn, never
    inherited from the session/parent default; (2) never exceed the latest
    Opus — the Claude 5 flagship family (Fable) or any future above-Opus tier
    is used only on explicit human request. Durable (a ceiling, not a name
    that goes stale) and root-cause (the accident was an inherited tier, not a
    named one). In DOCTRINE.md "Model routing (pin explicitly; cap at Opus)".

24. **Correction to #23: the Fable rule lives ONLY in DOCTRINE.md, not
    duplicated in the global CLAUDE.md** (2026-07-13). #23 also added a direct
    hard-rule line to the global `~/.claude/CLAUDE.md` — that violated
    INSTALL-GLOBAL.md's "never edit doctrine in the global file; redundant
    copies drift" split rule, AND it does not propagate (global files are
    machine-local, never synced). Removed it. The DOCTRINE.md tenet + the
    `@import` every machine's global file already carries is the single source
    and the propagation mechanism: a machine gets the rule by `git pull` on
    autonomous — nothing to hand-edit per machine. The "belt-and-suspenders"
    instinct was wrong here: if the import fails, ALL doctrine fails visibly,
    so one duplicated rule buys nothing.

22. **Licensing: public showcases get PolyForm NC; private commercial
    candidates stay unlicensed until productization** (2026-07-13, human).
    Tonality + Audiology carry PolyForm Noncommercial 1.0.0 (grant NC use,
    reserve commercial to the owner). The private music repos get NO license
    deliberately — a license grants rights, and you don't grant rights on
    something you may sell; private + unlicensed = all-rights-reserved =
    maximum optionality; choose a license per product at the productization
    decision. Rejected: applying PolyForm NC to the private repos too (would
    grant NC rights that could undercut a future paid product). Detail:
    VISIBILITY.md → Licensing decisions.

21. **Repo visibility policy: novel music IP private, infra/methodology public**
    (2026-07-13, human). Disclosure is irreversible and starts patent clocks;
    private preserves optionality at ~zero cost. Music/audio devices → private
    by default (Tonality + Audiology kept public as resume showcase);
    infrastructure + the methodology → public (portfolio/credibility);
    client-confidential → private. Full policy + the actionable per-repo list:
    VISIBILITY.md. Sweep gained an opt-in `--visibility` gh check (network;
    outside the deterministic core). Corrected a prior error: harness-grader
    is PRIVATE, not public (I had conflated remote-presence with public-ness).
    Visibility changes are the human's to run (`gh repo edit … --visibility …`)
    — an access-control action, not mine.

20. **Human-epistemics methodology is a sibling project; its grounding is
    harvested here** (2026-07-13, user-approved "do both"). The user's document
    "The Applied Epistemics of AI Integration" is scaffolded as its own project
    (`ai-integration-methodology/`, rung 1) — the human-epistemic half of the
    practice, distinct from autonomous's agentic/deterministic half and carrying
    a consulting-product identity. autonomous harvested only the citable
    grounding: research/2026-07-13-human-ai-epistemics-delegate52.md (DELEGATE-52
    + a seven-mode failure taxonomy, each mapped to the doctrine it validates)
    and a new doctrine tenet "Human epistemic discipline at the gates" (the
    human's share of friction the machine can't enforce). DELEGATE-52's primary
    is flagged attributed-not-verified — booked for the next landscape audit.
    Rejected: merging the methodology into autonomous (blurs two sharp things;
    mixes a business offering into dev infrastructure).

19. **`/spinup --composite` variant adopted** (2026-07-13, user-approved).
    The composite-project pattern (umbrella repo + shared contract + N
    contract-bound module territories under a `modules_dir/`, rung 2→3 by
    default) is now canonical in ONBOARDING Part 2 and wired into the spinup
    command. It is the organ model applied intra-repo (territory = subdir, not
    a repo). First worked example: Orrery (DECISIONS there #5–9). Rejected:
    repo-per-module for composites (forces a freely-changing seam into a
    cross-repo versioned contract — see Orrery #6). Kit-v2 will formalize the
    `composite` manifest schema.

13. **Replication/onboarding instructions live in this repo (ONBOARDING.md),
    not a separate overview repo** (2026-07-10). An overview repo would have
    to describe this repo's content — duplication, hence drift — and the
    other machine's first step is already "clone autonomous"
    (INSTALL-GLOBAL.md). Rejected: separate repo; docs inside distillery/
    dispatch (they're execution tracks, not the front door). Noted
    dependency: replicating the execution tracks on another machine requires
    them to get remotes first (pending user's visibility call).
    [Resolved 2026-07-10: remotes created — github.com/Lifted-Truck/
    distillery and /dispatch, both pushed.]
14. **Ecosystem sweep/watch allowlist is canonical in `registry.json`**
    (2026-07-10, user-specified). Scope: `~/Documents/Claude` immediate
    children minus `Projects`, with `synthetic-worlds` as a GROUP (its ~16
    children are each independent projects); plus `~/Documents/Tonality`,
    `tonality-core`, `tonality-Live`, `substack2pdf`, `ableton-wrangle`.
    Rule-based (self-maintaining as folders are added), not enumerated.
    Harness/loop status is DERIVED at sweep time, never hand-maintained —
    un-normalized projects are swept-and-marked, so normalization is an
    incremental visible retrofit, never a sweep blocker. Per-consumer flags
    (dispatch `public:`) layer in consumer configs. Rejected: per-consumer
    duplicate rosters (drift) and hand-maintained status fields (stale by
    construction).
15. **First kit-v2 contracts shipped: `library-entry.1` and `status.1`, plus
    the sweep primitive** (2026-07-10, answering briefs distillery-001 and
    dispatch-001; both balls returned to consumers). Contracts live in
    `kit/contracts/` (one canonical home; loop prompts stay canonical for
    behavior); sweep lives in `kit/sweep/` (stdlib-only, tested, registry-
    driven, consumer-owned ledgers). `public:` deliberately excluded from
    STATUS — publishability is consumer policy (a project can't flag itself
    into a publication). This repo now runs its own `./verify` (fast: sweep
    tests + artifact parsing + structure; full: +live-registry smoke — 42
    projects resolve). D0/E0 manifests treated as ratified per user
    go-ahead; D1/E1 are the open fronts.
16. **Model-tier selection is human-gated, ecosystem-wide** (2026-07-11,
    user mandate). The governor/watchdog/conductor never auto-swaps model
    tiers, and automated threat-analysis / security-scanner integrations
    that can trigger provider-side model demotion are excluded from the
    stack — the user has tripped such a demotion before and escalating or
    changing models is always their explicit decision. Any candidate tool
    carrying such a component is flagged for human review, never silently
    adopted. (Context: review of the `fleet` supervisor repo — its
    mechanisms are catalogued as conductor prior art in ROADMAP; its
    multi-backend model routing would, if ever adopted, keep tier
    selection human-gated per this decision.)
17. **Interim model-routing defaults** (2026-07-11, user): top-level/lead
    agents default to the **latest Opus**; subagents default to the
    **latest Sonnet**; **Haiku** is pinned for verbatim-report and
    read-only-scout class tasks (the harness `verifier` — run the oracle,
    report verbatim, localize the failure — and the built-in Explore
    scout, which is already Haiku). Model-tier upgrades beyond these
    defaults are the user's explicit per-session call (Decision 16).
    Revisit when the user changes plan/lineup; partially resolves DESIGN
    §8 open question 5 for the interim.
18. **Clarifies 17 — Opus covers top AND mid-level agents** (2026-07-11,
    user). The dividing line is role shape, not hierarchy depth: **Opus for
    judgment-bearing roles** (lead sessions, organ leads, critic,
    coherence-critic, curator promotion judgment, distillery analyst);
    **Sonnet for scoped execution** (implementer-class: build to a brief
    with acceptance criteria); **Haiku for verbatim-fidelity/scout roles**
    (verifier, Explore). The harness trio already conforms (critic was
    always Opus); future kit-v2 profiles pin per this rule.
