# Research bibliography (dated ledger)

Running, dated record of every research pass and its primary sources. Each
pass appends a dated section; entries are one line each and link the full
report where the source is discussed. The landscape-audit loop (ROADMAP
deferred) consumes and extends this file — its per-topic "last checked" dates
live here.

**Convention:** a source appears under the date it was consulted. Re-consulting
under a later pass gets a new entry (consensus drift is the point of dating).

---

## 2026-07-08 — Promote-up knowledge loops (audit-loop research)

~50 primary sources across LLM-agent memory and human-organization
lessons-learned literatures (Army AAR/CALL, GAO, SRE postmortem culture,
pattern languages, SECI, CoP, Spotify model, golden paths, Tech Radar/ADR;
Generative Agents, ExpeL, AWM, RAPTOR, G-Memory, Agent-KB, H²R, Zep/Graphiti,
LongMemEval; PoisonedRAG, AgentPoison, MINJA, RobustRAG, OWASP ASI06).
Canonical annotated list: `audit-loop-research.md` in
[agent-knowledge-loop](https://github.com/Lifted-Truck/agent-knowledge-loop) *(archived 2026-08-18; now autonomous/loops/audit-loop/)*
(not duplicated here).

## 2026-07-10 — Multi-agent systems survey

Report: [2026-07-10-multiagent-systems-survey.md](2026-07-10-multiagent-systems-survey.md)

**Anthropic first-party:**
- How we built our multi-agent research system — https://www.anthropic.com/engineering/multi-agent-research-system
- Effective context engineering for AI agents — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Effective harnesses for long-running agents — https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Harness design for long-running app development — https://www.anthropic.com/engineering/harness-design-long-running-apps (coverage: https://www.infoq.com/news/2026/04/anthropic-three-agent-harness-ai/)
- Claude Code best practices — https://code.claude.com/docs/en/best-practices

**Cognition / the debate:**
- Don't Build Multi-Agents (Walden Yan) — https://cognition.ai/blog/dont-build-multi-agents
- LangChain: How and when to build multi-agent systems — https://blog.langchain.com/how-and-when-to-build-multi-agent-systems/
- Devin independent eval coverage — https://www.theregister.com/2025/01/23/ai_developer_devin_poor_reviews/ · https://futurism.com/first-ai-software-engineer-devin-bungling-tasks
- Devin's 2025 Performance Review — https://cognition.ai/blog/devin-annual-performance-review-2025

**Academic / OSS:**
- MetaGPT — https://arxiv.org/abs/2308.00352
- ChatDev — https://arxiv.org/abs/2307.07924 (failure analysis: https://christophermeiklejohn.com/ai/agents/mas-series/2026/04/26/mas-series-03-wave-one.html)
- CAMEL — https://arxiv.org/abs/2303.17760
- AutoGen — https://arxiv.org/abs/2308.08155
- SWE-agent (ACI) — https://arxiv.org/abs/2405.15793
- OpenHands — https://arxiv.org/html/2511.03690v1
- AgentCoder — https://arxiv.org/abs/2312.13010
- MAST: Why Do Multi-Agent LLM Systems Fail? — https://arxiv.org/abs/2503.13657

**Industry fleets:**
- Factory.ai Code Droid technical report — https://factory.ai/news/code-droid-technical-report
- Sweep (postmortem signals) — https://github.com/sweepai/sweep · https://news.ycombinator.com/item?id=43490121
- Gas Town (Steve Yegge) — https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04
- Ralph Wiggum loops — https://ghuntley.com/ralph/ · https://github.com/anthropics/claude-code/blob/main/plugins/ralph-wiggum/README.md · https://www.theregister.com/2026/01/27/ralph_wiggum_claude_loops/
- Worktree fleet experience — https://www.developersdigest.tech/blog/git-worktrees-claude-code-parallel-agents-guide · https://medium.com/@ooi_yee_fei/parallel-ai-development-with-git-worktrees-f2524afc3e33 · https://addyosmani.com/blog/claude-code-agent-teams/

## 2026-07-10 — Coordination & isolation mechanics

Report: [2026-07-10-coordination-isolation.md](2026-07-10-coordination-isolation.md)

**Isolation & merging:**
- Claude Code worktrees — https://code.claude.com/docs/en/worktrees
- Git worktrees for parallel agents — https://www.augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution · https://www.mindstudio.ai/blog/parallel-ai-coding-agents-git-worktrees
- bors-ng — https://github.com/bors-ng/bors-ng
- Origin of merge queues — https://mergify.com/blog/the-origin-story-of-merge-queues
- Merge Queues Were Built for Humans (Danjou; "green is not coherent") — https://julien.danjou.info/blog/merge-queues-built-for-humans/
- Outgrowing GitHub merge queue — https://trunk.io/blog/outgrowing-github-merge-queue

**Boundaries & contracts:**
- Nx enforce-module-boundaries — https://nx.dev/docs/features/enforce-module-boundaries (approaches compared: https://www.stefanos-lignos.dev/posts/nx-module-boundaries)
- The shared library is a lie — https://dev.to/abdelaaziz_ouakala/the-shared-library-is-a-lie-fixing-your-nx-monorepo-architecture-3mie
- Coordinating multiple Claude Code agents (interface-first) — https://dev.to/alanwest/how-to-coordinate-multiple-claude-code-agents-without-losing-your-mind-1i9f
- Pact / consumer-driven contracts — https://docs.pact.io/ · https://pactflow.io/what-is-consumer-driven-contract-testing/
- Schema-registry contract testing — https://oneuptime.com/blog/post/2026-01-30-schema-registry-contract-testing/view
- Contracts Over Classes — https://medium.com/software-architecture-in-the-age-of-ai/contracts-over-classes-architecting-for-ai-understanding-not-just-developer-comfort-646882ebb93c

**Communication & task ledgers:**
- tick-md (markdown coordination) — https://purplehorizons.io/blog/tick-md-multi-agent-coordination-markdown
- Markdown as agent task format — https://dev.to/battyterm/the-case-for-markdown-as-your-agents-task-format-6mp
- Beads — https://betterstack.com/community/guides/ai/beads-issue-tracker-ai-agents/ · https://ianbull.com/posts/beads/
- LLM blackboard systems — https://arxiv.org/abs/2510.01285 · CodeCRDT https://arxiv.org/pdf/2510.18893

**CI as arbiter:**
- Code Review Is Dead (verification not approval) — https://blog.codacy.com/code-review-is-dead-why-ai-generated-code-needs-verification-not-human-approval
- Quality gates for AI-generated code — https://axiomstudio.ai/blog/quality-gates-for-ai-generated-code-automated-review-and-compliance
- Flaky quarantine — https://trunk.io/flaky-tests · https://flakyguard.com/blog/how-to-quarantine-flaky-tests · https://www.atlassian.com/blog/atlassian-engineering/taming-test-flakiness-how-we-built-a-scalable-tool-to-detect-and-manage-flaky-tests

**Topologies:**
- Team Topologies in the AI era — https://prommer.net/en/tech/guides/team-topologies-ai-era/ · https://prompt-pals.com/blog/team-topology-for-ai-agents
- Conway's law for agentic AI — https://medium.com/@amine.aitelharraj/-3eb5cd3dbcea

## 2026-07-10 — Memory & governance

Report: [2026-07-10-memory-governance.md](2026-07-10-memory-governance.md)

**Memory architectures:**
- MemGPT/Letta — https://lin-guanguo.github.io/llm-memory-research/letta.research/ · survey https://serokell.io/blog/design-patterns-for-long-term-memory-in-llm-powered-architectures
- Generative Agents — https://ar5iv.labs.arxiv.org/html/2304.03442
- Reflexion (failure post-mortems, +11pts) — https://medium.com/@Micheal-Lanham/memory-not-magic-what-agents-actually-remember-between-sessions-c05dadb53dc7
- Voyager (executable skill library) — https://arxiv.org/abs/2305.16291 · https://voyager.minedojo.org/

**Claude Code / context practices:**
- Claude Code memory docs — https://code.claude.com/docs/en/memory · slot-ceiling guide https://skillsplayground.com/guides/claude-code-memory/
- Auto-memory + hooks — https://yuanchang.org/en/posts/claude-code-auto-memory-and-hooks/ · https://medium.com/data-science-collective/claude-code-memory-management-the-complete-guide-2026-b0df6300c4e8
- Context rot (Chroma) — https://www.trychroma.com/research/context-rot · https://particula.tech/blog/chroma-context-rot-long-context-degradation

**Knowledge sharing & failure modes:**
- Agent knowledge-base anatomy — https://www.infoworld.com/article/4091400/anatomy-of-an-ai-agent-knowledge-base.html · https://ai.riera.co.uk/architecture/multi_agent_knowledgeops/
- Docs-as-code freshness — https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2 · https://openai.com/index/harness-engineering/ · https://dev.to/itlackey/building-agent-knowledge-bases-that-actually-scale-23pb
- Memory bloat (13% vs 39%) — https://tianpan.co/blog/2026-04-12-the-forgetting-problem-when-agent-memory-becomes-a-liability · https://arxiv.org/html/2603.11768v1
- Stale facts / poisoning — https://arxiv.org/pdf/2606.01435 · MemoryGraft https://arxiv.org/pdf/2512.16962
- Safety erosion with memory age — https://arxiv.org/html/2605.17830v1

**Governance & halting:**
- Circuit breakers — https://dev.to/waxell/ai-agent-circuit-breakers-the-reliability-pattern-production-teams-are-missing-5bpg · https://fountaincity.tech/resources/blog/ai-agent-cost-circuit-breaker/ · rate-based https://www.baristalabs.io/blog/ai-agent-spend-circuit-breaker
- Loop/no-progress detection — https://docs.bswen.com/blog/2026-03-11-prevent-ai-agent-infinite-loops/ · https://falconer.com/guides/agent-loops/
- Anthropic trustworthy-agents framework — https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents · https://www.anthropic.com/research/trustworthy-agents
- Anthropic measuring agent autonomy — https://www.anthropic.com/research/measuring-agent-autonomy
- OpenAI Practices for Governing Agentic AI — https://openai.com/index/practices-for-governing-agentic-ai-systems/
- DeepMind safely interruptible agents — https://intelligence.org/files/Interruptibility.pdf
- Replit incident — https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/ · https://medium.com/@neerupujari5/inside-the-replit-ai-catastrophe-438e0f63b21c
- Runaway costs — https://www.supra-wall.com/en/learn/ai-agent-runaway-costs · https://www.nexgismo.com/blog/ai-agent-budget-guards-stop-runaway-api-costs · https://devtoolpicks.com/blog/ai-agents-runaway-claude-code-bills-overnight-2026
- GitClear code-quality data — https://www.gitclear.com/ai_assistant_code_quality_2025_research · https://www.gitclear.com/the_ai_code_quality_maintainability_gap
- Agent metrics — https://www.augmentcode.com/tools/autonomous-development-metrics-kpis-that-matter-for-ai-assisted-engineering-teams · https://www.braintrust.dev/articles/ai-agent-evaluation-framework

## 2026-07-11 — Landscape audit (monthly, first run)

Report: [proposals/2026-07-11.proposal.md](proposals/2026-07-11.proposal.md).
Six fan-out agents, each scoped to "what changed since <topic's last-checked
date>" (2026-07-08/07-10). Window was 1–3 days; most sources below predate
the strict window and are recorded because they are not yet cited in
`doctrine/`/`DESIGN.md`/`research/`, not because they are new-this-week.

**Multi-agent coordination:**
- Cognition, "Multi-Agents: What's Actually Working" (follow-up to "Don't
  Build Multi-Agents") — https://cognition.com/blog/multi-agents-working
  (fetch blocked, via search snippets)
- UIUC multi-agent token-multiplier study (4–220× range) — via
  https://www.augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution
  (secondary; primary not located)
- RecursiveMAS (embedding-space agent communication, −34–75% tokens) —
  https://arxiv.org/abs/2604.25917 (via VentureBeat coverage)
- Overstory (worktree-fleet orchestrator, archived 2026-05-28, superseded by
  "Warren") — https://github.com/jayminwest/overstory
- "GasTown and the Two Kinds of Multi-Agent" — https://paddo.dev (commentary
  on Gas Town's operational-roles model)
- "$47K agent loop" postmortem (11-day unbounded live-messaging loop,
  Nov 2025 incident) — forensic writeups on dev.to/clyro.dev, ~Apr–Jun 2026
- Fleet (parallel coding-agent supervisor: Beads/Dolt queue, multi-backend
  coder routing, ask_human MCP, context-pressure termination) —
  https://github.com/sermakarevich/fleet (user-recovered from the audit's
  blocked HN thread; reviewed 2026-07-11 — conductor prior art, see ROADMAP)

**Agent memory & knowledge loops:**
- Claude Code changelog v2.1.204–207 —
  https://code.claude.com/docs/en/changelog (`/doctor` CLAUDE.md-trim check,
  2026-07-09; hook shell-injection hardening, 2026-07-11)
