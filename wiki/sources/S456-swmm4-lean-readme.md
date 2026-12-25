---
title: "S456: Swmm4-lean, SWMM 4.4H in Lean 4 run against the compiled Fortran (README, commit 7509587)"
type: source
raw: raw/notes/swmm4-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, swmm4, swmm-history, verification]
drafted_by: Claude (Anthropic), Opus 5.5, per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/Swmm4-lean at commit 7509587 (14 December 2026). SWMM 4.4H (Wayne Huber's 2004 code, SWMMEnablement/WCH_2004_SWMM44H) written down in Lean 4 piece by piece, with every piece run against the compiled Fortran. Companion to the SWMM 5.2.4 work in [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md). Raw file: [raw/notes/swmm4-lean-readme-2026-12-14.md](../../raw/notes/swmm4-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Opus 5.5) read the SWMM 4.4H Fortran, wrote the Lean definitions and proofs, the test decks, harnesses, instrumentation and patches, ran them, drew the figures and drafted the write-up. "Bob Dickinson chose the target. Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Core Lean 4.24.0, no Mathlib, exact rationals. The build line reads "123 theorems, no sorry"; axioms propext, Classical.choice, Quot.sound only.
- The Lean files cover RDII (`RDIIRES.FOR`, `RDIISHED.FOR`), Green-Ampt (`GAMP.FOR` label 210: ponded depth added twice to `F` and `FU`), Horton, snow plowing, Transport `DEPTH.FOR` (low-end quadratic missing a factor, negative depths), the EXTRAN tables (area and width tables disagree for egg and ellipses), XROUTE, YROUTE and ZROUTE, weirs, pumps, Runoff (`OVERLND.FOR`, `WSHED.FOR`, RUNOFF44's 56.928% recomputed), STATS, quality, STRT, storage, and stages 15 to 30.
- `lake build xcheck` runs the Lean functions on every update recorded by instrumented XROUTE, YROUTE, ZROUTE, the transverse weir, NHEAD, OVERLND, STRT and Transport conduit steps.
- Engine checks run to stage 39 and include Bob's 276 January 2003 decks (stage 19), ten made-up EXTRAN decks (stage 20), and stage 38's fix for finding 45 (the upstream area takes the balance at each ROUTE fallback). Finding numbers named in the table run to 79 (NEWTON's untaken last step, stage 39).
- Stage 21: TSTORG's guard makes water (`clip_makes`), the wet well is missing from the initial volume (`gap_is_start`). Stage 24: STRT divides the SI viscosity by 929.03 every step. Stage 25: the four-year leap rule agrees with the calendar from 1901 to 2099 and differs in 1900 and 2100.
- `build_linux.sh` adds one line to Huber's build script so the include files resolve on a case-sensitive file system.
- The running write-up is `SWMM4_Lean_Findings.docx`; `tools/complexity.js` scores the repository on the SWMM App Complexity Meter (HydroCouple = 100).

**Licence.** MIT. SWMM 4.4H is not copied; the checks patch and build it from WCH_2004_SWMM44H.

**Inside the file.** The build line's 123 theorems sits beside a file table to stage 30 and engine checks to stage 39 (Q155). The findings themselves are in the .docx, not in raw (Q153).

**Feeds:** [swmm4-lean](../entities/swmm4-lean.md), [SWMM 4.4H Workbench (app)](../entities/swmm44h-workbench.md), [Wayne Huber](../entities/wayne-huber.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
