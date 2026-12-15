# autonomous — ROADMAP

> **Single source of truth for project direction.** Any forward-looking
> statement anywhere else (README, DESIGN.md, docstrings) defers to this file.
> Phase gates are never weakened to pass. A phase closes only when its gate is
> green.

## Build sequence (phase-gated)

- **Phase C0 — Consolidation.** Pull the ad-hoc corpus into this repo;
  doctrine single-sourced; pointers wired (global CLAUDE.md, tombstones);
  pushed to the remote.
  *Gate: no editable artifact exists in two places (dedup sweep clean); global
  CLAUDE.md imports doctrine/ and a fresh session sees the doctrine; remote
  up to date.* **← current phase**
- **Phase P0 — Enforcement floor.** Territory PreToolUse hooks; HALT sentinel;
  watchdog skeleton (deterministic, no model calls); kit-v2 core layer.
  *Gate: adversarial tests — an agent instructed to write outside territory is
  blocked; HALT stops a running fleet mid-task; a budget trip fires from
  outside the agent process.*
- **Phase P1 — One organ, real loop.** Single organ + `./verify` + merge queue
  on a toy codebase; fresh-context shift rhythm; enforced reflection via Stop
  hook. *Gate: N unattended shifts complete tasks with zero human touches;
  every shift leaves journal + handoff artifact.*
- **Phase P2 — Two organs, one seam.** Contract dir; interface-first protocol;
  consumer contract tests; task ledger; graph.json + generated boundary
  linter. *Gate: a cross-organ change lands end-to-end via PROPOSAL → contract
  commit → both sides green → queue merge.*
- **Phase P3 — Memory + curator.** Leaf loops per organ; audit promote-up;
  curator down-propagation (targeted, slot-budgeted). *Gate: a lesson learned
  in organ A demonstrably changes organ B's behavior.*
- **Phase P4 — Full governor + first real project.** Coherence critic; metrics
  dashboard (visual-first STATUS); escalation paths. *Gate: a full simulated
  incident (injected oscillation, injected gate-weakening) is caught and
  halted without human detection.*

## Ecosystem tracks (parallel development across repos)

The broader structure the phases above serve. Each track is a separate repo
with its own ROADMAP; this section owns only the cross-track sequencing and
seams. Exchanges between tracks go through `integrations/` per the
INTEGRATIONS policy.

- **Track A — autonomous (this repo): standards + kit + governor.**
  Phases C0/P0–P4 above and kit v2. Provides: doctrine, kit core (incl. the
  STATUS surface and LIBRARY entry schema — briefs dispatch-001 /
  distillery-001, both ball: provider, respond-by 2026-07-24), the sweep/SCAN
  primitive extraction, harness profiles.
- **Track B — distillery (`~/Documents/Claude/distillery/`): global memory.**
  The two-pool system (Decision 11): append-only stream + analyst + distilled
  pool. Phases D0–D4 in its ROADMAP. Seams: consumes LIBRARY schema + sweep
  primitive (Track A); autonomous P3 down-propagation consumes its distilled
  pool (gates implemented there, spec canonical here — per distillery-001).
  *Daily sweep wired 2026-10-25 (Decision 101; distillery decision 23):* the
  writer lock, `bin/daily` in its own worktree, one PR a week, started by
  `kit/hooks/distillery-daily-async.sh` at session start. D3, the analyst, is
  the next build and the part that makes it a learning loop.
- **Track C — dispatch (`~/Documents/Claude/dispatch/`): progress publishing.**
  Deterministic collector → FACTS → styled digest → fenced AI narration →
  human-gated publish. Phases E0–E4 in its ROADMAP. Seams: consumes the
  STATUS surface (Track A; degrades visibly until it ships); later consumes
  distillery lesson-highlights (needs D4).
- **Track D — landscape audit (no repo; runs against Track A).** Monthly
  propose-only research pass over the external field (see Deferred);
  bibliography is its ledger.

**Execution-project registry** (leaf repos running the harness kit; they
consume Track A standards and feed back only through their group scope's
knowledge-loop harvest — listed so the governor and audits know they exist,
not for cross-track sequencing):

- **HYPERSAW / horde** (`~/Documents/Claude/synthetic-worlds/horde/` — folder renamed from `HYPERSAW` 2026-10-04; correspondent name unchanged — public:
  github.com/Julian-B-Smith/horde) — coupled-oscillator synthesizer plugin
  (CLAP/VST3). Spun up 2026-07-17 via /spinup; manifest ratified same day;
  rung 2; CI mirrors the Stop hook (`verify fast` only — audio Layer-E is
  macOS-local). First registered execution project. Future consumer of
  Tonality (brief due at its Phase 3); registered here at human direction
  during its ratification gate.
- **FOUNDATIONS** (`~/Documents/Claude/synthetic-worlds/FOUNDATIONS/`, private:
  github.com/Julian-B-Smith/FOUNDATIONS) — C++ infrastructure library for
  synth/MIDI plugins (parameter registry, modulation, scoped presets, voice
  architecture, signal graph, event pipeline, musical-context blackboard). Owns
  no novelty; owns the contracts novelty plugs into. Spun up 2026-08-08 via
  /spinup (composite variant); manifest RATIFIED 2026-08-09; rung 2
  (human-chosen — earned by the §7 Mediator critic-profile and bit-parity
  extraction oracles; rung 3 explicitly not earned). CI mirrors the Stop hook
  (`verify fast`, ubuntu; `full` is macOS-local — `auval`/codesign — per
  Decision 31). Phase: F0 closed, F1 prior-art complete, F2 = HYPERSAW
  extraction behind a bit-parity gate.
  **This is the first registered project that is UPSTREAM of other registered
  projects** — provider to HYPERSAW, Morphos, unified-pm, spectrogen,
  refraction-bench, Place, quantum-morph, auricle; consumer of autonomous,
  Tonality, tonality-core. That is why it is a track entry and not merely a
  registry line: an F2 slip moves HYPERSAW's schedule, and a contract-version
  event moves all of them at once. **It is therefore the first entry here whose
  phase state is a cross-track ordering constraint** — see the constraints list
  below. Registered per brief `foundations-001` (Decision 38).