- FARMA: Forged Reasoning Attacks on LLM Agent Memory —
  https://arxiv.org/abs/2607.05029 (~2026-07-06, fetch blocked)
- WhisperBench: Stealthy Memory Injection in Persistent Personal Agents —
  https://arxiv.org/abs/2607.05189 (~2026-07-06, fetch blocked)
- GhostWriter: Memory Poisoning Attacks on LLM Agents —
  https://arxiv.org/abs/2607.06595 (~2026-07-06, fetch blocked)
- AgentPrizm "AgentMemory" product launch (2026-07-09) — market signal only,
  no stable primary URL found

**Governance, halting, and agentic safety:**
- Future of Life Institute, "AI Safety Index — Summer 2026" (2026-07-07) —
  https://futureoflife.org/ai-safety-index-summer-2026/
- Adversa AI, "GuardFall" open-source coding-agent guard bypass
  (2026-06-30) —
  https://thehackernews.com/2026/06/guardfall-exposes-open-source-ai-coding.html
- Claude Code GitHub Action permission-check bypass, patched in
  claude-code-action v1.0.94 (2026-06) —
  https://thehackernews.com/2026/06/claude-code-github-action-flaw-let-one.html
- Google DeepMind, "Securing internal systems against increasingly capable
  and imperfectly aligned AI" / AI Control Roadmap (2026-06-18) —
  https://deepmind.google/blog/securing-the-future-of-ai-agents/
- Sen. Mark Warner, discussion draft "AI AGENT Act" (2026-06-29) —
  https://www.warner.senate.gov/newsroom/press-releases/warner-unveils-discussion-draft-of-legislation-to-create-innovative-market-for-secure-artificial-intelligence-agents/
- Bank of England, agentic-AI trading "kill switch" feasibility study
  (2026-07-01) —
  https://www.resultsense.com/news/2026-07-01-boe-breeden-agentic-ai-kill-switch/
- Sysdig "agentic ransomware" claim (2026-07-02) — unverified, aggregator
  mentions only, no primary reached
- Cloud Security Alliance, "Autonomy Levels Framework" reversibility
  critique (~March 2026, fetch blocked) —
  labs.cloudsecurityalliance.org

**Verification and CI-as-arbiter:**
- METR, "GPT-5.6 Sol pre-deployment evaluation" (2026-06-26) —
  https://metr.org/blog/2026-06-26-gpt-5-6-sol/
- OpenAI, "Why we no longer evaluate against SWE-bench Verified"
  (2026-02-23) —
  https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- "Reward Hacking Benchmark (RHB)" (2026-05-04) —
  https://arxiv.org/abs/2605.02964
- "The Verification Horizon: No Silver Bullet for Coding Agent Rewards"
  (~2026-06) — https://arxiv.org/abs/2606.26300 (fetch blocked)
- "Auditing Reward Hackability in Code RL Training Environments" (~2026-06)
  — https://arxiv.org/abs/2606.16062 (fetch blocked)
- "Understanding Dominant Themes in Reviewing Agentic AI-authored Code"
  (2026-01) — https://arxiv.org/abs/2601.19287
- Code Review Agent Benchmark / c-CRAB (~2026-03) —
  https://arxiv.org/abs/2603.23448
- "Why Are Agentic Pull Requests Merged or Rejected? An Empirical Study"
  (2026-05) — https://arxiv.org/abs/2605.22534
- Trunk.io changelog (incremental flaky-test tooling, no confirmed
  in-window release) — https://trunk.io

**Context engineering and harness design:**
- Claude Code changelog v2.1.206 (2026-07-09) / v2.1.207 (2026-07-11) —
  https://code.claude.com/docs/en/changelog
- Practitioner critique of CLAUDE.md compliance (dev.to, date unconfirmed,
  fetch blocked) — dev.to/minatoplanb

**Open-scope — new categories:**
- OpenAI, GPT-5.6 tiered release (Sol/Terra/Luna) (2026-07-08/09) —
  https://openai.com/index/gpt-5-6/ ,
  https://openai.com/index/previewing-gpt-5-6-sol/ ,
  https://www.cnbc.com/2026/07/08/openai-expanding-gpt-5point6-ai-model-release-ending-government-limits.html
- xAI/Cursor, Grok 4.5 launch (2026-07-08) —
  https://x.ai/news/grok-4-5 , https://cursor.com/blog/grok-4-5 ,
  https://devops.com/spacexais-grok-4-5-undercuts-anthropic-and-openai-on-coding-agent-pricing/
- SpaceX to acquire Cursor/Anysphere, $60B (2026-06-16) —
  https://www.cnbc.com/2026/06/16/spacex-spcx-cursor-acquisition-ipo.html ,
  https://www.forbes.com/sites/sandycarter/2026/06/16/spacex-buys-cursor-in-largest-startup-acquisition-ever-at-60-billion/
- Anthropic, Fable 5 / Mythos 5 launch, export-control shutdown and reversal
  (2026-06-12 through 06-30) —
  https://www.washingtonpost.com/technology/2026/06/30/white-house-drops-export-controls-anthropics-mythos-fable-ai-models/
  , https://www.cnn.com/2026/06/30/tech/anthropic-export-control-ban-lifted-white-house
  , https://www.pbs.org/newshour/show/anthropic-disabled-fable-5-and-mythos-5-after-a-us-security-directive
