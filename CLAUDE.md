> **Read [ANTI-SLOP.md](ANTI-SLOP.md) before any design or frontend work.** These are Dr Non's hard rules against AI design slop: empty space is a decision, subtract before you add, and the map comes first. The shared core is [Non-Slop](https://github.com/Nonarkara/Non-Slop). Run `tools/slop-lint.mjs` and `npx -y github:Nonarkara/Non-Slop render <url>` on any page you ship.

# CLAUDE.md — entry point for Claude-based agents

<!-- decision-geometry:v1 -->
## Task geometry before styling

Read [Decision geometry](DECISION-GEOMETRY.md) for every UI composition change.
Trace oversized introductions, sibling-stretched maps and separated controls to
the first unnecessary expansion. Keep the task, its evidence and its next action
legible together. Color, typography, alignment and zero horizontal overflow do
not clear a failed composition. Preserve earned content and operating regions;
use task-specific budgets, real viewport/state captures, a failing regression
mutation and independent review. The guide's fixture numbers are not universal.
<!-- /decision-geometry:v1 -->


This repo's canonical instructions are [`AGENTS.md`](AGENTS.md). This file exists
because `AGENTS.md` names `CLAUDE.md` as the Claude entry point, and a contract
that names a file which does not exist is the exact failure
[`skills/harness-hardening`](skills/harness-hardening/SKILL.md) was written for.

It is a pointer, not a parallel contract. Do not author rules here that belong in
`AGENTS.md` — mirrors drift, and the drift is always discovered late.

## Before your first edit

**Check whether you are a relay leg, not a fresh author:**

```bash
scripts/relay.sh status        # who held the baton last, and whether the chain converged
```

If a leg is closed and unruled, you are the next leg. Read
[`skills/agent-relay/SKILL.md`](skills/agent-relay/SKILL.md) first. The short form:
read the **diff** of the previous leg before its summary, rule on it (`confirm` /
`correct` / `reject`, with a file:line), then add your own work. Two consecutive
legs with zero corrections and the chain is done.

The standing constraints for the current chain are in the header of
[`docs/relay/RELAY.md`](docs/relay/RELAY.md). Read that block before touching
anything — it carries the constraints that a handoff would otherwise lose.

## What this repo is

The meta layer: skills, playbooks, references, and templates for shipping with
agents. No runtime, nothing to compile. Counts live in prose across many files,
and `make validate` is the only authority — it reads every live markdown file
that states a count, not a list of surfaces. After you add a skill or a playbook,
`make sync-counts` writes the new numbers and `make validate` proves them.
Never hand-edit a count to make a gate pass; that is the drift the gate exists
to catch.

## Anti-regression

This repository's distinctive parts are load-bearing and get flattened by
well-meaning cleanup. Before removing or "simplifying" any of these, say out loud
what replaces them:

- **Named incidents.** Every rule is paired with something that actually happened.
  Do not add a rule without one, and do not invent one to fill the slot. An
  invented statistic has already been shipped here once and reverted — see leg 02
  in [`docs/relay/RELAY.md`](docs/relay/RELAY.md).
- **The four shapes.** `skills/` (standing instructions), `playbooks/` (the
  reasoning), `reference/` (stable recipes), `templates/` (drop-in files). Content
  that belongs in one does not get duplicated into another.
- **The voice.** Production-tested, plain, humble, bilingual Thai–English. The
  repo ships [`no-ai-tells`](skills/no-ai-tells/SKILL.md); prose that violates it
  in this repo is a defect, not a style preference.
- **Count surfaces.** Eleven files carry the skill / playbook / reference /
  template counts. `make validate` is the authority.

## Before you claim done

```bash
make validate                  # counts, links, plugin packaging, description budget
scripts/relay.sh check         # every leg ruled on the one before it
```

Then report in [`skills/result-honesty`](skills/result-honesty/SKILL.md) buckets:
succeeded / failed / skipped / unverified.

## Anti-slop design rules (hard rules)

These are known AI design-slop patterns. Never re-create them. Check every page before shipping; fix any hit. They sit on top of Palette and any map-first rule.

1. **Boxes fit their content.** No text box, card, button or panel much wider or taller than its text. Padding follows type size (~0.5–1.5× line height). No fixed/min heights that leave empty space under short text.
2. **Balanced composition.** Deliberate grid; visual weight balanced. No heavy side with an empty side, no orphan block. Squint-test at desktop, tablet and phone.
3. **Readable line length (A4/A5).** Body **50–75 characters (10–13 words/line; 10–12 good, 13–14 okay, 15+ tiring)**; CSS `max-width: 65ch`. Thai/Chinese keep the same physical measure (~30–45 Chinese chars). At 10 pt A4 (20–25 mm margins = 160–170 mm, 15–17 words/line), use **105–120 mm**, wider margins, or **two columns / double-page spreads** (12 pt single-column A4 runs 12–14 words/line, near the ceiling). Balance wide screens with double-page reading or proportional bento boxes where the hole fits the food.
4. **No AI-slop fonts.** Banned as primary: Inter, Poppins, Montserrat, Roboto, Open Sans, Lato, DM Sans, Space Grotesk, Geist, Plus Jakarta Sans, Manrope, Nunito, system-ui-as-design-font. Prefer Bauhaus/Bayer Universal lookalikes: **Jost** first, Josefin Sans or League Spartan for display, Prompt or Kanit for Thai; matching geometric sans for Chinese. At most two families per product.
5. **No lazy ornaments.** No decorative boxes, borders, cards, dividers, blobs, gradients, glows or icon tiles only to fill or "balance". Every container groups things that belong together; if removing it loses no meaning, remove it. No emoji-as-icons, decorative stock icons, or generic gradient heroes.
6. **Clear hierarchy: something must win.** One obvious first look (hero number, map, headline), then second and third. Real contrast in size (≥1.5–2× type step), weight, colour and space. No equal-weight card grids. Squint-test must show a focal point.
7. **More slop to kill.** Centre-everything / symmetric card grids by default; fake depth (stacked shadows, glassmorphism, same radius everywhere); vague slogan heroes; filler copy ("Unlock the power…", "Seamless", "Revolutionize") and fake stats; too many colours (one meaningful accent); thick chrome that shrinks content; icons/badges on every line; dense same-size grey text.

**Pre-ship:** screenshot at 1440 / 1024 / 390; list hits against 1–7; fix; re-screenshot; different agent/person reviews — never self-review.

<!-- non-slop:start -->
## Design quality: Non-Slop
@.non-slop/AGENTS.md
@STYLE.md
Before any UI, page, dashboard, deck or visual work, read `.non-slop/AGENTS.md` and follow it.
`STYLE.md` lists this repo's deliberate choices: it wins over every generic rule, and nothing listed there is stripped.
Check with `node .non-slop/bin/non-slop.mjs scan .` (and `render <url>` when Playwright is installed). A different agent or person reviews; never self-review.
<!-- non-slop:end -->