- **plainsynth** (`~/Documents/Claude/synthetic-worlds/plainsynth/`) — a
  deliberately boring generic synth (sine/saw/noise) that exists as a
  **validation instrument for FOUNDATIONS**: it consumes the header-only C++20
  core and proves the seam works before anything interesting depends on it.
  Manifest RATIFIED 2026-08-12. Full harness + CI. First registered consumer
  of FOUNDATIONS whose only purpose is to be a consumer — listed so the
  eight-way fan-out in constraint 4 has a canary.
- **spectral-morph** (`~/Documents/Claude/synthetic-worlds/spectral-morph/`)
  — research phase mapping the algorithm space for musical morphing between
  two sounds (transformation, not mixture). Manifest structured
  (`ratified: null`, state in ROADMAP). Full harness + CI. FOUNDATIONS lists
  it `deferred` with `revisit_at: "when it ships a deployable"` — its own
  first artifact, not a FOUNDATIONS phase.
- **mind-lathe** (`~/Documents/Claude/mind-lathe/`, **private**) — the public
  static site at the root of mindlathe.xyz (Vite/React/TS, pre-rendered).
  Spun up 2026-08-15, manifest PROVISIONAL awaiting ratification. Consumes
  autonomous + life-os tooling conventions. **Standing constraint carried
  from its Life-OS brief:** the hidden hub path must never appear in public
  OUTPUT. Note the object of that rule is the *built artifact* — the repo is
  private and can stay so indefinitely; what is public is the served page.
  Checked 2026-08-15: `vite.config.ts` names the prefix in a source
  comment, and `dist/` (index.html + bundle) contains the domain only, no
  `/lathe` path. Clean. The check worth keeping is "grep the build, not the
  source" — a comment never ships; a `base`/route string does.
- **Sluice** (`~/Documents/Claude/synthetic-worlds/Sluice/`, private:
  github.com/Julian-B-Smith/Sluice) — morphable FX network: shifters, delays,
  allpasses, combs and filters composed in a per-sample feedback graph and
  morphed as a whole; C++ `netcore` library + CLAP effect + browser lab twin.
  Spun up 2026-09-15 via /spinup as NETWORK, named Sluice by the human the
  same day; manifest PROVISIONAL pending the review gate; kit 2.6.0 (gates
  vendored, leak / private-name / lab-determinism gates proven on plants);
  rung 2; CI mirrors the Stop hook (`verify fast` only — C++/host work is
  macOS-local). Consumes FOUNDATIONS (brief `network-001` filed there
  2026-09-15) and autonomous; consumed by HYPERSAW/horde as a flat parameter
  surface including routing coefficients (spec v0.2 §14). Registered per brief
  `sluice-001`; `registry.json` already sees it by the immediate-children rule.
- **culture** (`~/Documents/Claude/culture/`, github.com/Julian-B-Smith/culture)
  — a cellular automaton in which natures succeed one another: starts as
  Conway's Life, and when the frontier produces a configuration more improbable
  than its own history, a new Life-like rule is derived from it and contests
  the torus. `libculture` (pure C++20 deterministic core), a headless trace CLI,
  a native macOS viewer with ambient sonification; port-pinned to a JS reference
  by bit-exact goldens. Spun up 2026-10-01 at kit 2.6.5; survey and
  ratification by poll; rung 2; attended sessions only. Standalone (consumes
  nothing, consumed by none; a FOUNDATIONS or Reverb Station brief is a later
  recorded decision). Registered at the human's request 2026-10-02, no brief
  filed; notice `autonomous-culture-intake` covers the charter's missing
  Mailbox section.
- **loupe** (`~/Documents/Claude/loupe/`, github.com/Julian-B-Smith/loupe;
  working name) — makes a codebase legible: a deterministic crawler builds the
  full dependency graph, agents turn it into a navigable visual map, and a
  conservation check proves after every agent edit that no node or edge was
  lost. Ships first as a Claude Code skill run in a target repo; first client
  horde. Spun up 2026-10-01 at kit 2.6.5; survey and ratification by poll;
  rung 2; supervised sessions. **Open:** its manifest has it write
  `.loupe/current/` and a `loupe-history` branch inside horde's repo — who runs
  those writes decides whether that is a resident using a tool or a visitor
  writing in another tree (writes-stay-home); notices filed to both repos
  2026-10-02. Registered at the human's request, no brief filed.
- **MAW** (`~/Documents/Claude/synthetic-worlds/Maw/`, private:
  github.com/Julian-B-Smith/Maw) — multi-stage waveshaper / saturation /
  distortion module (three morphable stages, fourteen curves, five
  topologies, inertia / ecology / flux) that HYPERSAW's horde device hosts as
  FX-C. Library/engine: C++ core behind a FOUNDATIONS-conformant module ABI
  (M1) plus a headless test harness; the JS prototype in `lab/` is the R&D
  twin and, once a Phase P audit ratifies it, the parity reference. No plugin
  of its own. Spun up 2026-09-19 via /spinup on kit 2.6.2 — survey by poll,
  manifest RATIFIED by poll the same day (the first repo born under Decision
  74); gates vendored (leak, private-name, determinism-smoke, battery-ledger
  proven); rung 2; CI mirrors the Stop hook (`verify fast` only). Consumes
  autonomous and, from M1, FOUNDATIONS; consumed by HYPERSAW/horde as FX-C
  (notice `maw-notice-spinup` in their tree). Registered per brief `maw-001`;
  `registry.json` already sees it by the immediate-children rule.