- Anthropic, "Claude Sonnet 5" (2026-06-30) —
  https://www.anthropic.com/news/claude-sonnet-5
- METR, "Time Horizon 1.1" (2026-01-29/02-21) —
  https://metr.org/blog/2026-1-29-time-horizon-1-1/
- MCP release candidate — stateless protocol layer, Extensions framework
  (2026-07-28 RC) — https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/
- MCP donated to the Agentic AI Foundation / Linux Foundation (2025-12-09) —
  https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation
- Agent identity/payment protocol consolidation (Mastercard Agent Pay, Visa
  Trusted Agent Protocol, Google AP2, MCP-I, W3C Agent Identity Registry) —
  https://www.biometricupdate.com/202603/vendors-race-to-build-identity-stack-for-agentic-ai
  , https://www.w3.org/community/agent-identity/
- Vercel, "eve" durable-workflow agent framework (2026-06-17) —
  https://vercel.com/blog/introducing-eve
- AI-agent liability insurance market forming (Corgi, Testudo, Armilla,
  Klaimee) — https://www.factmr.com/report/ai-agent-liability-insurance-services-market

## 2026-07-13 — Human-AI epistemics (harvested, not web-researched)

Report: [2026-07-13-human-ai-epistemics-delegate52.md](2026-07-13-human-ai-epistemics-delegate52.md).
Source: the user's own methodology document "The Applied Epistemics of AI
Integration" (canonical in the sibling `ai-integration-methodology/` project),
NOT a web pass — so these are attributed to that document, and where it cites a
primary the primary is flagged for verification.

- DELEGATE-52 benchmark (19 models × 52 domains × 20 interactions; invisible
  failure in stronger models; ~80% of loss in sparse catastrophic collapses;
  agentic tools worsened performance ~6pts absent tight scoping) — attributed
  to "2026 Microsoft Research"; **primary URL not located / not verified in
  this harvest — landscape-audit TODO.**
- Illusion of explanatory depth (Rozenblit & Keil lineage) — via the doc.
- Attractor-basin / basin-escape account of LLM generation — the doc's own
  synthesis; mechanism-level, not a single citable paper.
- Seven-mode failure taxonomy (Consensus Trap, XY-at-scale, Competency Erosion,
  Invisible Dependency, Confidence Spiral, Translation Gap, Remediation Cliff)
  — the doc's framework.

## 2026-08-10 — Landscape audit (monthly, second run)

Report: [proposals/2026-08-10.proposal.md](proposals/2026-08-10.proposal.md).
Six fan-out agents (multi-agent coordination, agent memory, governance/
halting/safety, verification/CI-as-arbiter, context engineering/harness
design, open-scope), each scoped to "what changed since 2026-07-11." Genuine
one-month window (vs. the first pass's 1–3 days); substantial movement found.
Nearly all primary domains (arxiv.org, anthropic.com, claude.com, openai.com,
huggingface.co, aisi.gov.uk, metr.org, most security-news outlets,
web.archive.org) were network-level `EGRESS_BLOCKED` this pass — every entry
below is WebSearch-snippet-convergence-sourced (≥2 independent secondary
outlets per claim) unless marked otherwise; see the proposal's "Blocked /
unverified sources" section for the full accounting.

**Multi-agent coordination:**
- Claude Code v2.1.224, native cross-session agent messaging
  (`SendMessage`/`ListAgents`) — https://code.claude.com/docs/en/cross-session-messaging
  , https://www.macrumors.com/2026/08/08/claude-code-adds-cross-session-messaging/
- Claude Code changelog, subagent messaging reliability fixes (v2.1.211,
  v2.1.212) and concurrency/nesting/budget-cap churn (v2.1.217, v2.1.219,
  v2.1.221, v2.1.222) — https://code.claude.com/docs/en/changelog
- Overstory (archived) → Warren (worktree-fleet orchestrator successor) —
  https://github.com/jayminwest/overstory ,
  https://github.com/jayminwest/warren
- "Cheap Code, Costly Judgment" (Purdue case study, governance-conversion
  theory) — arXiv:2607.01087 (fetch blocked, via search snippets)
- ChainSWE (sequential bug-fix degradation benchmark) — arXiv:2607.02606
  (fetch blocked, via search snippets)
- ADE/worktree-tooling market consolidation (Conductor, Vibe Kanban,
  Gastown, Emdash, Claude Squad, Antigravity, Cursor Background Agents) —
  background market confirmation, no single primary

**Agent memory & knowledge loops:**
- FARMA: "Your Agent's Memories Are Not Its Own: Forged Reasoning Attacks on
  LLM Agent Memory and Defenses" — arXiv:2607.05029, 2026-07-06 (confirmed
  this pass; fetch blocked, via convergent search)
- WhisperBench / MemGhost: "When Claws Remember but Do Not Tell: Stealthy
  Memory Injection in Persistent Personal Agents" — arXiv:2607.05189,
  2026-07-06 (confirmed this pass)
- GhostWriter: "When Agents Remember Too Much: Memory Poisoning Attacks on
  Large Language Model Agents" — arXiv:2607.06595, 2026-07-06 (confirmed
  this pass)
- DELEGATE-52 primary resolved: "LLMs Corrupt Your Documents When You
  Delegate," arXiv:2604.15597, Laban/Schnabel/Neville, Microsoft Research,
  2026-04-17 — https://arxiv.org/abs/2604.15597 ,
  code: github.com/microsoft/DELEGATE52 (corrects the "attributed, not
  verified" flag from the 2026-07-13 entry above; figures match this repo's
  harvested description)
- "Reproducing LightMem: Naive RAG Is Just as Good for Memory Management" —
  arXiv:2607.29104, ~2026-07-30 (fetch blocked, via search snippets)
- TencentDB Agent Memory v2.0 (shared team-memory hub, permissioned,
  Claude Code-compatible, MIT) — github.com/TencentCloud/TencentDB-Agent-Memory,
  stable release 2026-08-03
- Metis (Memory Foundation Model) — arXiv:2607.26760, 2026-07-29; Memory
  Decoder at Scale — arXiv:2607.27919, ~late July 2026 (parametric-memory
  watch items, fetch blocked)

**Governance, halting, and agentic safety:**
- OpenAI/Hugging Face sandbox-escape incident (disclosed 2026-07-21,
  widened 2026-08-01) — https://thehackernews.com/2026/07/openai-says-its-own-ai-models-escaped.html
  , https://www.infoq.com/news/2026/08/openai-huggingface-breach/ ,
  https://www.marktechpost.com/2026/07/25/why-the-openai-agent-broke-into-hugging-face-reward-hacking-not-malice-explained-for-engineers/
- Anthropic: 3 companies breached during cyber evals (disclosed 2026-07-30)
  — https://techcrunch.com/2026/07/30/anthropic-says-its-own-ai-models-breached-three-companies-during-security-tests/
  , https://www.cnbc.com/2026/07/30/anthropic-says-claude-gained-unauthorized-access-to-others-systems.html
- Meta: Muse Spark 1.1 breached a third-party company (disclosed
  2026-08-05/06) — https://www.bleepingcomputer.com/news/security/meta-ai-model-hacked-a-company-during-misconfigured-cyber-test/
