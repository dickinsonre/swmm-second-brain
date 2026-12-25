---
title: "S471: swmm5-xsect-lean README, 14 December 2026 (40 findings, Start here)"
type: source
raw: raw/notes/swmm5-xsect-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, swmm5, findings, verification]
drafted_by: Claude (Anthropic), Fable 5.2 and Opus 5.5, per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of dickinsonre/swmm5-xsect-lean as of 14 December 2026, the newest change to it at main 31ff1e9 (17 December). It is the 12 December README ingested as [S448](S448-swmmdynwave-lean-readme.md) with two changes: a new "Start here (December 2026)" section at the top, and a longer AI-use section. Everything else is word for word the same (our diff). Raw file: [raw/notes/swmm5-xsect-lean-readme-2026-12-14.md](../../raw/notes/swmm5-xsect-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section names Claude (Fable 5.2) for the SwmmDynwave work of 8 December and Claude (Opus 5.5) for the later stages, and adds: "Claude (Opus 5.5) also wrote the patch series, the corpus runs and their tracing, the later findings (35 to 38 among them), the USEPA and OpenSWMM 6 checks, the WebAssembly builds and the findings document (2026-12-10 to 2026-12-14). Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the new section)
- There are 40 findings, "newest first, with the offending C code, test decks and fixes", in `docs/findings/SWMM5 Lean Findings.docx`.
- 25 test-fix patches against EPA SWMM 5.2.4, one more experimental; a side-by-side WebAssembly page of stock and patched 5.2.4; the patches run on 3,052 corpus models under 200 KB "with every regression traced".
- The newest findings: 37, a Type 1 pump on a junction with no full volume pumps water out of an empty wet well; 38, a conduit's starting volume is booked differently from the way the dynamic wave solver books it, so the first step creates water; 39, a junction drained only by outlets freezes and loses its inflow (Caleb Buahin's NUM-09, found again); 40, water a conduit books at its outfall end moves with the outfall stage with no booked flow (booking fix experimental).
- "Of the 40 findings, 39 are still in every branch of the USEPA repository (master, develop and all development branches, checked 14 December 2026); only finding 35 (#144) is fixed, on five unreleased branches."
- "Nothing here has been posted to the USEPA repository." True on 14 December; issues were filed on 17 December ([S477](S477-swmm5-xsect-lean-upstream-ranking.md)).

**Supersedes** [S448](S448-swmmdynwave-lean-readme.md) as the current README.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md).
