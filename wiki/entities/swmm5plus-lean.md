---
title: "Swmm5Plus Lean (SWMM5+ kernels checked in Lean 4)"
type: entity
updated: 2026-12-12
sources: [S449, S82]
tags: [lean, formal-proofs, swmm5plus, verification, repositories, findings]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5plus-lean checks the time-step kernels of [SWMM5+](swmm5plus.md) in Lean 4: 206 theorems at commit c37ac7c (12 December 2026), after ten stages from 9 to 12 December [S449](../sources/S449-swmm5plus-lean-readme.md). The README describes the work as Claude's (Opus 5.5) at Bob's request, including building SWMM5+ with gfortran; it says the readings of the Fortran "can be wrong in the usual ways" [S449](../sources/S449-swmm5plus-lean-readme.md). An AI-written text; nothing in it was rerun for this wiki.

**What it is built on.** SWMM5+ at CIMM-ORG/SWMM5plus-1 commit afd44de (2024-11-25, public-domain Beta). Lean 4.24.0, core only, the same toolchain as [swmm5-xsect-lean](swmm5-xsect-lean.md); axioms `propext`, `Classical.choice`, `Quot.sound` [S449](../sources/S449-swmm5plus-lean-readme.md). Each kernel is a few Fortran lines transcribed with its file and line; the theorems hold for every rational input [S449](../sources/S449-swmm5plus-lean-readme.md).

**Stages** [S449](../sources/S449-swmm5plus-lean-readme.md)

| Stage | Covers | New findings |
|---|---|---|
| 1, 2 | face interpolation, conservation, friction, slot, face limiter, junction head step, whole-step budget | 1, 2 |
| 3 | weir and orifice derivatives, drying fix, V-shape filters | 3 to 7 |
| 4 | junction signs, outlets, jumps, transect lookup | 8, 9 |
| 5 | gfortran build, full runs of SWMM5+'s own test models | 10, 11 |
| 6 | cross-section geometry | 12 to 14 |
| 7 | boundary conditions, time-step control | 15 to 20 |
| 8 | storage units, irregular channels | 21, 22 |
| 9, 10 | air entrapment, initial conditions, culverts, pumps | none |

**What it confirms.** SWMM5+'s own whole-step continuity check is exactly zero in exact arithmetic. The default `LocalVolumeFactor` 0.49 is just under 1/2, the largest value that can never give a negative volume. Implicit friction never reverses flow. The CFL controller never exceeds `CFL_hi`. Its culvert coefficient table matches EPA SWMM 5.1.13's 57 rows exactly [S449](../sources/S449-swmm5plus-lean-readme.md).

**What it found.** Twenty-two code defects, fifteen seen in full gfortran runs, listed on [S449](../sources/S449-swmm5plus-lean-readme.md). Among them: a partly open weir's crest climbs every call until the weir shuts (3); an inflow with a pattern stops the run at its first table re-fetch with a message blaming excessive head (15); irregular channels take their hydraulic radius from the top-width table, 2.8 times too large at an eighth of full depth (22) [S449](../sources/S449-swmm5plus-lean-readme.md).

**Agrees with another page.** Finding 19, the first dry-weather pattern ignored and weekends multiplying the hourly factor, is S-1 and S-2 of the [Mirab Test Bench](mirab-test-bench.md), where S-1 was confirmed by experiment and S-2 found by reading [S82](../sources/S82-mirab-test-bench-summary.md); S449 runs both in SWMM5+ [S449](../sources/S449-swmm5plus-lean-readme.md).

**Limits it states.** No floating point; full runs are gfortran single image, not Intel `ifx` on several images; findings 1, 2, 6, 7 and 8 rest on Lean plus copied lines; kernels only [S449](../sources/S449-swmm5plus-lean-readme.md).

**Not yet ingested.** The repository's findings document (SWMM5plus-Lean-Findings.docx, about 8,300 words) is in raw/notes as text and queued.

See [SwmmDynwave](swmmdynwave-lean.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