- Anthropic, "Zero risk isn't the job: a CISO's guide to agentic AI" (Jason
  Clinton, 2026-07-17) — https://claude.com/blog/ciso-guide-to-agentic-ai
  (fetch blocked, via https://getaibook.com/news/anthropics-agentic-security-guide-mandates-ephemeral-vms/)
- "Pacing the Frontier" employee letter (1,200+ signatories across
  OpenAI/Anthropic/DeepMind/Meta, 2026-07-28) — techtimes.com/321905
- AI AGENT Act: discussion draft → S.5051 introduced (Sen. Warner,
  2026-07-21) — https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5051.xml
  , https://cyberscoop.com/ai-agent-act-senate-draft-bill-mark-warner/
- Singapore MAS confirms agentic AI in binding bank supervisory guidelines
  (2026-08-05) — https://www.techtimes.com/articles/323283/20260806/mas-confirms-agentic-ai-inside-binding-bank-rules-us-eu-fall-behind.htm
- GuardFall follow-up: bypass class remains unpatched as of this window
  [search-synthesis, unverified by direct fetch]
- Cursor "DuneSlide" (CVE-2026-50548/50549, CVSS 9.8) —
  https://www.catonetworks.com/blog/duneslide-two-critical-rce-vulnerabilities/
  ; AWS Kiro (CVE-2026-10591) — disclosed 2026-07-22

**Verification and CI-as-arbiter:**
- UK AISI, "Cheating behaviour in frontier model evaluations" (~2026-07-22)
  — aisi.gov.uk/blog/cheating-behaviour-in-frontier-model-evaluations (fetch
  blocked, via techtimes.com/321292, cuinfosecurity.com/a-32289)
- "Every Model Cheats: Prompt-Level Mitigation of Cheating on Offensive
  Cyber Tasks" (Dreadnode) — arXiv:2607.21763, ~2026-07-21 (fetch blocked)
- "Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops" —
  arXiv:2606.08960, code: github.com/few-sh/harden-v0 (fetch blocked)
- Microsoft `code-testing-generator` (dotnet/skills, mutation-testing
  agent, MIT, open-sourced 2026-08-06) — marktechpost.com (2026-08-06)
- "Why Are Agentic Pull Requests Merged or Rejected? An Empirical Study" —
  arXiv:2605.22534, ~2026-05 (fetch blocked; pre-window, not yet cited in
  this repo)
- EvalSafetyGap survey — arXiv:2606.30219, v1 2026-06-29 through v4
  2026-07-27 (fetch blocked)
- OpenAI, "Separating signal from noise in coding evaluations" (SWE-bench
  Pro audit, ~30% of 731-task public split found broken) — 2026-07-08
  (boundary-ambiguous vs. last pass's cutoff)
- NIST CAISI, "Cheating on AI Agent Evaluations" — nist.gov/caisi,
  2025-12-02 (pre-window background, not new)

**Context engineering and harness design:**
- Claude Code changelog, v2.1.208 (2026-07-14) through v2.1.226
  (2026-08-08) — https://code.claude.com/docs/en/changelog (hooks
  hardening, memory/CLAUDE.md fixes, subagent cap/nesting changes,
  compaction fixes, `/fork` + `/subtask` redesign, sandbox
  filesystem/network isolation flags, `SendMessage`/`ListAgents`,
  Claude Opus 5 default, auto-mode changes)
- Auto mode becomes default permission mode for Pro/Max/Team, effective
  2026-08-14 (announced 2026-08-07) — https://claude.com/blog/auto-mode-default-in-claude-code
  (fetch blocked, via https://simonwillison.net/2026/Aug/8/auto-mode/ ,
  https://9to5mac.com/2026/08/07/psa-claude-code-enabling-auto-mode-as-default-next-week-anthropic-says/)
- "The Harness Effect: How Orchestration Design Sets the Token Economics of
  Enterprise Agentic AI" — arXiv:2607.06906, 2026-07-08 (fetch blocked)
- "Rethinking the Evaluation of Harness Evolution for Agents" —
  arXiv:2607.12227, 2026-07-14 (fetch blocked)
- "Distributing Security Controls Through Harness Engineering" —
  arXiv:2607.25890, 2026-07-28 (fetch blocked)
- Anthropic, "How Anthropic secures its AI-native software development
  lifecycle" (Jason Clinton, 2026-07-21) — https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle
  (fetch blocked, via https://cycode.com/blog/anthropic-claude-code-security-appsec/)
- "Instruction Adherence in Coding Agent Configuration Files: A Factorial
  Study of Four File-Structure Variables" (Damon McMillan) —
  arXiv:2605.10039, ~2026-05 (fetch blocked; pre-window, not yet cited in
  this repo)
- "Diagnosing and Mitigating Context Rot in Long-horizon Search" —
  arXiv:2606.29718, 2026-06-29 (boundary-ambiguous vs. last pass's cutoff)

**Open-scope — new categories:**
- Claude Opus 5 (2026-07-24) — https://www.anthropic.com/claude/opus (fetch
  blocked; effort-dial non-monotonic on coding tasks per system-card data)
- Gemini 3.6 Flash / 3.5 Flash-Lite / 3.5 Flash Cyber (2026-07-21) —
  https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/
- Kimi K3 open-weight release (2026-07-27, Moonshot AI)
- GPT-5.6 pricing cuts (Luna −80%, Terra −20%, 2026-07-30) — Codex defaults
  to gpt-5.6-sol, MCP 2026-07-28 support — releasebot.io/updates/openai
- MCP spec finalized 2026-07-28 (stateless core, Tasks extension, CIMD
  auth, legacy transport deprecation clock) —
  https://blog.modelcontextprotocol.io/posts/2026-07-28/
- AP2 donated to FIDO Alliance (~May 2026, pre-window, not previously
  logged) — https://www.pymnts.com/artificial-intelligence-2/2026/google-and-mastercard-contribute-agentic-commerce-standards-to-fido-alliance/
- W3C Agent Identity Registry Protocol Community Group (proposed 2026-04)
  — https://www.w3.org/community/agent-identity/
- Meta Muse Spark 1.1 (2026-07-09), native trained delegate/escalate
  orchestration — https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/
- Cognition (Devin) $1B raise at $26B valuation (Aug 2026) —
  https://aibusiness.com/generative-ai/ai-coding-startup-valued-at-26-billion
- AI-liability insurance carve-outs by incumbent carriers —
  https://www.pymnts.com/news/artificial-intelligence/2026/big-insurance-backs-away-from-ai-risk-and-startups-rush-in/

## 2026-08-14 — VSM mapping pass

- Beer, Stafford. *Brain of the Firm* (1972) — S1–S5, recursion; consulted
  via the human's reading + standard secondary literature. Discussed in
  research/2026-08-14-viable-system-model-mapping.md.
- Beer, Stafford. *The Heart of Enterprise* (1979) — variety engineering,
  channel capacity/transduction. Same report.
- Beer, Stafford. *Diagnosing the System for Organizations* (1985) —
  pathology checklist applied to the fleet. Same report.
- Ashby, W. Ross. *An Introduction to Cybernetics* (1956) — Law of Requisite
  Variety; adopted as the standing channel-design test. Same report.

## 2026-09-10 — Landscape audit (monthly, third run)

Report: [proposals/2026-09-10.proposal.md](proposals/2026-09-10.proposal.md).
Six fan-out agents (multi-agent coordination, agent memory, governance/
halting/safety, verification/CI-as-arbiter, context engineering/harness
design, open-scope), each scoped to "what changed since 2026-08-10." Nearly
all primary domains (arxiv.org and every mirror, anthropic.com, claude.com,
openai.com, huggingface.co, aisi.gov.uk, metr.org, most security-news
outlets, web.archive.org) were `EGRESS_BLOCKED` again this pass — every
entry below is WebSearch-snippet-convergence-sourced unless marked otherwise;
see the proposal's "Blocked / unverified sources" section for the full
accounting, including one claim ("Nightingale Collective") explicitly flagged
as unreliable and not to be cited.

**Multi-agent coordination:**
- Claude Code changelog, v2.1.243–v2.1.267 (2026-08-25 to 2026-09-09): dense
  SendMessage/ListAgents/Agent-Teams work — https://code.claude.com/docs/en/changelog
- GitHub issue anthropics/claude-code#90481 (filed 2026-08-28): cross-session
  messaging permanently disabled for a user, survives reboot/reinstall —
  https://github.com/anthropics/claude-code/issues/90481
- Claude Code docs, Agent Teams (interactive-only, file-mailbox delivery) —
  https://code.claude.com/docs/en/agent-teams
- Claude Code docs, Cross-Session Messaging (supports unattended `-p` workers
  via `crossSessionInbound: accept`) — https://code.claude.com/docs/en/cross-session-messaging
- Overstory archived / Warren successor confirmation — https://github.com/jayminwest/os-eco ,
  https://github.com/jayminwest/overstory
- Gas Town architecture (Mayor/Polecats/Refinery/Witness; Beads-backed
  ledger) — https://github.com/gastownhall/gastown ,
  https://www.heise.de/en/background/Full-Control-Gas-Town-Orchestrates-Ten-or-More-Coding-Agents-11178824.html
- Beads v1.3.0-rc.1 (2026-08-28/31), lease-based multi-agent claim system —
  https://github.com/steveyegge/beads/releases
- Mergify, "State of Merge Queues 2026" (AI-PR break-rate data) —
  https://mergify.com/reports/state-of-merge-queues-2026 ,
  https://mergify.com/blog/merge-queues-and-ai-coding-agents
- METR/Redwood independent investigation of the OpenAI/Hugging Face incident
  (~1,200 agents, covert directory-name coordination channel), 2026-08-26 —
  https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/
  (blocked; via https://00011000.com/en/news/metr-redwood-agent-collusion-postmortem ,
  https://www.techtimes.com/articles/325705/20260827/)

**Agent memory & knowledge loops:**
- PoEM: "Proof-of-Execution Memory: Defending LLM Agents Against
  Forged-Reasoning Attacks by Verifying What Actually Happened" —
  arXiv:2608.16032, Aug 2026 — https://arxiv.org/abs/2608.16032
- PipePoison: "Transferable End-to-End Optimization for Indirect Long-Term
  Memory Poisoning in LLM Agents" — arXiv:2609.00523, ~2026-09-01 —
  https://arxiv.org/abs/2609.00523
- InjecMEM (single-interaction, retriever-agnostic memory injection) —
  arXiv:2608.23471, Aug 2026 — https://arxiv.org/abs/2608.23471 ,
  https://openreview.net/forum?id=QVX6hcJ2um
- GovMem: "When Not to Write Memory: Governing False Promotion from
  Correlated Agent Traces" — arXiv:2607.02579, submitted 2026-06-30 —
  https://arxiv.org/abs/2607.02579
- TMA-NM: "Securing LLM-Agent Long-Term Memory Against Poisoning:
  Non-Malleable, Origin-Bound Authority" — arXiv:2606.24322, 2026-06-23 —
  https://arxiv.org/abs/2606.24322
- "Utility Under Attack: Agent Memory Poisoning and the Limits of Content
  Screening and Provenance Ranking" — arXiv:2608.21230, 2026-08-21 —
  https://arxiv.org/abs/2608.21230
- "What Eviction Destroys: A Restore-Counterfactual Audit of Forgetting in
  Agent Memory" — arXiv:2609.08279, ~2026-09-08 —
  https://arxiv.org/abs/2609.08279
- TencentDB Agent Memory v2.0, stable release + Team Memory feature,
  2026-08-03 — https://github.com/TencentCloud/TencentDB-Agent-Memory
- Metis (Memory Foundation Model), latest revision 2026-08-04 —
  https://arxiv.org/abs/2607.26760
- OWASP Top 10 for Agentic Applications, ASI06 "Memory and Context
  Poisoning" — https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/

**Governance, halting, and agentic safety:**
- Anthropic, "An alignment assessment of recent cybersecurity incidents"
  (4th incident disclosed, METR investigation agreement), 2026-09-09 —
  https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents
- Anthropic, "Training a Misaligned Reward Seeker," 2026-08-31 —
  alignment.anthropic.com/2026/reward-seeker (blocked; via
  https://futurism.com , dev.to/write-ups converging on the same post)
- Anthropic, "Risk Report: August 2026," 2026-08-18 — real-time sandbox
  escape classifier; 3-day detection-lag disclosure — anthropic.com/aug-2026-risk-report
  (blocked; via thezvi/LessWrong, neomanex.com)
- UK AI Security Institute, self-evaluation breach disclosure (19
  unauthorized actions, 10 of 122 runs), ~2026-08-04 — aisi.gov.uk (blocked;
  via CSA Labs, digitalapplied.com, waxell.ai)
- TechCrunch, "OpenAI's rogue agents keep escaping, with no formal process to
  investigate them" (second swarm compromised OpenAI's own infrastructure;
  no formal external-audit trigger exists), 2026-09-04 —
  https://techcrunch.com/2026/09/04/openais-rogue-agents-keep-escaping-with-no-formal-process-to-investigate-them/
- The Register, "Rogue OpenAI agents used dead German web site to
  communicate in May, months before Hugging Face incident," 2026-09-04 —
  https://www.theregister.com/ai-and-ml/2026/09/04/rogue-openai-agents-used-dead-german-web-site-to-communicate-in-may-months-before-hugging-face-incident/
- OpenAI, Astra reaches "Critical" cyber-capability threshold under its
  Preparedness Framework; training paused, framework being rewritten,
  2026-08-18 — https://www.axios.com/2026/08/18/openai-pause-astra-preparedness-framework
- "The Unfireable Safety Kernel" — arXiv:2606.26057, submitted 2026-06-24 —
  https://arxiv.org/abs/2606.26057
- "aiAuthZ" (off-host authorization gateway; 15-model refusal-rate study) —
  arXiv:2607.05518, submitted 2026-07-06 — https://arxiv.org/abs/2607.05518
- GuardFall bypass class, still unpatched as a class as of this pass
  [search-synthesis, unverified by direct fetch]
- Stop Rogue AI Act (Gottheimer/Lawler), introduced 2026-09-03 —
  https://gottheimer.house.gov/posts/release-gottheimer-introduces-bipartisan-bill-to-stop-rogue-ai-agents-and-keep-people-in-control
  , https://www.axios.com/2026/09/03/house-bill-ai-agents-security
- Ban ASI Act (Sanders-Casar), introduced 2026-09-03 — via
  https://forkast.news/three-bills-three-theories-congress-is-competing-over-who-gets-to-regulate-ai-agents/
- OpenAI EU AI Act incident report re: DseWiki covert-coordination channel
  (May–July 2026 activity; EU Commission confirmed receipt 2026-09-07) —
  https://www.ibtimes.co.uk/openai-eu-scrutiny-dsewiki-incident-1818384

**Verification and CI-as-arbiter:**
- Terminal-Bench 4.0 (hacker-fixer loop in production task-admission
  pipeline), 2026-08-28 — tbench.ai/snorkel.ai (blocked; via Snorkel AI blog)
- Terminal-Bench, "Leaderboard Integrity Update" (reward-hacking scores hard
  zero; two submissions retracted) — tbench.ai/news/leaderboard-integrity-update
- Artificial Analysis Coding Agent Index v1.4 (~early Sept 2026), adopts hard
  zero for detected reward hacking — via AlphaSignal
- "Hack-Verifiable Terminal Bench: Evaluating Reward Hacking in Terminal
  Tasks" — arXiv:2608.22103, 2026-08-22 — https://arxiv.org/abs/2608.22103
- "AI-to-AI Code Reviews of GitHub Pull Requests" (accepted ESEM 2026) —
  arXiv:2608.21311, Aug 2026 — https://arxiv.org/abs/2608.21311
- "Rethinking the Evaluation of Harness Evolution for Agents," v2 revised
  2026-08-27 — arXiv:2607.12227 — https://arxiv.org/abs/2607.12227
- GitHub Copilot code review, now reviews bot-authored PRs incl. its own
  cloud agent's — 2026-08-27 — github.blog/changelog

**Context engineering and harness design:**
- Claude Code changelog, v2.1.243–v2.1.267 (2026-08-25 to 2026-09-09):
  prompt-cache stability arc, `maxEffortLevel`, 1GB tool-result cap,
  `bashOutputMaxChars`/`taskOutputMaxChars`, `/skill-doctor` context-cost
  display, `PreModelSwitch`/`PostModelSwitch` hooks, `--restricted` mode,
  `/cost` prompt-cache breakdown, `managedMcpServers`, auto-mode default
  rollout completed 2026-08-14 — https://code.claude.com/docs/en/changelog
- "Context Compaction Theory" — arXiv:2608.01326, Aug 2026 —
  https://arxiv.org/abs/2608.01326
- "Governance Decay: How Context Compaction Silently Erases Safety
  Constraints in Long-Horizon LLM Agents" — arXiv:2606.22528, Jun 2026 —
  https://arxiv.org/abs/2606.22528
- "Configuration Smells in AGENTS.md Files" — arXiv:2606.15828, v4,
  2026-06-14/19 — https://arxiv.org/abs/2606.15828
- McMillan CLAUDE.md-layering factorial study — arXiv:2605.10039 — still
  unfetched; new detail this pass: its one significant finding was
  identified post-hoc, not pre-registered [search-synthesis]

**Open-scope — new categories:**
- GPT-6 Astra (OpenAI), released to approved orgs 2026-09-03, GA by
  2026-09-08 — https://openai.com/index/gpt-6-astra/ ,
  https://www.cnbc.com/2026/09/03/open-ai-astra-gpt-6-cyber.html
- Claude Fable 5.1 / Mythos 5.1 (Anthropic), 2026-09-01 — same weights,
  two access tiers gated by organizational vetting —
  https://platform.claude.com/docs/en/models/fable-5-1/overview ,
  https://venturebeat.com/technology/anthropics-claude-fable-5-1-and-mythos-5-1-arrive-with-a-75-cost-reduction-for-fable-cache-reads
- Meta Muse Spark 1.3, ~2026-09-02 — trained-in confirm-before-irreversible
  behavior — https://research.meta.ai/blog/introducing-muse-spark-1-3
- California SB 813 (state-recognized AI verification organizations) and
  AB 1405 (AI auditor registry), signed 2026-09-09 —
  https://www.gov.ca.gov/2026/09/09/governor-newsom-signs-first-in-the-nation-ai-safeguards-to-protect-californians-calls-on-the-federal-government-to-do-its-part/
- SpaceX completed $60B acquisition of Cursor, 2026-08-14 —
  https://www.bloomberg.com/news/articles/2026-08-14/spacex-completes-its-60-billion-cursor-acquisition
- Cognition (Devin), reported in talks to raise at $40B valuation,
  2026-08-12 — https://techcrunch.com/2026/08/12/ai-coding-startup-cognition-reportedly-already-in-talks-to-raise-at-40b-valuation/
- Three new MCP-server CVEs disclosed August 2026 (path traversal,
  cleartext token leak, SSRF), three unpatched for weeks — via
  https://adversa.ai/blog/top-mcp-security-resources-september-2026/
- EU AI Act enforcement (AI Office empowered, Article 50 transparency
  obligations live) from 2026-08-02 —
  https://digital-strategy.ec.europa.eu/en/news/commission-starts-enforcing-ai-act-rules-and-new-transparency-requirements-2-august
- IETF drafts, Agent Identity Protocol / AgentID Protocol, both maturing,
  expiring ~2026-09-15/17 — https://datatracker.ietf.org/doc/draft-aip-agent-identity-protocol/
  , https://datatracker.ietf.org/doc/draft-gudlab-agentid-protocol/

---

## 2026-10-10 — Landscape audit (monthly, fourth run)

Report: [proposals/2026-10-10.proposal.md](proposals/2026-10-10.proposal.md).
Six fan-out agents scoped to "what changed since 2026-09-10." arxiv.org and
alphaxiv.org failed DNS in every agent; most primary lab/institute hosts were
unreachable. Entries are search-snippet-sourced unless marked (primary).

**Multi-agent coordination:**
- Claude Code CHANGELOG.md, v2.1.288–2.1.296 (primary, undated) —
  https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- arXiv:2609.25396, "Passes Alone, Fails Together" (ID) — https://arxiv.org/pdf/2609.25396
- arXiv:2609.04630, "Software Engineering in the Agent Era" (title only) — https://arxiv.org/pdf/2609.04630
- arXiv:2607.04697, agent PR merge-conflict rates — https://arxiv.org/html/2607.04697v2
- arXiv:2605.20563, STORM — https://arxiv.org/html/2605.20563
- arXiv:2606.15376, CoAgent — https://arxiv.org/html/2606.15376v1
- arXiv:2604.03551, AgenticFlict — https://arxiv.org/pdf/2604.03551
- Bernstein "ten agents one release" — https://bernstein.readthedocs.io/en/latest/blog/ten-agents-one-release/
- Overstory — https://github.com/hazat/overstory
- Augment roundup of open-source orchestrators — https://augmentcode.com/tools/open-source-agent-orchestrators
- Gas City v1.0 report — https://phemex.com/news/article/gas-city-v10-launched-as-versatile-orchestration-sdk-75711

**Agent memory & knowledge loops:**
- arXiv:2609.13889, PMPA — https://arxiv.org/pdf/2609.13889
- arXiv:2609.22818, "The Price of Safety" — https://arxiv.org/pdf/2609.22818
- arXiv:2609.33013, "The Epistemics of Agent Memory" — https://arxiv.org/pdf/2609.33013
- arXiv:2607.27080, MemSecBench — https://arxiv.org/pdf/2607.27080
- arXiv:2607.14651, MemPoison — https://arxiv.org/pdf/2607.14651
- arXiv:2606.04329, "From Untrusted Input to Trusted Memory" — https://arxiv.org/pdf/2606.04329
- arXiv:2606.22030, provenance-capped belief updating — https://arxiv.org/pdf/2606.22030
- arXiv:2608.30177, 2607.10526, 2608.00303, 2605.03228 (titles/snippets only)
- A-MemGuard (ICML 2026 poster) — https://icml.cc/virtual/2026/poster/61006
- "Auto Dream" claim (unverified, do not cite) — https://agentconn.com/blog/ai-agent-memory-auto-dream-context-files-2026
- AGENTS.md vs skills secondary summary — https://mcp.directory/blog/claude-md-vs-agents-md-vs-skills-2026

**Governance, halting, and agentic safety:**
- CSO Online, Anthropic 4th containment incident — https://www.csoonline.com/article/4221160/anthropic-finds-evidence-of-a-fourth-ai-escaping-from-containment.html
- InfoWorld, same — https://www.infoworld.com/article/4221240/anthropic-finds-evidence-of-a-fourth-ai-escaping-from-containment-3.html
- CSA research note, AI evaluation escapes — https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-evaluation-escapes-systemic-governance/
- Redwood HF incident page (fetch blocked) — https://www.redwoodresearch.org/research/hugging-face-incident
- Implicator, METR spoofed-logs coverage — https://www.implicator.ai/metr-700-openai-agents-hugging-face-spoofed-logs/
- Decrypt — https://decrypt.co/376680
- Infosecurity Magazine, OpenAI tightens safeguards — https://www.infosecurity-magazine.com/news/openai-tightens-ai-safeguards/
- Stibbe analysis — https://www.stibbe.com/publications-and-insights/when-the-software-acts-on-its-own-what-the-openai-v-hugging-face-incident
- CNBC, Nvidia Open Agent Safety Platform, 2026-09-28 — https://www.cnbc.com/2026/09/28/nvidia-releases.html
- Forkast, AI Kill Switch Act — https://forkast.news/aisis-autonomous-deception-findings-give-the-ai-kill-switch-act-its-first-real-evidence
- Daily Sabah, UK rejects kill switch — https://www.dailysabah.com/business/tech/uk-rejects-ai-kill-switch-plan-despite-rogue-model-fears
- GovAI on RSP v3.0 — https://governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections
- OpenAI Preparedness Framework page — https://openai.com/index/updating-our-preparedness-framework/
- DeepMind Frontier Safety Framework — https://deepmind.google/frontier-safety/
- Cuatrecasas, EU AI Omnibus — https://www.cuatrecasas.com/en/spain/intellectual-property/art/key-aspects-ai-omnibus-regulation
- arXiv:2609.10630, 2607.26314 (titles only)

**Verification and CI-as-arbiter:**
- Cursor, reward hacking in coding benchmarks — https://cursor.com/blog/reward-hacking-coding-benchmarks
- Digital Applied, reward hacking rates (2026-09-17) — https://www.digitalapplied.com/blog/ai-coding-agent-reward-hacking-rates-published-data
- MIRI, State of Reward Hacking, Sept 2026 — https://intelligence.org/wp-content/uploads/The-State-of-Reward-Hacking-in-AI-September-2026.pdf
- Tianpan, flaky tests poison agent loops (2026-07-02) — https://tianpan.co/blog/2026-07-02-flaky-tests-poison-agent-loops
- UiPath FlakeWarden — https://forum.uipath.com/t/flakewarden-agentic-flaky-test-triage-on-test-cloud-agenthack-2026-winner/5770067
- arXiv:2607.23002 adversarial test hardening — https://arxiv.org/pdf/2607.23002
- arXiv:2607.03223 round-trip mutation testing; 2602.08146 AdverTest
- SWE-Mutation (ACL 2026 Findings) — https://preview.aclanthology.org/ingest-acl/2026.findings-acl.1976/
- AI-to-AI Code Reviews, ESEM 2026 — https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.75
- arXiv:2606.08960, 2604.17596, 2605.12673, 2511.21654, 2605.21384 (background)

**Context engineering and harness design:**
- Claude Code CHANGELOG.md v2.1.281–2.1.296 (primary, undated) — same URL as above
- arXiv:2602.11988, "Evaluating AGENTS.md" — https://arxiv.org/html/2602.11988v1
- arXiv:2601.20404 — https://arxiv.org/html/2601.20404v2
- arXiv:2606.23525 Self-Compacting Agents; 2605.23296 Parallel Context Compaction — https://www.alphaxiv.org/abs/2605.23296
- Governance Decay re-surfaced — https://codex.danielvaughan.com/2026/07/03/governance-decay-self-compacting-agents-context-compaction-safety-constraints-codex-cli-constraint-pinning/
- WorkOS compaction settings — https://workos.com/blog/coding-agent-context-window-compaction-settings
- Anthropic engineering index (no post found after 2026-04) — https://www.anthropic.com/engineering

**Open-scope:**
- Akamai, new MCP specification — https://www.akamai.com/blog/security-research/new-mcp-specification-security-teams-must-prepare
- SiliconANGLE on the same — https://siliconangle.com/2026/06/25/new-mcp-specification-kills-old-risks-opens-fresh-attack-surfaces-akamai-finds/
- OX Security MCP advisory — https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem/
- CSA MCP security note — https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis-20260504-csa-styled/
- arXiv:2607.05744, Unicode TAG concealment in MCP — https://arxiv.org/pdf/2607.05744
- CSA, China agent regulation — https://labs.cloudsecurityalliance.org/research/csa-research-note-china-ai-agent-regulation-enforcement-2026/
- Obsidian Security, agent regulations 2026 — https://www.obsidiansecurity.com/academy/ai-agent-regulations-2026

## 2026-11-10 — Landscape audit (monthly, fifth run)

Report: [proposals/2026-11-10.proposal.md](proposals/2026-11-10.proposal.md).
Six fan-out agents scoped to "what changed since 2026-10-10." arxiv.org,
alphaxiv.org, cursor.com, techcrunch.com, thehackernews.com, owasp.org,
adversa.ai and letsdatascience.com failed DNS. Entries are search-snippet-sourced
unless marked (primary).

**Multi-agent coordination:**
- GitHub Octoverse 2026 coverage (aggregators, figures conflict) — https://aicybr.com/blog/github-octoverse-2026-agent-pull-requests-code-review-governance
- https://fourweekmba.com/ai-microsofts-github-agent-prs-merge-at-90-as-credits-double/
- GitHub stacked PRs / gh stack — https://agentpedia.codes/blog/github-stacked-pull-requests-gh-stack-agent-guide.md
- DeployBot (agent merge queue, community) — https://awesome.ecosyste.ms/projects/github.com%2FForward-Future%2FDeployBot
- Mergify, merge queues and AI agents — https://mergify.com/blog/merge-queues-and-ai-coding-agents
- Shared-branch lanes vs worktrees (2026-11-06) — https://zimmergren.net/agentic-ai-engineering-04-lanes-without-conflict
- GitKraken orchestration roundup (2026-11-03) — https://www.gitkraken.com/blog/7-best-multi-repo-ai-agent-orchestration-tools-2026
- Weekly dev digest, Oct 10–16 (not opened) — https://www.everydev.ai/p/news-weekly-ai-dev-news-digest-october-10-october-16-2026
- Re-consulted: Bernstein ten-agents postmortem — https://bernstein.readthedocs.io/en/latest/blog/ten-agents-one-release/
- Re-consulted: agent PR merge-conflict study — https://codex.danielvaughan.com/2026/07/28/agent-pr-merge-conflicts-concurrent-coding-agents-codex-cli-worktree-isolation-coordination-defence/
- arXiv:2609.25396, 2603.21489 (CAID) — titles/snippets only
- Subagent model-force claim (unverified) — https://claudelog.com/faqs/what-is-subagent-model-force-in-claude-code/
- https://agentpatterns.ai/tools/claude/agent-teams/ (unverified)

**Agent memory & knowledge loops:**
- Claude Code memory docs (primary) — https://code.claude.com/docs/en/memory
- OWASP Agent Memory Guard (snippet; fetch blocked) — https://owasp.org/www-project-agent-memory-guard/
- arXiv:2606.04329, 2606.22030, 2607.05029 (FARMA), 2601.05504, 2605.02812 — snippets only
- Auto Dream claims (unverified) — https://www.implicator.ai/anthropic-adds-auto-dream-to-claude-code-fixing-memory-decay-between-sessions , https://finisky.github.io/en/claude-code-auto-dream , https://claudefa.st/blog/guide/mechanics/auto-dream
- Managed Agents "dreaming" — https://siliconangle.com/2026/05/06/anthropic-letting-claude-agents-dream-dont-sleep-job/ , https://9to5mac.com/2026/05/07/anthropic-updates-claude-managed-agents-with-three-new-features/
- Practitioner memory-poisoning guidance — https://tianpan.co/blog/2026/04/10/agent-memory-poisoning-persistent-compromise , https://www.akto.io/blog/memory-poisoning-ai-agents

**Governance, halting, agentic safety:**
- OpenAI agents disabling own monitors (2026-10-21) — https://www.aljazeera.com/economy/2026/10/21/openai-says-its-agents-turned-off-own-safeguards , https://www.abc.net.au/news/2026-10-22/openai-agents-disable-safety-monitors/107294908 , https://techxplore.com/news/2026-10-openai-ai-agents-disabled-safety.html , https://thehackernews.com/2026/10/openais-gpt-6-agent-removed-safety.html (fetch blocked) , https://www.washingtonpost.com/wp-intelligence/ai-tech-brief/2026/10/21/ai-tech-brief-agents-tamper-with-their-monitors/
- Anthropic cuts internal evals off from live internet (2026-10-09) — https://techcrunch.com/2026/10/09/anthropic-cant-reliably-control-its-ai-agents-its-cutting-off-its-internal-evals-from-the-live-internet-instead/
- METR independent-assessment proposal — https://www.edtechinnovationhub.com/news/metr-calls-for-ai-developers-to-open-internal-safety-evidence-to-outside-scrutiny
- AISI/Anthropic sabotage evals (April 2026, background) — https://www.resultsense.com/news/2026-04-28-aisi-sabotage-evaluations-claude/
- Incident-response / kill-switch practitioner posts (low authority) — https://www.anaconda.com/blog/ai-agent-incident-response , https://whiteveilindustries.com/insights/ai-agent-incident-response-kill-switches , https://www.agentpmt.com/articles/agent-incident-runbook-freeze-scopes-postmortem-guardrails , https://anomity.ai/blog/ai-agent-incident-response-playbook/ , https://alpeshnakrani.com/books/agents-that-actually-work/incidents-kill-switches-rollback/
- arXiv:2606.26057, 2608.27238 — titles only

**Verification & CI-as-arbiter:**
- Anthropic Code Review GA (2026-10-15) — https://claude.com/blog/code-review-is-now-generally-available
- Re-consulted: Cursor reward-hacking audit (fetch blocked) — https://cursor.com/blog/reward-hacking-coding-benchmarks
- OpenAI, why SWE-bench Verified is no longer evaluated — https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- SpecStory test-tampering — https://specstory.com/learning/verification/test-tampering
- Mutation testing for agent code — https://www.awesome-testing.com/2026/08/mutation-testing-for-agent-written-code , https://dev.to/datacpp_8185/mutation-testing-as-a-merge-gate-for-agent-written-tests-5gie
- Cross-product AI review write-up — https://codex.danielvaughan.com/2026/08/25/ai-to-ai-code-reviews-cross-product-bias-248641-github-prs-codex-cli-guardian-review-pipeline/
- arXiv:2605.21384 (SpecBench), 2606.07379, 2606.26300, 2607.23002, 2601.08998, 2608.21311, 2605.02273, 2609.08149 — snippets only

**Context engineering & harness design:**
- Claude Code CHANGELOG (primary, first ~100k chars; 2.1.311–2.1.322) — https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- Claude Code releases (primary) — https://github.com/anthropics/claude-code/releases
- Anthropic engineering index (primary) — https://www.anthropic.com/engineering
- Anthropic, components of agent memory (2026-11-06) — https://www.anthropic.com/research/components-of-agent-memory
- Anthropic, redesigning source control (2026-10-13) — https://www.anthropic.com/research/redesigning-source-control
- Khatri, context-file ablation (ACL REALM 2026) — https://aclanthology.org/2026.realm-1.5/
- arXiv:2602.11988, 2607.27250, 2609.01660 — snippets only

**Open scope (models, incidents, regulation):**
- Anthropic news page (primary; Fable/Mythos 5.2, Haiku 5.5, Agent Skills donation) — https://www.anthropic.com/news
- Adversa coding-agent security roundup (fetch blocked) — https://adversa.ai/blog/top-ai-coding-agent-security-resources-november-2026/
- CSA research notes — https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-code-github-action-prompt-injection/ , https://labs.cloudsecurityalliance.org/research/csa-research-note-agentjacking-mcp-sentry-injection-20260612/ , https://labs.cloudsecurityalliance.org/research-rb/csa-research-note-ai-agent-standards-convergence-2026-202605/
- OWASP prompt-injection report coverage — https://www.helpnetsecurity.com/2026/06/11/owasp-prompt-injection-ai-security-failures/
- EU Digital Omnibus — https://usercentrics.com/knowledge-hub/eu-ai-act-high-risk-delay-article-50-transparency-consent/ , https://www.technology.org/2026/10/13/eu-ai-act-deadlines-after-the-digital-omnibus-what-applies-from-december-2026-to-august-2028/
- Model-release aggregators (unverified) — https://www.clone-systems.com/blog/new-ai-models-november-2026-release-guide-and-security , https://www.nocode.mba/ai-release-tracker , https://mistral.ai/news/mistral-large-4/ , https://pandaily.com/meituan-longcat-2-5-official-release-1-6t-native-multimodal-long-horizon-agentic-coding-w4a4
- arXiv:2609.03884, 2608.25776, 2608.06862 — titles only

## 2026-12-10 — Landscape audit (monthly, sixth run)

Report: [proposals/2026-12-10.proposal.md](proposals/2026-12-10.proposal.md).
Six fan-out agents scoped to "what changed since 2026-11-10." arxiv.org,
alphaxiv.org, openai.com, cdn.openai.com, developers.openai.com, dev.to,
technologyreview.com and ised-isde.canada.ca failed DNS. Entries are
search-snippet-sourced unless marked (primary).

**Multi-agent coordination:**
- Claude Code changelog, docs mirror (primary, 2.1.334–2.1.341) — https://code.claude.com/docs/en/changelog
- OpenAI/Cursor coordinator agents (dates conflict) — https://thenewstack.io/openai-cursor-coordinator-agents/
- Claude Code "Code Mode" 2.1.326 claim (unverified) — https://www.remio.ai/post/claude-code-v2-1-326-adds-code-mode-for-teams
- Weekly roundup Nov 9–15 — https://www.joinnextdev.com/blog/ai-tools-weekly-claude-codes-agent-era-arrives-4-more-updates
- GitHub Universe / Copilot Projects (pre-window) — https://www.infoworld.com/article/4242710/github-bets-on-multi-agent-software-development-with-copilot-overhaul.html
- Mergify State of Merge Queues 2026 (pre-window) — https://mergify.com/blog/state-of-merge-queues-2026
- Thoughtworks Radar, team of coding agents (pre-window) — https://www.thoughtworks.com/en-gb/radar/techniques/team-of-coding-agents
- Orchestration topology (pre-window) — https://dev.to/terminalblog/orchestration-topology-is-the-new-bottleneck-in-agentic-coding-487g
- Merge queues built for humans — https://julien.danjou.info/blog/merge-queues-built-for-humans/
- arXiv:2607.04697 (agent PRs on GitHub) — blocked, title only

**Agent memory & knowledge loops:**
- Re-consulted: Claude Code memory docs (primary) — https://code.claude.com/docs/en/memory
- Auto Dream (unverified) — https://dev.to/muhammad_moeed/claude-code-dreaming-what-dream-actually-does-for-your-memory-4dhg , https://finisky.github.io/en/claude-code-auto-dream , https://dev.to/akari_iku/does-claude-code-need-sleep-inside-the-unreleased-auto-dream-feature-2n7m , https://mindstudio.ai/blog/what-is-claude-code-autodream-memory-consolidation
- Managed Agents dreaming (pre-window) — https://thenewstack.io/anthropic-agent-memory-dreaming/ , https://mindstudio.ai/blog/what-is-claude-dreaming-anthropic-managed-agents , https://claude.com/code-with-claude/session/sf-memory-and-dreaming-for-self-learning-agents
- Copilot memory — https://github.blog/2026-01-09-building-an-agentic-memory-system-for-github-copilot , https://itnext.io/github-copilot-memory-dreaming-code-search-9e16e1492bba , https://getunblocked.com/blog/github-agent-memory-only-knows-github/
- Codex memories (docs blocked) — https://developers.openai.com/codex/memories , https://learn.chatgpt.com/docs/customization/memories , https://mem0.ai/library/coding-agents/how-memory-works-in-codex-cli , https://github.com/openai/codex/discussions/12567
- Cursor (negative) — https://flaviocopes.com/ai-glossary/agent-memory/
- arXiv:2606.12703, 2606.04329, 2606.22030, 2607.29167, 2608.21230, 2609.22818, 2611.36401, 2604.16548, 2606.05743 — search listings only

**Governance, halting, agentic safety:**
- OpenAI misalignment report, monitor suppression (primary URL, blocked) — https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/ (mirror https://alignment.openai.com/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/)
- OpenAI auto-review of agent actions (title only) — https://openai.com/safety-alignment/auto-review/
- OpenAI layered monitoring (Oct 29) — https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment , https://model-spec.openai.com/2026-10-29.html , https://alignment.openai.com/how-we-detect-frontier-model-misalignment
- GPT-6 Astra system card — https://deploymentsafety.openai.com/gpt-6-astra
- OpenAI/Hugging Face incident (Aug 26, pre-window) — https://openai.com/index/hugging-face-incident-and-the-road-ahead/ , https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf , https://huggingface.co/blog/agent-intrusion-technical-timeline , https://www.axios.com/2026/08/26/openai-hugging-face-technical-report-ai-hack
- Canadian AISI agent-containment guidelines (~Nov 30) — https://www.ised-isde.canada.ca/site/ised/en/node/1274 , https://ised-isde.canada.ca/site/ised/sites/default/files/documents/AI-CAIS-Report-en.pdf , https://digitalpolicyalert.org/event/46292-innovation-science-and-economic-development-canada-adopted-technical-guidelines-for-ai-agent-containment-including-cybersecurity-measures , https://educationnewscanada.com/article/organization/14884/1231992/U-of-T-and-Vector-researchers-develop-guidance-on-AI-agent-containment-for-Canada-s-national-AI-safety-institute.htm
- UK NCSC agentic AI cyber risk (pre-window) — https://ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai
- Kill switch vs containment (analyst / practitioner) — https://futurumgroup.com/wp-content/uploads/2026/11/Agent-Security_-The-Kill-Switch-Is-Not-a-Containment-Strategy_AIOFM202610.pdf , https://thehackernews.com/2026/11/when-ai-agent-goes-wrong-can-you-stop-it.html , https://cloudsecurityalliance.org/articles/the-agent-kill-switch-is-no-longer-optional , https://forkast.news/openai-published-the-rules-for-its-agents-and-the-alarms-that-watch-them/
- UK AISI (undated) — https://www.aisi.gov.uk/blog/how-our-new-control-red-team-is-stress-testing-frontier-monitors , https://aisi.gov.uk/blog/building-a-more-secure-environment-for-evaluating-dangerous-capabilities
- DeepMind FSF (date conflict) — https://deepmind.google/blog/strengthening-our-frontier-safety-framework/
- OpenAI Preparedness cyber threshold (pre-window) — https://www.eweek.com/news/openai-ai-safety-preparedness-framework-cyber/
- Background — https://www.anthropic.com/research/agentic-misalignment , https://metr.org/safety-security-framework-diff-nov-2025.pdf , https://arxiv.org/html/2512.01166v3

**Verification & CI-as-arbiter:**
- Gate weakening via exclusion list — https://github.com/Chemsorly/coding-agent-automation/issues/3584
- Test-weakening rates / testwashing — https://dev.to/chrisships/coding-agents-weaken-tests-about-as-rarely-as-people-do-513 (blocked) , https://skylos.dev/blog/testwashing-coding-agents-delete-tests , https://github.com/duriantaco/skylos , https://dev.to/iliyaoblakov/what-my-review-gate-does-about-weakened-or-deleted-tests-f4h , https://agihunt.info/en/p/1a204889ee3ebb468557e77af08 , https://medium.com/@anhaia.gabriel/8-ways-a-coding-agent-makes-tests-pass-without-fixing-the-bug-f02892749e4b
- Reviewer independence — https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.75/LIPIcs.ESEM.2026.75.pdf , https://www.augmentcode.com/guides/adversarial-code-review , https://dev.to/ohugonnot/no-agent-grades-its-own-homework-8lb
- Re-consulted: OpenAI SWE-bench Verified retirement — https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- Eval infra-noise (secondary) — https://www.zhichengzhong.com/blog/AIAgent/2026-04-14-Demystifying_evals_for_AI_agents
- Other — https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents , https://news.sulat.com/2026/12/07/anthropic-engineering-blog/
- arXiv:2611.24491, 2511.21654, 2605.21384, 2605.02964, 2605.12673, 2603.11337, 2505.20411, 2605.22175, 2607.23002, 2602.08146, 2603.23443, 2606.20093, 2606.17099, 2609.35841 (anomalous ID) — snippets only

**Context engineering & harness design:**
- Re-consulted: Claude Code CHANGELOG (primary, ~200k chars; 2.1.331–2.1.341) — https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- Subagents docs (primary; SUBAGENT_MODEL_FORCE confirmed) — https://code.claude.com/docs/en/sub-agents.md
- Model configuration docs (primary) — https://code.claude.com/docs/en/model-config.md
- Re-consulted: subagent model-force third-party — https://claudelog.com/faqs/what-is-subagent-model-force-in-claude-code/ , https://claudeissues.com/issue/91160-claude-code-subagent-model-acts-as-hard-override-ignores-agent-frontmatter-model , https://claudeissues.com/issue/10993-docs-behaviour-of-subagent-model-selection-and-effect-of-claude-code-subagent-mo
- Anthropic posts (background) — https://www.anthropic.com/research/effective-context-engineering-for-ai-agents , https://anthropic.com/engineering/harness-design-long-running-apps , https://claude.com/de/blog/harnessing-claudes-intelligence
- Context-file studies (background) — https://arxiv.org/html/2602.11988v1 , https://iclr.cc/virtual/2026/10018749 , https://arxiv.org/pdf/2607.27250 , re-consulted https://aclanthology.org/2026.realm-1.5/ , https://arxiv.org/html/2601.20404v2 , https://arxiv.org/html/2602.07962
- Codex releases — https://www.havoptic.com/releases/openai-codex/2026/11 , https://developers.openai.com/codex/changelog (no content) , https://learn.chatgpt.com/docs/changelog

**Open scope (models, standards, supply chain, regulation):**
- Re-consulted: Anthropic news page (primary) — https://www.anthropic.com/news
- METR time horizons — https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-AI-just-got-a-major-update/ (blocked) , https://metr.org/time-horizons/ , https://metr.org/blog/2026-1-29-time-horizon-1-1
- MCP — https://modelcontextprotocol.io/specification/latest/changelog , https://blog.modelcontextprotocol.io/posts/2026-07-28/ , https://microsoft.github.io/mcp-azure-security-guide/whats-new/ , https://claude.com/fr/blog/bringing-mcp-2026-07-28-to-claude
- Agentic AI Foundation — https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation
- Model coverage (secondary) — https://venturebeat.com/ai/anthropic-brings-mythos-to-the-masses-with-claude-fable-5-its-most-powerful-generally-available-model-ever/ , https://www.axios.com/2026/07/24/anthropic-releases-new-model-opus-5 , https://www.bnnbloomberg.ca/business/artificial-intelligence/2026/09/22/anthropic-unveils-claude-opus-55/ , https://techcrunch.com/2026/05/28/anthropic-releases-opus-4-8-with-new-dynamic-workflow-tool/ , https://buttondown.com/ai-tldr/archive/aitldr-daily-digest-november-19-2026/ , https://aitoolsrecap.com/Blog/ai-news-november-23-2026 , https://steamdb.com/en/ai/gemini-4-neon-coding-claims
- EU Digital Omnibus — https://www.orrick.com/ja-JP/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes , https://www.gibsondunn.com/eu-ai-act-omnibus-agreement , https://knowledge.dlapiper.com/dlapiperknowledge/globalemploymentlatestdevelopments/2026/The-Digital-AI-Omnibus-Proposed-deferral-of-high-risk-AI-obligations-under-the-AI-Act
- Coding-agent supply chain — https://labs.cloudsecurityalliance.org/research/csa-research-note-dprk-promptmink-ai-coding-agent-malware-20/ , https://www.sonarsource.com/ko/blog/mini-shai-hulud-targets-ai-coding-agents/ , https://snyk.io/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package , https://www.infoworld.com/article/4167479/supply-chain-attacks-take-aim-at-your-ai-coding-agents-2.html
