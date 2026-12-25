# Build Journal — Flight Recorder

> The narrative of the work. Every meaningful change to this stack is recorded here. The journal is maintained by the agent on the user's behalf — the *narrative*, not the *log*. A new builder reads the journal to understand what was built, what was added, what was discussed, and *why*.

This is the *black box* of the stack. It is always on.

---

## How the journal works

- **Append-only.** New entries are added at the bottom; old entries are not edited (corrections go in a new entry).
- **AI-maintained.** The agent maintains the journal on the user's behalf. The user is the operator; the agent is the data entry clerk.
- **The 5-line format.** Every entry is 5 lines: date, what, why, diff, tags. Anything more than 5 lines is moved to a separate doc.
- **A meaningful change is one of:** a new skill, a new playbook, a new reference, a new template; a deletion or rename; a breaking change to the install path; a security incident; a rename or rebranding; a milestone (100 skills, 1000 commits); a decision that closes a future option.
- **The discipline skill is `build-journal`.** See `skills/build-journal/SKILL.md` for the full procedure.

---

## 2015-09 → 2025-11 — The writing practice (the corpus)

**Date:** 2015-09-14 → 2025-11-30
**What:** 127 posts / 1.6 MB / 258,389 words / 197 comments / 63 inline images, on [nonharvard.wordpress.com](https://nonharvard.wordpress.com).
**Why:** The author's daily writing practice. 100 days in 2015, then kept going. The corpus is the *source code* of every skill in this stack.
**Diff:** External to the repo. The distillation into skills happened in Stage 4 below.
**Tags:** `corpus · origin · 10-years`

---

## 2025-07 — The first skill

**Date:** 2025-07 (approximate)
**What:** `design-by-writing-100-day-reflection-engine` — the first skill distilled from the corpus. Five core moves: vivid user story, problem-not-solution, listen-do-not-ask, 5-minute reflection, closing-in countermeasure. Seven patterns.
**Why:** The first attempt to package a daily practice as a *reusable instruction* for an agent. The proof that the distillation discipline (sample chapters → extract moves → strip personal content) could produce a load-bearing skill.
**Diff:** `skills/design-by-writing-100-day-reflection-engine/SKILL.md`
**Tags:** `first-skill · milestone · writing-as-design`

---

## 2026-09-03 — The first ecosystem survey (50+ repos)

**Date:** 2026-09-03
**What:** A survey of 50+ GitHub repositories across 7 themes (full-stack templates, dashboards, chatbots, databases, auth, maps, CCTV) + 7 additional themes (anti-slop aesthetics, cybersec, reverse-engineering, deep research, qualitative reasoning, anthropological studies, free LLM APIs).
**Why:** To identify which disciplines the stack was missing, which were covered, and which were net new. The survey was a discipline check, not a vendoring exercise.
**Diff:** `reference/stack-ecosystem.md` (the audit) + 3 follow-up skills (aesthetics-and-economy, free-api-keys, browser-use)
**Tags:** `ecosystem-survey · discipline-check · not-vendoring`

---

## 2026-09-08 — Corpus extraction round 1: the nonism bundle

**Date:** 2026-09-08
**What:** Four candidate skills were distilled from the corpus in one sitting via an LLM call. Of the four, only `design-by-writing-100-day-reflection-engine` was strong enough to ship; `self-managed-project-mastery` and the bulk of `reasoning-argument-logic` + `storytelling-the-writing-craft` were rejected as personal-philosophy cheatsheet cards. Three rules were cherry-picked into existing skills (1 into `karpathy-guidelines` §1a *Reflexivity*, 2 into `make-it-stick` §7, 1 into `no-ai-tells` §4.13).
**Why:** First attempt at *systematic* distillation. Lesson learned: *the discipline travels, the implementation is one of many*; sample 2-4 chapters, extract paths not content, cap at 3 skills per round.
**Diff:** `skills/design-by-writing-100-day-reflection-engine/SKILL.md` (curated) + cherry-picks into 3 existing skills
**Tags:** `corpus-extraction · round-1 · nonism-bundle`

---

## 2026-09-09 — Corpus extraction round 2: 3 more paths

**Date:** 2026-09-09
**What:** Three new skills distilled from the corpus, one per the 5 themes the user named (logic/argument, moral, aesthetics/economy): `argument-construction`, `moral-reasoning`, `aesthetics-and-economy`. Each is a *path* (decision logic), not a vendored blog argument.
**Why:** The corpus had more load-bearing ideas than the round 1 bundle captured. The 5 themes mapped to 5 decision types a builder faces. Three of the five themes were net new; two (design thinking, meaning of life) were covered or weak.
**Diff:** `skills/argument-construction/SKILL.md`, `skills/moral-reasoning/SKILL.md`, `skills/aesthetics-and-economy/SKILL.md`
**Tags:** `corpus-extraction · round-2 · 100-skill-milestone`

---

## 2026-09-09 — Corpus extraction round 3: 3 more paths

**Date:** 2026-09-09
**What:** Three more skills from the same 5-theme map: `systems-thinking`, `qualitative-reasoning`, `design-anthropology`. The three stack as layers — SOURCE (where the counter-example comes from), JUDGMENT (how to reason in fuzzy territory), DECISION (the path when no right answer). `design-anthropology` is the SOURCE layer; `qualitative-reasoning` is the JUDGMENT layer; `moral-reasoning` is the DECISION layer.
**Why:** The remaining two themes (systems thinking, qualitative reasoning) were net new. The 5-layer map was the *minimum* needed to make the system robust.
**Diff:** `skills/systems-thinking/SKILL.md`, `skills/qualitative-reasoning/SKILL.md`, `skills/design-anthropology/SKILL.md`
**Tags:** `corpus-extraction · round-3 · layered-discipline`

---

## 2026-09-09 → 2026-09-10 — Agent community skills (Ponytail, Caveman, design-extract, gstack T1)

**Date:** 2026-09-09 → 2026-09-10
**What:** Eight community skills added: `ponytail` (YAGNI ladder, MIT-credited to DietrichGebert), `caveman` (output compression, MIT-credited to JuliusBrussee), `design-extract` (orchestrator for design-extraction tools), and 8 Tier-1 gstack skills (cso, canary, health, devex-review, careful, context-save, context-restore, learn).
**Why:** Each skill filled a real gap identified in the ecosystem survey. The community skills were attributed to their original authors; the Tier-1 gstack skills were distilled from the Gary Tan gstack (Tier 1 only; Tier 2/3 deferred).
**Diff:** `skills/ponytail/`, `skills/caveman/`, `skills/design-extract/`, `skills/cso/`, `skills/canary/`, `skills/health/`, `skills/devex-review/`, `skills/careful/`, `skills/context-save/`, `skills/context-restore/`, `skills/learn/`
**Tags:** `community-skills · attribution · gstack`

---

## 2026-09-10 — LLM stack refresh (free-api-keys, local-llm-ollama)

**Date:** 2026-09-10
**What:** Two changes to the LLM access path. (1) `free-api-keys` — a new skill with 13 no-card providers (Groq, Google AI Studio, Cerebras, OpenRouter, Cloudflare Workers AI, AI Horde, LLM7.io, Puter.js, Cohere, Mistral, NVIDIA NIM, Hugging Face, SambaNova) ranked by use case. (2) `local-llm-ollama` — refreshed with Gemma 4 e2b (8 GB slot), DeepSeek-R1 8B/14B/32B (reasoning), Qwen3 4B/8B/14B/30B (all-rounder), 5-row hardware profile (8/16/32/64/128 GB), and opencode CLI use with Muse Spark 1.6 free as the default no-card chat. (3) `reference/free-apis.md` expanded from 4 to 15 providers.
**Why:** The 2026 LLM access path needs both *offline* (local Ollama, for embeddings and drafts) and *free cloud* (for reasoning the small model can't do). The discipline: pick by *what the call is for*, not by cost.
**Diff:** `skills/free-api-keys/SKILL.md`, `skills/local-llm-ollama/SKILL.md`, `reference/free-apis.md`
**Tags:** `llm-stack · 2026-refresh · offline-and-cloud`

---

## 2026-09-10 — Adrian Martinez Curated Web Design Skills

**Date:** 2026-09-10
**What:** `adrian-martinez-curated-web-design-skills-2026` — a new skill distilled from Adrian Martinez's *55 Award-Winning Websites and Why They Work (2026)*. The 5 axes: perception, mechanism, intent, contrast, time. The two-part form: "Why it works" + "Business lesson". 14 tells to refuse.
**Why:** The user forwarded the article with a note: "It's so beautiful - how the descriptions transcend our perception of what visual designs can do to meaning of words and vice versa." The skill captures the *descriptive practice* — the discipline of writing *about* design with the same craft as the design.
**Diff:** `skills/adrian-martinez-curated-web-design-skills-2026/SKILL.md`
**Tags:** `aesthetics · design-description · sourced`

---

## 2026-09-10 — Cyber-hygiene + off-grid + the philosophical spine (playbook 16)

**Date:** 2026-09-10
**What:** Three changes. (1) `playbooks/16-the-philosophical-spine.md` — the *why* of the 100 skills, in one document. 5 layers (Moral & Judgment, Human-Centered Subject, Aesthetic & Economic, Systemic & Long-Term Invariants, Epistemic Humility & Truth Gates), 5 moves for the agent, 8 rules of cyber-hygiene, 6 rules of off-grid operation. (2) The 8 cyber-hygiene rules added: no secrets in repo, no proprietary code shipped as original, no public API without auth, no third-party library without SBOM, no backup without restore drill, no local data without backup/deletion plan, no production access without watch list, no deploy without verification. (3) The 6 off-grid rules added: plain Markdown is the source of truth, no JSX/MDX in source, complete book in `docs/`, local LLM is the fallback, validator is the gate, operator's memory is local.
**Why:** The user asked for the 4 operational requirements: cyber-hygienic, tight in operationalities, machine-readable, off-grid usable. The 5+5+8+6 rules codify all four.
**Diff:** `playbooks/16-the-philosophical-spine.md`
**Tags:** `philosophical-spine · cyber-hygiene · off-grid · 100-skill-anchor`

---

## 2026-09-10 — Ecosystem survey 2 (3 net new skills + 4 declined)

**Date:** 2026-09-10
**What:** The user asked about 7 ecosystem skills: browser use, agentmemory, scientical agent skills (K-Dense 165), diagram design, anthropic cybersecurity (mukul975 818), awesome harness engineering (walkinglabs), OpenViking. 3 net new: `browser-use` (the INTERACTION layer, pairs with browser-as-t the VERIFICATION layer), `diagram-design` (the 7 rules for diagrams that survive being looked at), `research-methodology` (the 7 moves for research that survives the test of time). 3 declined: agentmemory (covered), anthropic-cyber (vendor pack anti-pattern), awesome-harness-eng (the repo IS the answer). 1 deferred: OpenViking (parallel implementation of obsidian-mcp-forge; reference not skill).
**Why:** Each of the 3 net new skills filled a real gap. The vendor-pack candidates were declined to preserve the *path* discipline (not the content).
**Diff:** `skills/browser-use/SKILL.md`, `skills/diagram-design/SKILL.md`, `skills/research-methodology/SKILL.md`
**Tags:** `ecosystem-survey-2 · 103-skill-milestone · discipline-extraction`

---

## 2026-09-11 — The Tesla framing (Antigravity)

**Date:** 2026-09-11
**What:** A new section in `README.md` ("The Shift: From Stick-Shift Driving to the Autonomous Tesla") and a new section in `QUICKSTART.md` ("0. The 60-Second Autonomous Tesla Bootstrap"). The framing introduces the "Passenger-Director" mental model and the 4-decision framework (Destination, Speed, Superchargers, In-Cabin Experience).
**Why:** The user requested a beginner on-ramp and a "Passenger-Director" / "autonomous" framing for non-technical users. The change is documented as 4fab67c by Antigravity (Google's agent).
**Caveat:** The "Passenger-Director" framing overlaps with the existing `director-not-typer` skill (which carries the same thesis: "Keep human intent and taste separate from agent implementation mechanics"). The 4-decision framework is the load-bearing part; the metaphor is the wrapper.
**Diff:** `README.md`, `QUICKSTART.md`
**Tags:** `on-ramp · parallel-agent · mental-model`

---

## 2026-09-11 — About + Journal + build-journal (this entry)

**Date:** 2026-09-11
**What:** Three additions. (1) `ABOUT.md` — the author + research + origin story, with the 7 core components from the corpus and the 3-arc lineage. (2) `JOURNAL.md` (this file) — the flight recorder. (3) `skills/build-journal/SKILL.md` — the discipline of maintaining the journal.
**Why:** The user said "I always have an About button where I talk about myself and provide research to go with that particular work. Also build that in, because I think it's always good to have a black box, like a flight record, with you at all times. That way, people know what has been built, what has been added, and what has been discussed. You can do this by prompting AI to keep a recording of all this information on your behalf. Your About section and research section should include the core components of the work you started off with there first, before it later on became the system."

The iPhone-unboxing principle: the new builder should not need to ask the author for any step. The About is the device; the Journal is the full battery; the QUICKSTART is the first boot.
**Diff:** `ABOUT.md`, `JOURNAL.md`, `skills/build-journal/SKILL.md`, `README.md` (trim Tesla), `QUICKSTART.md` (trim metaphor)
**Tags:** `about · journal · iPhone-unboxing · user-experience`

---

## 2026-09-12 — Zero-code starter dashboard & public datasets / APIs infrastructure

**Date:** 2026-09-12
**What:** (1) `reference/public-datasets.md` curated from `awesome-public-datasets` (Earth observation, climate, economics, demographics, mobility, ML commons). (2) `reference/free-apis.md` expanded with zero-auth open knowledge & dev APIs (Wikimedia, HN Algolia, REST Countries) and Operational Safety Protocol. (3) `skills/public-api-integration/SKILL.md` for SWR cache, CORS handling, and circuit breaking. (4) `templates/starter-dashboard.html.template` and `setup.sh` update: `./setup.sh --init-project` now instantiates an instant `index.html` that runs in browser with live telemetry without build tools or keys. (5) Full synchronization of count surfaces (145 skills, 16 playbooks, 12 references, 14 templates) incorporating 4 book skills (Pinker, Heath, Dobelli, Osterwalder) and restoring all YAML frontmatters.
**Why:** Provide a turn-key vibecoding infrastructure where a complete non-programmer clones the repo, runs one command, opens a live, beautiful dashboard in their browser, and immediately directs AI agents as a "Passenger-Director" in an autonomous vehicle.
**Diff:** `reference/public-datasets.md`, `reference/free-apis.md`, `skills/public-api-integration/SKILL.md`, `templates/starter-dashboard.html.template`, `setup.sh`, `README.md`, `AGENTS.md`, `QUICKSTART.md`, `BLUEPRINT.md`, `CATALOG.md`
**Tags:** `public-apis · public-datasets · starter-dashboard · zero-code · 145-skills`

---

## 2026-09-14 — Fork-safe installer and cross-agent compatibility audit

**Date:** 2026-09-14
**What:** Made skill installation additive instead of destructive; repaired every skill rejected by the official Codex validator; updated local-LLM, messaging, podcast, public-API, AppSec, and optional Strix guidance; added installer regression coverage and a security policy; made project bootstrap signing-safe and added the promised security, SQLite, and CSP defaults.
**Why:** A fork-and-use stack must preserve a user's Gary Tan, Karpathy, and personal skills, and its advertised skill count must mean every entry actually loads across agents.
**Diff:** `scripts/install-skills.sh`, `scripts/test-install-skills.sh`, `scripts/validate_repo.py`, `skills/`, `reference/strix-when-to-run.md`, `SECURITY.md`, plugin manifests, catalog and count surfaces
**Tags:** `fork-safety · cross-agent · local-llm · messaging · podcast · appsec · official-validator`

---

## 2026-09-14 — MoMA correction and the Mama Rule

**Date:** 2026-09-14
**What:** Corrected the design language to Dr Non's MoMA-inspired rules and added the Mama Rule as a real-human release gate inside `human-walkthrough`: an older, nontechnical first-time user must complete the critical path without coaching.
**Why:** Visual rigor and ordinary usability are different proofs. MoMA governs the surface; Mama proves that the surface can be understood, completed, and recovered from by the person the builder is most likely to overlook.
**Diff:** `skills/human-walkthrough/SKILL.md`, `skills/no-design-tells/SKILL.md`, `reference/named-aesthetics.md`, onboarding and routing docs, plugin manifests
**Tags:** `moma · mama-rule · real-user-test · older-users · usability-gate`

---

## 2026-10-02 — Wada colour chords become part of the design spine

**Date:** 2026-10-02
**What:** Distilled Sanzo Wada's *A Dictionary of Color Combinations, Vol. 1* into `wada-colour-chords`, a production method for 2–4 colour relationships, unequal visual weights, semantic separation, perceptual reconstruction, and accessibility proof; wired its signature rule through the colour, DNA, Axiom, scaffold, router, and library surfaces.
**Why:** Historical palettes should give agent-built interfaces authorship and tension without turning scanned ink values into false digital precision or allowing decorative colour to erase wayfinding and status meaning.
**Diff:** `skills/wada-colour-chords/`, `skills/colour-and-type/SKILL.md`, `skills/design-dna/SKILL.md`, `skills/axiom-design-core/SKILL.md`, `templates/design-tokens.css.template`, `setup.sh`, routing/count surfaces, plugin version 1.8.0
**Tags:** `sanzo-wada · colour-chords · design-lineage · accessibility · book-to-skill`

## 2026-10-02 — Authored design above the compliance floor

**What:** Added `bauhaus-human-design`, its source field guide and explicit reading
ledger; routed it from Axiom design core and the catalogue. Palette carries a
mechanically mirrored copy and a single-file agent guide.
**Why:** Dao's compliant palette still left the reading composition weak. The new
method requires a human task, conserved content, two structural alternatives,
communication and deep-entry navigation evidence before surface polish.
**SIC:** Five book sources and five pinned repository studies inform original
procedural writing. No wholesale packs or books are redistributed. The ledger
states selected close reading, not completion of all five books.
**Verification:** Repository and skill-format validators; Palette's real browser
flows, reflow, native disclosures and download bytes. Fresh review identified a
small target and excess type tiers, corrected before release. Real-person and
fluent-language review remain unverified.
**Tags:** `bauhaus · functional-design · communication · anti-slop · source-credit`

**Date:** 2026-10-02
**What:** Added `bringhurst-contextual-type`: content/task/medium/script brief → body and companion roles → real-text proof → typography receipt.
**Why:** Appropriate type needs evidence; unfamiliar faces, automatic tight tracking and universal Latin measure limits do not establish human craft.
**Diff:** New original skill/source ledger; colour-and-type guidance corrected; routes and counts updated; portable mirrors and project-specific guidance in Palette, MoMA Rules, Rams × NYCTA and Axiom Design Core. Source is selected close reading of the supplied second edition / 1997 printing, not a full-book completion claim.
**Tags:** `typography · bringhurst · multilingual · context · anti-slop · source-credit`

**Date:** 2026-10-04
**What:** Added `design-slop-field-guide`: 18 patterns of AI design slop in five groups (truth, reader, layout, colour, process), each with evidence, danger, a runnable test and a fix, plus a 19-line pre-ship checklist.
**Why:** A study of 44 citizen-built, mostly AI-assisted flood apps (Thailand, 27 Sep – 3 Oct 2026) and FloodDash's own corrections showed the same failures recurring: no-data rendered as safe, fallback shown as live, unsourced advice ("passable"), wrong place, overlapping controls, one neon accent doing every job, agent reports that do not match the diff.
**Diff:** New skill + `field-guide.md`; catalogue row; counts 177 → 178. Same guide filed in MoMA Rules, Axiom Design Core, Rams × NYCTA Design Core and Palette, each with a note on which patterns that repo's own checks catch.
**Tags:** `anti-slop · design-slop · civic · crisis-ui · field-evidence · honesty`

---

## 2026-10-05 — Obsidian coding MCP, after the dual-Mac audit

**Date:** 2026-10-05
**What:** `obsidian-mcp-forge` now matches the live forge: filesystem `obsidian-bridge` is the coding MCP, the brain CLI resolves from the shipped `mcp/` tree or `OBSIDIAN_BRAIN_CLI`, the daily cull age-filters, and one machine is the nightly writer.
**Why:** The 2026-10-05 dual-Mac audit found REST reading as up with a dead port, Codex leaking one bridge per thread, `$VAULT/.mcp` copies missing on a fork, and a second machine drifting onto another vault. Absolute `/Users/<name>` paths do not travel.
**Diff:** `skills/obsidian-mcp-forge/SKILL.md`, `README.md`, `skills/shared-memory-hub/SKILL.md`, `docs/lessons/2026-10-05-dual-mac-obsidian-mcp.md`
**Tags:** `obsidian · mcp · dual-mac · forge-first · hygiene`

---

## 2026-10-09 — A Durable Object alarm that bills while you sleep

**Date:** 2026-10-09
**What:** Added `cf-runaway-cost`: fail a Workers review when `setAlarm`, a self-call, a KV/D1/R2 write, a fast poll, a bare Wrangler config, `accept()`, or a new paid binding ships without the guard. Wired into the four slop skills. A grep script and fixtures run in `make test`.
**Why:** On 8 Oct 2026 @shmily7 paid US$10,811.41 after a Codex-written Durable Object alarm kept scheduling itself with `Date.now()`. Cloudflare budget alerts send mail. They do not stop the meter. The default notice is often $10, a day late.
**Diff:** `skills/cf-runaway-cost/SKILL.md`, `scripts/cf_runaway_cost_check.py`, `scripts/test-cf-runaway-cost.sh`, `skills/code-slop-patterns/SKILL.md`, `skills/pr-slop-patterns/SKILL.md`, `skills/adversarial-review/SKILL.md`, `skills/slop-detect-stack/SKILL.md`
**Tags:** `cloudflare · durable-objects · runaway-cost · anti-slop · named-incident`

## 2026-10-11 — Plug-and-play claims meet the fresh-clone test

**Date:** 2026-10-11
**What:** Separated Gemini and Antigravity installation; added root-onboarding Cursor support, exact static contracts, README/component reference, a start launcher and a prerequisite doctor. Starter feeds now report unavailable or partial states and fit 320px.
**Why:** The public-clone audit could pass file-existence checks while handing newcomers unusable npm commands and a false green LIVE indicator. Commands and status now describe observed reality.
**Diff:** `scripts/scaffold_static.py`, `scripts/doctor.sh`, `scripts/test-starter.mjs`, `scripts/test-starter-browser.mjs`, `docs/lessons/2026-10-11-plug-and-play-contracts.md`
**Tags:** `bootstrap · developer-experience · wrong-green · cross-agent · first-use`

---

## 2026-10-12 — One agent contract, checked against the gate skills

**Date:** 2026-10-12
**What:** Added `agent-instructions/` (`MASTER.md`, `REPO-TEMPLATE.md`, `README.md`) and linked it from the README. `AGENTS.md` now says 179 skills in both places and names the new title, Dr Non's Vibe Coding Stack.
**Why:** Hosts were each growing a private rules file. The draft contradicted non-bluff (merge and deploy without a person, "done" without a receipt), vibe-review (a Done bucket instead of Succeeded), and the design system anti-slop defers to (amber wayfinding, named faces, code slop).
**Diff:** `agent-instructions/`, `README.md`, `AGENTS.md`, `JOURNAL.md`
**Tags:** `agent-contract · non-bluff · anti-slop · counts`

## 2026-10-14 — Security boundaries, with evidence instead of a badge

**Date:** 2026-10-14
**What:** Added Cloudflare security, Claude host security and authorized Strix pentesting skills; a source-to-edge release playbook; reviewed settings and evidence templates; scaffold and CI regression gates.
**Why:** The director requested full-stack protection. Review advice does not enforce permission boundaries, and a clean scanner result cannot establish coverage. New projects now state their unverified controls explicitly.
**Diff:** `skills/cloudflare-security/`, `skills/claude-security/`, `skills/strix-authorized-pentest/`, `playbooks/17-security-from-source-to-edge.md`, `templates/security-release.py.template`, `docs/lessons/2026-10-14-security-evidence-is-not-clearance.md`
**Tags:** `security · cloudflare · claude · strix · evidence`

## 2026-10-20 — The agent gets hands on a real phone

**What:** Added `device-automation` (drive a real phone or emulator with vision, not guesses) and `templates/device-test-rules.md.template` (the mounted testing mindset), wired into `new-project.sh`. Removed a duplicated paragraph in `BLUEPRINT.md` left by an earlier edit.
**Why:** `browser-as-t` proves web behaviour; nothing proved the app itself. The path — explore before coding, reactive vs planned routing, dynamic-first locate, prove-it-or-say-unverified — is vendor-agnostic. ARTEMIS (Apache-2.0) is one implementation, not the point.
**SIC:** Google's 99%+ AndroidWorld is a company-reported benchmark on 20+ Google-chosen apps; it says nothing about our onboarding or our auth. Recorded as a claim, not a promise. ARTEMIS is Android-only; iOS is roadmap. On merge I found upstream had already shipped a fuller `anti-slop-design` (PR #24) and took theirs over my fix; the local copy had been a stale partial.
**Diff:** `skills/device-automation/SKILL.md`, `templates/device-test-rules.md.template`, `CATALOG.md`, `scripts/new-project.sh`, `BLUEPRINT.md`, count surfaces 182→184 skills, 20→21 templates
**Tags:** `device-automation · android · artemis · mcp · testing · proof`

## 2026-10-19 — Composition belongs to the subject

**Date:** 2026-10-19
**What:** Packaged the existing local anti-slop design skill for public forks, credited and mapped all eleven Ruttl web-design topics to their existing skill owners, and added a composition method and reusable brief to Bauhaus Human Design.
**Why:** A list of visual prohibitions does not tell a builder how to arrange this particular subject. The method asks for two content-led alternatives, familiar controls, purposeful space and evidence; it does not certify taste or human usability.
**Diff:** `skills/anti-slop-design/`, `skills/bauhaus-human-design/`, `scripts/test-install-skills.sh`, README/catalog/agent routing and synchronized counts. Byte-for-byte resource installation checks and the full test suite passed; independent review found no actionable issues. No product UI changed or human usability session occurred.
**Tags:** `composition · bauhaus · anti-slop · ruttl · source-credit · portable-skills`
## 2026-10-20 — Spatial hallucination becomes a reviewable contract

**Date:** 2026-10-20
**What:** Added the anti-spatial-hallucination guide and an identical reference inside the existing anti-slop design skill.
**Why:** Dr Non’s Shanghai reviews showed that a correctly aligned small cartoon could still be patched onto the page; narrative relationship must be decided before dimensions.
**Diff:** Root guide, README, ANTI-SLOP and anti-slop skill entrypoint/reference; no new skill or count change.
**Tags:** `spatial-hallucination · composition · narrative-images · access · codex`

## 2026-10-23 — The badge was never the count

**Date:** 2026-10-23
**What:** Taught the validator to read the collection's size where it is written in prose — the README tree and four-shapes table, the AGENTS contract, the deck and the infographic companion — proved the gate by mutation, and repaired every number it found, including the README's missing playbook 17 and a list item in AGENTS.md that ran into the next one.
**Why:** Two harvests had drifted the deck across two generations (69 in the body, 169 in the headline, 184 in the tree) while the gate read only the badge, so the deck's own claim that the validator enforces the counts was false. A corrected number is a snapshot that drifts again; the gate is what stops it.
**Diff:** `scripts/validate_repo.py`, `scripts/sync-counts.py`, `Makefile`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `INFOGRAPHICS.md`, `docs/deck/`, `docs/lessons/2026-10-23-the-badge-was-never-the-count.md`; no skill added, no count changed.
**Tags:** `counts · gate · drift · deck · validator · mutation-proof`

## 2026-10-23 — The gate that read a list, and what it missed

**Date:** 2026-10-23
**What:** Three independent reviews of the count gate, each by a different agent, and each one right. The first returned DO NOT SHIP: the gate read five named files plus the deck, and ten stale counts survived on live surfaces — including the README's own tree map, far below the badge that says 184. The second caught the writer counting skill files while the checker counted skill directories, and the writer writing a sentence holding two generations of the same count. The third caught the writer's refusal rule defeated by inline code, the gate reading the plain form of "`SKILL.md` files" but not the escaped form the repo's own docs publish, and the gate rejecting the escape it documented. Rebuilt the gate to read every live markdown file with one shared definition of a count claim, gave the writer and the checker one source of truth for the count, and repaired what each review found.
**Why:** A gate that reads a list of surfaces misses everything the list forgot, and a list rots. Replacing `999` for ten counts left `make validate` printing OK, so the deck's claim that the validator enforces the counts was still false — it had only moved. The review also caught the writer counting skill files while the checker counted skill directories, and two table rows merged into one line on the very lines the first pass edited.
**Diff:** `scripts/validate_repo.py`, `scripts/sync-counts.py`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `README.md`, `ABOUT.md`, `reference/stack-ecosystem.md`, `reference/library/README.md`, `playbooks/`, `skills/`, `docs/deck/`, `docs/relay/RELAY.md`, `docs/lessons/2026-10-23-the-badge-was-never-the-count.md`; no skill added, no count changed.
**Tags:** `counts · gate · independent-review · drift · validator · mutation-proof`

## 2026-10-27 — Task geometry becomes a shared release concern

- What: add the expansion-chain diagnosis and decision-proximity/preservation gate to existing anti-slop guidance, templates and agent entry points.
- Why: the Khao Lak pilot passed styling checks while a stretched map, large title and repeated reading bands displaced the useful task.
- Diff: DECISION-GEOMETRY.md; tools/decision-geometry/; anti-slop reference; project templates; CI regression job.
- Proof: browser fixture at four viewport sizes; deliberately oversized, stretched, distant, hidden, bleeding, clipped and obstructed states fail. Independent review prompted offscreen-preservation and report-boundary fixes.
- Tags: spatial-hallucination, anti-slop, task-geometry, preservation.


## 2026-11-04 — Reconcile the hierarchy routes

**Date:** 2026-11-04
**What:** Integrated the hierarchy routing from PR #28 with the existing glance-path and kinetic-grid sections, preserving task geometry and local count-gate commits.
**Why:** Parallel agents had left overlapping rules and provisional upstream status text; one route per rule keeps the owner laws, MSH precedence and project style visible without duplicate instructions.
**Diff:** [PR #28](https://github.com/Nonarkara/dr-non-vibecoding-skills/pull/28), [anti-slop-design](skills/anti-slop-design/SKILL.md), [applied spatial guide](ANTI-SPATIAL-HALLUCINATION.md).
**Tags:** `hierarchy · reconciliation · agent-relay`

## 2026-12-25 — Reading-measure law, 8-language README, and mirror sync

**Date:** 2026-12-25
**What:** Added the reading-measure law (50–75 chars / 10–13 words/line; 10–12 good, 13–14 okay, 15+ tiring; A4 10 pt 105–120 mm or two-column spreads vs 12 pt 12–14 words; double-page spreads and proportional bento boxes) across rules, skills, instructions, and CSS/HTML templates; synced both drifted `Non-Slop` mirrors; rebuilt `README.md` in an English-only body with narrow 2-column spreads, 4 Mermaid diagrams, and an 8-language LLM-executable principle brief table (EN, TH, ZH-Hant, JA, KO, DE, FR, AR); expanded the GitHub repository About description and topics.
**Why:** Full-width lines drop reader comprehension like walking a pirate's plank, and newcomers or standalone LLMs needed a short, scannable, international brief that transfers the stack's operating rules without cloning the repo.
**Diff:** `ANTI-SLOP.md`, `ANTI-SPATIAL-HALLUCINATION.md`, `CLAUDE.md`, `README.md`, `agent-instructions/MASTER.md`, `skills/anti-slop-design/`, `skills/bauhaus-human-design/SKILL.md`, `skills/beyond-the-screen/SKILL.md`, `skills/bringhurst-contextual-type/SKILL.md`, `skills/design-slop-field-guide/visual-slop.md`, `templates/design-tokens.css.template`, `templates/starter-dashboard.html.template`, `templates/component-library.html.template`.
**Tags:** `reading-measure · bento · i18n · readme · mirrors · github-about`
