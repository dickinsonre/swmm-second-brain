---
title: "swmm4-lean (SWMM 4.4H in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S456]
tags: [lean, formal-proofs, swmm4, swmm-history, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/Swmm4-lean writes SWMM 4.4H, [Wayne Huber](wayne-huber.md)'s 2004 code (SWMMEnablement/WCH_2004_SWMM44H), in Lean 4 piece by piece and runs every piece against the compiled Fortran [S456](../sources/S456-swmm4-lean-readme.md). The README says Claude (Opus 5.5) did the work and Bob chose the target [S456](../sources/S456-swmm4-lean-readme.md). An AI-written text; nothing in it was rerun for this wiki.

**Size.** The build line says 123 theorems, no `sorry`; the file table runs to stage 30 and the engine checks to stage 39 (Q155) [S456](../sources/S456-swmm4-lean-readme.md).

**What it reaches.** Runoff, Transport, EXTRAN (XROUTE, YROUTE, ZROUTE, weirs, pumps, tides, bridges), Storage/Treatment, Rain, Temp, Combine and Statistics [S456](../sources/S456-swmm4-lean-readme.md). A checker (`lake build xcheck`) replays every update recorded by instrumented engine routines through the Lean functions [S456](../sources/S456-swmm4-lean-readme.md).

**Examples of what it records** [S456](../sources/S456-swmm4-lean-readme.md)
- Green-Ampt (`GAMP.FOR` label 210) adds the ponded depth twice.
- Transport `DEPTH.FOR`'s low-end quadratic is missing a factor and can give negative depths.
- TSTORG's guard makes water.
- STRT divides the SI viscosity by 929.03 every step.
- The four-year leap rule matches the calendar from 1901 to 2099.

**Model sets it runs.** Bob's 276 January 2003 decks, ten made-up EXTRAN decks, and the nine shipped examples with every adopted patch [S456](../sources/S456-swmm4-lean-readme.md).

The findings, numbered to at least 79, are in `SWMM4_Lean_Findings.docx`, which is not in raw/ (Q153). See [SWMM 4.4H Workbench (app)](swmm44h-workbench.md), [swmm5-transport-lean](swmm5-transport-lean.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