- **Bulwark** (`~/Documents/Claude/synthetic-worlds/Bulwark/`, formerly
  Dynamite; github.com/Julian-B-Smith/bulwark; created public, ruled private
  for now on 2026-10-08, Decision 88, and the flip is the human's) is horde's
  dynamics family: one detector-and-gain core with three faces (Compressor,
  OTT, Limiter/clipper), hosted by horde as FX-rack modules. The FX design
  lab's compressor is its R&D twin and, after a one-time audit, its port
  reference. No plugin of its own. Spun up 2026-10-02 via /spinup on kit
  2.6.5 (survey by poll), with leak, private-name, structure, manifest and
  lab-determinism gates. Rung 2; CI mirrors the Stop hook (`fast` only).
  Consumes autonomous and, from M1, FOUNDATIONS; consumed by horde (notice
  `dynamite-notice-spinup` in their tree). Registered per brief
  `dynamite-001`; `registry.json` sees it by the immediate-children rule.
- **Scape** (`~/Documents/Claude/synthetic-worlds/Scape/`;
  github.com/Julian-B-Smith/scape; created public by the human's choice,
  Scape D-001; ruled private for now on 2026-10-08, Decision 88, and the
  flip is the human's) is horde's reverb: pre-delay, early reflections,
  diffusion, an FDN with damping, and swarm/Kuramoto delay modulation. It
  was spun out of horde like MAW and Sluice. It is a C++ core behind a
  FOUNDATIONS-shaped module ABI (M1) plus a headless harness. The browser lab
  is the R&D twin and, after the Phase A audit-fix gate, the parity
  reference. No plugin of its own. Spun up 2026-10-02 via /spinup on kit
  2.6.5, with leak, private-name and determinism-smoke gates. Rung 2; CI
  mirrors the Stop hook (`fast` only). Consumes autonomous and, from M1,
  FOUNDATIONS; consumed by horde as an FX-rack module (notice
  `scape-notice-spinup` in their tree). Registered per brief `scape-001`.
- **Echo** (`~/Documents/Claude/synthetic-worlds/Echo/`; PUBLIC,
  github.com/Julian-B-Smith/Echo, by the human's choice, kept public by
  Decision 104) is horde's standard delay: free or synced time with left and
  right offsets, stereo, ping-pong and mid/side routing, feedback with
  filters at the input, in the loop and at the output, repitch by two laws,
  tempo following and line modulation. It was spun out of horde like Scape,
  Bulwark and Sluice. It is a header-only C++20 core behind a local shim in
  FOUNDATIONS' FX-operator shape, plus a browser listening twin that is
  never a parity target. No plugin of its own. Spun up 2026-10-19 via
  /spinup on kit 2.10.0 (survey by poll), with leak, private-name, legal,
  manifest and intake-pin gates. Rung 2; CI runs `fast` on Linux/GCC with
  ASan and UBSan. Consumes autonomous and, from M3, FOUNDATIONS; consumed by
  horde as an FX-rack module (notice `echo-notice-spinup` in their tree).
  Registered per brief `echo-001`; `registry.json` sees it by the
  immediate-children rule.
- **Arp** (`~/Documents/Claude/synthetic-worlds/Arp/`; PUBLIC,
  github.com/Julian-B-Smith/Arp, by the human's choice, kept public by
  Decision 104) is horde's note-generation home: the simple arpeggiator for
  horde 1.0, then step sequencing and generative MIDI after 1.0. It was spun
  out of horde like Echo. It is a pure C++ note processor plus a browser
  listening twin that is never a parity target. No plugin of its own. Spun
  up 2026-10-21 via /spinup on kit 2.10.0 (survey by poll), with leak,
  private-name, manifest and intake-pin gates. Rung 2; CI mirrors the Stop
  hook (`fast` only). Consumes autonomous and, from M3, FOUNDATIONS (note
  vocabulary); consumed by horde ahead of its engine (notice
  `arp-notice-spinup` in their tree). Registered per brief `arp-001`;
  `registry.json` sees it by the immediate-children rule.
- **Weir** (`~/Documents/Claude/synthetic-worlds/Weir/`; PRIVATE,
  github.com/Julian-B-Smith/weir, by the human's choice, Weir D-001, which
  matches the private-by-default rule) is horde's filter library: framework-
  free C++ filter DSP, every type behind one interface, run as a per-voice
  stereo instance. It starts from horde's filter lab and its C++
  transcription, but the C++ leads: the lab is a starting point, not a
  parity target. No plugin of its own. Spun up 2026-10-28 via /spinup on kit
  2.10.0 (survey by poll, manifest ratified by poll, Weir D-002), with the
  day-zero manifest gate and its planted faults. Rung 1. Consumes
  autonomous; consumed by horde for the engine's per-voice filter slot and
  the FX filter module (notice `weir-notice-spinup` in their tree).
  Registered per brief `weir-001`; `registry.json` sees it by the
  immediate-children rule.
- **Kiln** (`~/Documents/Claude/synthetic-worlds/Kiln/`; PRIVATE,
  github.com/Julian-B-Smith/kiln, by the human's choice, Kiln D-001, which
  matches the private-by-default rule) is horde's EQ and drive: two hosted
  FX modules, a parametric EQ and a simplified drive, in one framework-free
  C++ library, each built to horde's rack-slot contract the way Bulwark is.
  No plugin of its own. Spun up 2026-10-29 via /spinup on kit 2.10.0
  (survey by poll, manifest ratified by poll, Kiln D-002), after the human's
  ruling "EQ + Drive, one new repo" (horde ADR-313), with the day-zero
  manifest gate and its planted faults. Rung 1. Consumes autonomous and
  FOUNDATIONS (the module ABI); consumed by horde as two FX-rack modules
  (its spin-up notice in their tree). Registered per brief `kiln-001`;
  `registry.json` sees it by the immediate-children rule.
- **Mangle** (`~/Documents/Claude/synthetic-worlds/Mangle/`; PRIVATE,
  github.com/Julian-B-Smith/Mangle, by the human's choice, Mangle D-001,
  which matches the private-by-default rule) is one hosted FX module for
  horde: seven crush modes (six that starve one representation of the
  signal and rebuild it naively, plus a classic bit and rate crusher) in one
  framework-free C++ library, built to horde's rack-slot contract like
  Bulwark and Kiln. No plugin of its own. Spun up 2026-10-30 via /spinup on
  kit 2.10.0 (survey by poll, manifest ratified by poll, Mangle D-003), at
  the human's request (horde ADR-331), with the day-zero manifest gate and
  its planted faults. Rung 1. Consumes autonomous and FOUNDATIONS (the
  module ABI, and an FFT); consumed by horde as one FX-rack module (its
  spin-up notice in their tree). Registered per brief `mangle-001`;
  `registry.json` sees it by the immediate-children rule.
- **Holystone** (`~/Documents/Claude/Holystone/`; PRIVATE,
  github.com/Julian-B-Smith/Holystone, main pushed 2026-12-07 and its first
  CI run green; README: `~/Documents/Claude/Holystone/README.md`) is an agent/AI-tooling
  engine. Its bundled GUI is one client of an in-process TypeScript API
  (Node >= 23.6, zero dependencies), and any other service can replace the
  GUI by calling that same API. Deterministic code owns scheduling,
  validation, state and metrics; models never sit in those paths. Spun up
  2026-12-07 via /spinup on kit 2.10.0 (survey by poll, manifest ratified by
  poll the same day). Rung 1. Both provider and consumer: Rhumb, possibly
  Prima Materia, autonomous, dispatch, distillery and planned projects. The
  seams are not named yet (its ROADMAP OQ-2), so no intake briefs have been
  filed in either direction. Registered at the spin-up session's request
  (ONBOARDING Part 2 step 8), with the human's approval, no brief filed;
  `registry.json` sees it by the immediate-children rule.
- **opportunity-scanner** (`~/Documents/Claude/opportunity-scanner/`,
  no remote yet — local-only) — marketplace-surface scanner: a Markdown+YAML
  registry/signals/trials corpus as the durable product, with disposable
  Python adapters, a niche scanner, and emergence/exit watchers over it. Spun
  up 2026-09-17 via /spinup on kit 2.6.0; manifest PROVISIONAL pending
  ratification; rung 1 (single thread, sequential human-gated build order;
  rung 2 is a recorded Phase-2 decision if hollowness assessment fans out).
  CI mirrors the Stop hook (`verify fast` on ubuntu; `full` = adapter health,
  network, human-run). Consumes autonomous only; no consumers — a registry
  line, not a track. Registered per brief `opportunity-scanner-001`;
  `registry.json` already sees it by the immediate-children rule.
- **mindlathe-design** (`~/Documents/Claude/mindlathe-design/`, **private**) —
  the Mindlathe design system in the form Claude Design consumes: 23
  self-contained HTML specimen cards + canonical `tokens.css`. Spun up
  2026-09-03 at kit 2.6.0 (vendored gates), rung 1, manifest PROVISIONAL.
  Provider to mind-lathe (tokens, hash-pinned); Life OS likely later. Oracle
  is invariants-only with self-proving detectors; headless render deferred on
  a dependency decision. (Registered via brief mindlathe-design-002 — the
  first thread filed carrying `seq:` and `cites:` under Decision 67.)
- **juce-rag** (`~/Documents/Claude/juce-rag/`) — deterministic grounding
  layer over JUCE documentation, built for coding agents. Manifest
  structured (`ratified: null`). Full harness + CI. Its retrieval tools are
  the high-risk MCP shape (path + pattern args touching the filesystem) —
  first in line for the MCP-server sweep (LIBRARY L0003 check).
- **ANTIPHON** (`~/Documents/Claude/synthetic-worlds/Antiphon/`, public:
  github.com/Julian-B-Smith/antiphon) — quantized harmonic companion for Ableton
  Live (live regime only; the offline harmonizer is Wend's `harmonize` mode).
  Spun up 2026-07-13 via /spinup; rung 1 (single thread); CI mirrors the Stop
  hook (`verify fast`; Layer-E needs a live Ableton set and is not runnable on
  a runner). **Status: deliberately dormant** — feature work gated on three
  unmet spin-up conditions (Wend H2 passes; a demonstrated live-regime need; a
  measured quantization ceiling). Green oracle, no activity expected. Future
  consumer of **Wend** (frozen `HarmonicSpine` + pinned voice stage) and
  **Tonality** (analysis slices); briefs deliberately unfiled until the
  conditions hold. Listed per brief `antiphon-001`; dormancy is also declared
  machine-readably in its manifest (`dormant.review_by`), which is what the
  governor actually reads — this prose entry is for humans.

**Cross-track ordering constraints (the only ones):**
1. Kit v2 core's STATUS + LIBRARY-schema artifacts unblock dispatch E1
   (fully) and distillery D1 (validation half) — answer both briefs early.
2. The sweep primitive should be extracted ONCE (Track A, from
   loops/audit-loop's SCAN) before D1/E1 build their own — or D1/E1
   build minimal local versions behind the same interface and swap in
   (degrade-visibly rule applies to internal seams too).
3. autonomous P3 must NOT build a second distilled pool — it consumes
   Track B's (D4).
4. **FOUNDATIONS F2 gates HYPERSAW's extraction work**, and any FOUNDATIONS
   contract-version event is a fan-out to all eight registered consumers.
   This is the first ordering constraint in this list that originates in an
   execution project rather than in Track A — execution projects were assumed
   to be leaves ("they feed back only through their group scope's
   knowledge-loop harvest"), and FOUNDATIONS is not one. The assumption stands
   for every other entry; it needed naming rather than silent amendment.
5. Everything else proceeds in parallel without coordination.

**Ecosystem-lead milestone (decision-in-principle, gated).** Once distillery
D4 + autonomous P3 are green, evaluate promoting **distillery to operational
lead** of the ecosystem — the analyst is the natural seed of the
ecosystem-level curator/governor, and the operator should be a separate
entity from the standards body (separation of powers: the repo that defines
gates shouldn't be the one operating under them day-to-day). autonomous
remains the doctrine/kit/protocol home either way. Gate for the handoff: the
distillery analyst has produced ≥N ratified promotions with zero poisoning
incidents, and the governor's curator role runs against distillery pools in
a full simulated cycle.

## Parallel track — Kit v2 ("the harness factory")

Built alongside P0–P2, since the phases consume its profiles as they emerge.
Spec: DESIGN.md §6. First profiles needed: `organ`, `watchdog`, `conductor`
(P0/P1); then `verifier`/`critic` (P1), `curator` (P3), `coherence-critic`
(P4). Kit v2 ships INSIGHTS v2: every prescription cites its evidence in
`research/`.

**Shipped so far** (2026-07-10/11): `kit/contracts/library-entry.md` (v1),
`kit/contracts/status.md` (v1), `kit/sweep/` (the shared SCAN primitive,
tested, wired into this repo's `./verify`), `kit/commands/spinup.md` +
`kit/commands/retrofit.md` (greenfield and catch-up wrappers over the
ONBOARDING procedures — the retrofit command is the manual forerunner of
the kit-v2 retrofit path for the 42-project roster). Next kit items: the
STATUS writer (`write-status` + hook wiring), the survey→manifest
scaffolder, first profiles.

## Parallel track — Harness pruning and change audit (proposed)

Proposal: `research/proposals/2026-12-12-harness-pruning.proposal.md`
(Decision 110). Prune the doctrine to what still earns its place on the
current model, and measure every harness change before and after. **Status:
not started.** H0 waits on the proposal's open questions 1–3 (which projects
collect first, the `/breakdown` survey cap, and where the private metrics
store lives).

- **H0 — Baseline.** The session rating and automatic signals start
  collecting. *Gate: at least 1 week of baseline on two active projects;
  no personal data in this repo.*
- **H1 — Rule inventory.** Every rule gets an ID and a bucket (boundary,
  human-facing, model patch). Read-only. *Gate: the inventory covers every
  file in scope, and each kept rule names its reason or its reader.*
- **H2 — Replay set.** 8–12 past tasks frozen with acceptance criteria.
  *Gate: each one runs in a worktree against the current harness and passes
  its criteria.*
- **H3 — First measured change.** The pruned-doctrine diff becomes CHG-001,
  with declared thresholds, an equivalence margin and a token cap; the blind
  judging page and the dashboard come with it. *Gate: CHG-001 reaches a
  verdict by the declared rule; the doctrine diff merges only on "keep".*
- **H4 — Structural proposals.** The proposal's Task 2 items, each measured
  as its own change. *Gate: per change, as declared in its ledger entry.*

## Target consumers / applications

- The user's first target project (shape TBD — organ count and CI choices to
  be sanity-checked against it before P2).
- Every existing project at the Claude root, via kit-v2 retrofits.
- Tonality: first retrofit of the INTEGRATIONS §3 responsibility model.
- **The daily-digest publisher** (separate project, user 2026-07-10): watches
  all development projects and produces a styled end-of-day progress summary
  for the user's website. A pure READ consumer of this repo's substrate —
  traces/, DECISIONS, ROADMAP phase status, git history — which makes it the
  first external consumer-driven contract on the kit's status surface: its
  intake brief should specify exactly what machine-readable status every
  project must expose, and that spec lands in kit-v2 core (a STATUS
  artifact). Shares SCAN mechanics (hash ledger, skip-unchanged) with the
  audit loop and README sweeper; obeys writes-stay-home (never commits to
  watched repos). Overlaps the governor's STATUS.md duty — the digest should
  be a *rendering* of the same data, not a second collector.

**VSM amendment queue (Decision 47 — each item is a separate human
ratification; vocabulary is adopted, machinery is not):**

- **A. S4 freshness + open-PR surfacing in monitor** — `S4-STALE` WARN when
  the newest research artifact / unmerged `landscape-audit/*` branch exceeds
  ~35d, and open PRs in this repo reported as obligations on the human.
  Earned by: PR #2 (the 2026-08 audit) sitting unsurfaced four days.
- **B. "Outside & then" section in STATUS.md** — last audit date, unconsumed
  findings, next run, beside the health rows.
- **C. Environment-watch remit in the landscape-audit prompt** — protocol
  cadence, platform shifts (TCC class), provider policy, CI pricing.
- **D. Algedonic cloud check** — weekly scheduled cloud job, deterministic
  script, GitHub-visible pain only (red default-branch CI, leak_scan on
  public-repo clones), notify on HIGH alone. Earned by the 19-day public
  leak. Local-only pain explicitly out of scope.
- **E (adopted with 47, listed for symmetry): non-adoptions** — no standing
  S4 agent, no resource-bargaining machinery ahead of a running fleet, no
  five-box build-out, no new doctrine tenet.

Full mapping: research/2026-08-14-viable-system-model-mapping.md.

**Human TODO surface — one list of everything in the fleet waiting on the
human (Decision 50, path queued 2026-08-15; human-directed):**

The signals ALREADY exist, scattered across six mechanisms, and nothing
aggregates them into the one question that matters to the person running
this: *what is waiting on me?* Measured at the moment of writing — 8
manifests sitting PROVISIONAL awaiting ratification, surfaced by nothing;
1 open PR; 0 overdue balls (only because ball_scan now exists); 2 uncommitted
mailbox writes; 4 pushes held. In VSM terms this is the S3→S5 channel: the
fleet already attenuates 65 repos into severity rows, but the *human's*
obligations are not a severity class, they are a distinct signal that today
leaks out through the sweep as INFO/WARN noise or not at all.

Path, each rung earned by the one before it:

- **T0 — collector (deterministic, in the governor).** `todo_scan.py`
  reads the existing signals — `ball_scan` (balls on us / overdue),
  `s4_scan` (open PRs, unmerged audits), manifest `status` (PROVISIONAL /
  awaiting ratification), `dormant.review_by` expiries, `LEAK`-class HIGH
  findings, uncommitted mailbox writes, unpushed commits on public repos —
  and emits ONE list with a stable schema: `{source, repo, item, since,
  action, urgency}`. Nothing new is detected; everything is re-read through
  the lens "does this need a human?" Renders as its own STATUS.md section
  and the session brief. **Gate:** every item on the list is something the
  human, not an agent, must do — no agent-actionable item may appear (that
  is the leak_gate of this surface: an agent chore on the human's list
  trains the human to skip the list).
- **T1 — schema + STATUS-surface contract.** The list becomes a
  `todo.1` artifact alongside `status.1`, so consumers render rather than
  re-collect. **This is where dispatch enters** — a "waiting on you" block
  in the daily digest is a *rendering* of `todo.1`, never a second
  collector (dispatch's own E-phase rule). Requires the `status.1` writer
  gap (Decision 45) to close first, or `todo.1` is the second contract with
  zero producers.
- **T2 — project-level TODOs.** Today the fleet-level signals are
  protocol obligations. Per-project TODOs (a ROADMAP phase gated on a human
  ruling; a DECISIONS "open question" awaiting the human) need a
  declaration form — likely a `human_gate:` field on a ROADMAP phase or a
  manifest `open_rulings` list — so residents can raise their hand in a
  shape T0 can read. Ratify the field shape before any repo writes it.
- **T3 — the loop closes.** Marking an item done is *the human doing the
  thing* (merging, ratifying, pushing) and the next sweep observing it gone
  — never a checkbox. Assert the effective state, not the declared one (kit
  gate rule): the TODO list has no "done" button by construction.

Non-goals, stated: no AI in the collector (deterministic by contract, same
as monitor); no per-item nagging or notifications beyond the existing
session brief + algedonic channel; no separate task tracker — the fleet's
files ARE the tracker, this is a lens over them.

**Phase K — Kit currency: one structure at every level (Decision 51,
human-directed 2026-08-17). Six items, ordered by dependency; each gated.**

The human's directive, restated as the phase's purpose: *a human should
learn ONE structure and one command set, and it should hold at every level
of abstraction — session, project, group, fleet.* Everything below is
sequenced so the later items have something concrete to stand on; the last
item is the philosophical frame, deliberately last, because a frame written
before the mechanisms exist is a frame written about nothing.

- **K0 — Kit version, declared.** `kit/VERSION` (semver) + `kit_version` in
  every scaffolded manifest + a `kit/CHANGELOG.md` where every entry names the
  retrofit action it implies. **Why first:** "catch this repo up" is
  unanswerable without a version to catch up TO — today the only way to know
  a repo is behind is to re-derive it (the wrapper-registry failure again:
  no declaration, so drift is invisible until collision). *Gate:* sweep
  reports `kit_version` per repo; a repo with none reads as `pre-K0`, never
  as current.
- **K1 — `/retrofit` rebuilt around K0.** The five behaviours it has are
  right (infer-first, plan-then-pause, append-never-rewrite, never-hide-red,
  the override clause) and are KEPT verbatim; what changes is that it now
  reads the target's `kit_version` and applies CHANGELOG entries in order —
  a *migration*, not a re-scaffold. Idempotent by construction: re-running on
  a current repo is a no-op. Adds the session-boundary artifacts (K3) and
  the ingest structure (K2) as migrations. *Gate:* re-run on a just-retrofit
  repo produces zero diff.
- **K2 — Uniform external-ingest structure.** The human workshops ideas in
  fresh Claude sessions and downloads recommendations, specs, and prototypes
  into repos with no known landing zone. Standard: `intake/` at repo root,
  `intake/README.md` stating the contract, one subdirectory per drop dated
  `YYYY-MM-DD-<slug>/` with the source file(s) untouched + a `PROVENANCE.md`
  (where it came from, which session/model, human's one-line intent) — the
  provenance tenet applied to inbound artifacts, since an undated
  unattributed spec in a repo is indistinguishable from an injected one.
  Contract: **`intake/` is read-mostly and never authoritative** — a resident
  *promotes* from it into ROADMAP/DECISIONS/specs by explicit act, and the
  drop stays as the citable original. HYPERSAW already does this ad hoc
  (dated ingests named in CLAUDE.md as "they ARE the reference"); K2 makes
  it uniform. Gate check in `./verify`: every `intake/*/` has a
  `PROVENANCE.md`. *Gate:* one repo runs it end-to-end (drop → promote →
  cite) before it ships in the kit.
- **T4 — flip `cites_missing` from reporting to blocking** once every open
  thread's opening file carries `cites:` (Decision 67). Read-only count:
  `python3 -c 'import sys;sys.path.insert(0,"governor");import ball_scan;print(len(ball_scan.cites_missing(".")))'`.
- **K3 — Session-boundary commands** — *core BUILT 2026-08-18* (shared routine
  `kit/session/state.py`, registry `kit/session/registry.py`, and all three
  commands installed; 9 tests in `./verify fast`). Remaining before the gate
  closes: the human names the registry location (`KIT_SESSION_REGISTRY` — the
  brief proposes the private website repo both machines pull), and one full
  open→close cycle runs on this repo with STATUS.json validating against
  dispatch's fixtures. `/breakdown` as `status.1`'s first producer is NOT yet
  built — SESSION.md ships first, STATUS.json follows. The ecosystem-level
  fan-out (brief §7 step 7) shipped EARLY as `/closeout` +
  `kit/session/batch_close.py`, because 39 repos needed closing the day the
  per-repo commands landed; it closes only what can be closed HONESTLY
  (33 mechanical) and hands back the rest (10 needing a human).
  (briefs/2026-08-17-session-boundary.md,
  proposal ratified in chat): shared read+render routine → `/reorient` →
  registry (dedicated private repo; existence-only rows keyed by session_id;
  named INTEGRATIONS §3 exception) → `/wakeup` → `/breakdown`. `/breakdown`
  is `status.1`'s FIRST PRODUCER (closes the Decision 45 gap);
  `REFLECTIONS.md` is the new root artifact, feeding DECISIONS/ROADMAP/
  LIBRARY by graduation. Commit yes, push no. *Gate:* one full open→close
  cycle on this repo with STATUS.json validating against dispatch's fixtures.
- **K4 — Currency audit + fleet catch-up.** Once K0–K3 exist, ONE sweep
  answers "which repos are behind, and by which entries." Read-only first
  (report), then catch-up in reviewed batches — never a swarm, per the
  no-oracle-no-swarm rule: a repo without `./verify` cannot be gated on the
  thing being installed. *Gate:* the currency report + a batch plan the
  human ratifies.
- **K6 — Distribute `contract_gate` via the vendored script** (Decision 82).
  Next weekly kit batch after 2026-10-05: call it from `.kit/kit-gates.sh` so
  every composite's `./verify` runs it (inert without `composite.contract`).
  *BUILT 2026-10-08 as kit 2.8.0, observing (Decision 86):* `contract_check`
  rides `kit_integrity`, reports and never blocks. It ships in the batch on or
  after 2026-10-12. The three notices went unanswered because those repos are
  dormant, so the precondition moved to the deny flip. *Gate to deny:* six
  composites run it, Orrery and unified-pm add a version line, Lathe answers
  whether a prose `composite.contract` naming a provider's file is a shape the
  gate must accept, a clean week, then a signed GATE-CHANGE.
- **K5 — Routines: daily/weekly fleet coordination.** *First target BUILT
  2026-09-26 (Decision 76):* the Threads Board and Session Board are
  re-rendered by `kit/session/boards.py` every 3 hours 9:00–21:00 local as the
  `fleet-boards` scheduled task (`routines/boards.prompt.md`), and published
  only when something other than the clock changed — so a merge that touches
  any `integrations/` reaches the Threads Board within one tick. The three
  session commands publish through the same script. Gate clock started
  2026-09-26: one week of runs, evidence in the registry's `boards.log`, READ
  measured by the human. Remaining K5 items below are not started. The pieces exist
  (monitor, ball_scan, s4_scan, algedonic, session brief); K5 is the
  *cadence* and the *rendering*. Daily: the sweep + T0 human-TODO (Decision
  50) rendered into the session brief and, via dispatch, the digest.
  Weekly: algedonic (already cron), currency report (K4), open-session
  registry age. **Constraint carried from Decision 42:** local sweeps run
  from session hooks (TCC), remote ones from Actions; nothing scheduled
  needs Full Disk Access. *Gate:* one week of routines producing artifacts
  the human actually read — measured by the human, not asserted.

- **Phase O — Session oversight (Decisions 77, 78; designs:
  `briefs/2026-09-26-session-oversight.proposal.md`,
  `briefs/2026-09-26-structural-caution.md` + `.response.md`).** One plan.
  Authority: gates earn deny one by one (Decision 84). Bookkeeping never
  blocks, and unsigned decisions notify rather than block (Decision 87); O1
  counts `ruled-by:` markers.
  - **O0 — hands-off boundaries.** *BUILT 2026-09-26, kit 2.6.4; hooks
    installed and stale rows swept the same day.* *Gate:* a week in which
    every normally exited session closed its own record.
  - **O0.5 — gates on the gates.** *BUILT 2026-09-28 in observe (Decision
    84):* `hook-selftest.py`, `config-guard.py`, `gate-change.py`, one central
    append-only log at `~/.claude/fleet/events.jsonl`, per-gate modes in
    `kit/hooks/gate_modes.json`. *Gate:* each fires on its plant (tested); a
    week of real events in the log; then each gate is flipped or retuned by
    its own signed GATE-CHANGE.
  - **O0.6 — the record says what ran, and the closing gate judges the tree**
    *(BUILT 2026-10-10, kit 2.9.0, Decisions 89 and 90; from horde briefs
    hypersaw-009 and -010).* Kit-owned `.kit/stop-gate.sh` with a tree
    fingerprint, observing; verify receipt (`gate`, `governor/receipts.py`);
    landing check in the weekly alarm. *Gate to deny for the tree test:* a
    week of `stop-gate` would-deny events read with their `clean` and `pushed`
    fields, horde's pilot report, the human's ruling on a clean pushed branch
    never verified in this checkout, a green run on Linux, then a signed
    GATE-CHANGE. *Next, in order:* the **decision
    queue** (one file per repo, a third board), designed together with the
    **plan map** as an opt-in kit module (Decision 97; horde brief
    hypersaw-016), after Phase A0. *Plan map drafted 2026-10-17 (Decision
    99):* `kit/plan/`, format `kit.plan/0`, first instance `plan/` here, with
    the queue's first form in `plan/queue.json`; draft until thread plan-map
    answers; then the **run ledger**, after horde pilots
    the receipt. *Ruled (Decision 92):* a repo with a `./verify`
    must carry the gate, wired; 20 repos read behind until retrofit. *Ruled
    (Decision 93):* this machine's `gh` token covers all repositories, so
    local sweeps and kit-sync PR batches reach the whole roster again. *Fixed
    in 2.9.1 (Decision 94):* the fingerprint missed a same-size edit made in
    the same second; found by horde's pilot. *Fleet batch 2026-10-12
    (Decision 95):* 49 PRs open, one per repo, carrying 2.8.0 to 2.9.1 and
    the mechanical closing-gate retrofit; the tree test's observe week starts
    in each repo when its PR merges. *Carried to O1:*
    a close-time check for gate files changed through the shell.
  - **Phase A — harness-owned actions (RATIFIED 2026-10-16, Decision 96;
    `briefs/2026-10-16-harness-owned-actions.proposal.md`). NEXT, before the
    decision queue.** A0: `kit/act/` with `act batch` (a port of the
    2026-10-12 batch script, with tests), `act push`, `act pr-open` and
    `act pr-close`; deny rules for `gh pr merge` and repo edit/delete in the
    harness template, carried by the next kit batch. *Gate:* each refusal
    fires on a plant; a dry run of `act batch` classifies unchanged repos as
    the 2026-10-12 run did. **BUILT 2026-10-17, kit 2.10.0 (Decision 98):**
    both parts of the gate met (17 tests and 7 mutations; a fleet
    classification with zero mismatches). The next batch is
    `kit/act/plans/2026-10-19.json`. A1: the global observe hook and `act file`; a week
    of would-deny events read per verb. A2: per-verb denies, each by a signed
    GATE-CHANGE. A3: credential isolation, only if A1 shows it is needed.
  - **O1 — engine, budgets, snapshot.** `governor/oversight.py`: Decision 77's
    eleven sync checks plus the packet's budget table, as interrupt/accrue
    findings; versioned thresholds file per project + global default;
    snapshot at `~/.claude/fleet/status.json`. *Gate:* every check and budget
    fires on its plant and is silent on a clean fleet.
  - **O2 — delivery and interrupts.** One-time in-session lines; notifications
    on interrupts (channel open); gates flip to deny per the ruling on (a).
    *Gate:* a week in which the human judges every delivered line useful.
  - **O3 — setpoint audit + regulator review.** Weekly fresh-context audit
    emitting a three-list diff (setpoint moved unsigned; work outside the
    setpoint; setpoint items with no work past their gate), silent when
    empty; monthly review of thresholds, hooks and permission rules only.
    *Gate:* one non-empty diff answered in DECISIONS; the first review signs
    its changes.
  - **O4 — dashboards.** Standalone app here and the LifeOS fleet page (brief
    to life-os-app / life-os-web, inverted build), both read-only, both empty
    when healthy. *Gate:* with the fleet healthy, both render empty; then the
    artifact boards and `fleet-boards` retire.
  - **O5 — HALT**, armed only by the human per repo. Deferred until O2's
    noise is measured.

- **Phase S — Security by enforcement (Decision 85; method:
  `kit/security/README.md`).** S0: catalogue schema + `SECURITY.md` and
  `SECURE-PATTERNS.md` templates. S1: `security_coverage_check`, observe-first,
  required for repos that ship binaries or parse untrusted input. S2:
  guard-drill harness (re-run every guard's planted control on a schedule).
  S3: supply-chain and repository-settings checklists; pentest runbook.
  *First instance:* horde B446 P0 — surface inventory, verified research,
  catalogue, guards with controls — whose findings shape S0–S2 before they
  freeze. *Gate:* horde runs `security_coverage_check` and the drill harness
  in its own `./verify` and reports in thread hypersaw-005. *P0 reported
  2026-10-08 (hypersaw-008; Decision 91):* S0's schema starts from horde's
  catalogue row (`id`, `title`, `status`, `gates`, `gaps`, `tracked_by`,
  `expires`, `tripwire`) and S1 must PARSE `./verify` and CI to decide whether
  a gate exists.

**Also opened by this directive, NOT in Phase K:**
- **The file-restructuring sweep is back on the table** — the human's own
  reasoning: a clean layout "translates optimally to the other computer."
  Still Phase 0–4 as designed (worktrees → registry → move → venvs → retrofit);
  now sequenced AFTER K4, since a currency audit before the move would be
  audited against paths that then change.
- **Phase R — Recursive VSM: the philosophical frame.** Its own phase, as
  the human said. Prior-art bookend FIRST (Beer, Ashby, Espejo, the
  Cybersyn record, plus modern recursive-governance and "one grammar at
  every level" systems — Nix/Guix, Kubernetes operators, Unison, capability
  systems). Then the frame: what is invariant across levels (the command
  set, the artifact set, the gate rule), what is per-level (the S1
  content), and the rule for when a level earns its own metasystem vs
  borrows the parent's. K0–K5 are the empirical material this frame is
  written FROM; writing it first would be inventing. *Gate:* the frame
  document + a demonstration that `/wakeup`/`/breakdown` run unchanged at
  fleet level over registry rows (the brief's §7 item 7).

## Deferred / demoted

- **Live agent-to-agent messaging** — deliberately excluded; published
  experience shows it is the most fragile layer and unnecessary at 3–8 agents
  (research/2026-07-10-coordination-isolation.md). Revisit only if the task
  ledger provably cannot express a needed interaction. The excluded thing,
  precisely: unattended cross-session messaging (`crossSessionInbound:
  accept`); Agent Teams are interactive-only and moot here. The exclusion
  rests on scale and human oversight, not on the substrate (Decision 73).
- **Beads-vs-minimal-ledger decision** — deferred to P2 when the ledger is
  actually needed.
- **Conductor substrate decision** (cron + headless `claude -p` vs
  agent-teams/Workflow vs supervisor daemon) — deferred to P0 entry.
  Prior art reviewed 2026-07-11: **fleet**
  (github.com/sermakarevich/fleet, surfaced by the user from the audit's
  blocked HN link) — a working supervisor-daemon existence proof (Beads/
  Dolt centralized queue, headless multi-backend coders, web UI). Mechanisms
  worth adopting whatever substrate wins: per-task artifact dir
  (PLAN_AND_STATUS.md + KNOWLEDGE.md ≈ our handoff + journal), context-
  pressure termination (~90% of window → end the shift; mechanizes our
  fresh-context rhythm), and a durable `ask_human` question queue surfaced
  to the human's channel of choice (the "escalation is cheap" principle as
  infrastructure). Constraints per Decision 16: no auto model-tier swaps;
  no threat-analysis add-ons.
- **Relocating the leaf knowledge-loop prompt into the agent-knowledge-loop
  repo** (it is that system's Level 0) — pending user decision; canonical here
  until then.
- **Global daily README-refresh loop** — a second global agent (cron,
  audit-loop-style: hash-ledgered, skip-unchanged, propose-or-apply) that
  sweeps repos whose content changed and refreshes their READMEs per the
  clarity standard. User floated 2026-07-10; deliberately parked — overlaps
  the curator's README duty (DESIGN §4b), so decide after P3 whether it's
  the curator generalized across repos or a separate lightweight sweeper.
- **Landscape audit (meta-audit of the protocol itself)** — a scheduled
  research pass (recommend monthly, not weekly: consensus moves slowly and
  research fan-outs are expensive) that re-surveys the external landscape and
  recommends protocol changes. Shape: the audit loop's mechanics pointed
  outward — a ledger in research/BIBLIOGRAPHY.md of per-topic last-checked
  dates; fan-out research agents, one per doctrine tenet / protocol area;
  diff findings against doctrine/ + DESIGN.md; output a dated
  `research/proposals/<date>.proposal.md` (propose-only — doctrine changes
  are NEVER auto-applied; human ratifies, DECISIONS records). Each run
  appends its sources to the bibliography. Complements kit-v1's
  GOVERNANCE.md config-review idea ("when new models resolve constraints,
  delete old guardrails") — deleting stale doctrine is an explicit output,
  not just adding. **Deployment recommendation (2026-07-10): a scheduled
  CLOUD routine, independent of P0 plumbing** — its inputs are web + this
  GitHub repo only, and its output is a PR (the propose-only staging buffer,
  mechanically enforced). Boundary rule for all routines: cloud for
  web+GitHub-input work; local cron for anything touching the local project
  tree (audit loop, distillery sweeps, dispatch collection). Run zero:
  2026-07-10 (this repo's founding research; bibliography is the ledger).
  **LIVE 2026-07-10 as a CLOUD routine** running
  `routines/landscape-audit.cloud.prompt.md` (the single canonical
  definition; monthly on the 10th). Output: branch
  `landscape-audit/<YYYY-MM>` → PR with
  `research/proposals/<date>.proposal.md` (DELETIONS section required) +
  bibliography append. Propose-only; the PR is never merged by the routine.
  A local scheduled-task variant was tested once and retired same day
  (double-run risk eliminated); its blocked-request lesson is baked into
  the prompt's resilience section.
