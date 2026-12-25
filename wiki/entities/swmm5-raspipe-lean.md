---
title: "swmm5-raspipe-lean (the RASPIPE solver in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S461]
tags: [lean, formal-proofs, raspipe, continuity, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5-raspipe-lean models the C functions of [SWMM5 RASPIPE](swmm5-raspipe.md)'s semi-implicit pipe solver (engine 1.3, `raspipe.c`) loop by loop in Lean 4: 174 theorems and lemmas in ten stages, 15 December 2026 [S461](../sources/S461-swmm5-raspipe-lean-readme.md). Its companion [hecras1d-lean](hecras1d-lean.md) proves the method as HEC publishes it; this one proves the code [S461](../sources/S461-swmm5-raspipe-lean-readme.md).

**One author on both sides.** The README says Claude wrote `raspipe.c` in November 2026 and the proofs in December, "so code and proofs share an author; the mechanical checks are what keeps that from being self-grading" [S461](../sources/S461-swmm5-raspipe-lean-readme.md).

**What it proves.** The assembled matrix is a Z-matrix whose columns each sum to at least their plan area, so every pivot is at least that bound. A comparison principle makes cell volumes unique, and an outer nested-Newton iterate never holds more water than the solution. The solver's own volume ledger is exact [S461](../sources/S461-swmm5-raspipe-lean-readme.md).

**Tied to the compiled C.** Four functions were extracted unchanged and run against the Lean models on 39,643 values with no disagreement; four planted one-line faults were each caught [S461](../sources/S461-swmm5-raspipe-lean-readme.md).

**Findings** [S461](../sources/S461-swmm5-raspipe-lean-readme.md)

| # | What | Status |
|---|---|---|
| F1 | SWMM's continuity line for a RASPIPE run is a booking term: SWMM books flows as instants, RASPIPE hands over means. Proved, and matched on 39 decks to 9.8e-7 ft³ | not changed; RP-22 |
| F2 | A manhole that can pond lost its pressure storage above its last table point: 1000 ft² where 1012.566 ft² was meant | fixed, #3, merged 15 December 2026; RP-20 |
| F3 | "Largest volume residual" counted thrown-away solves: 3,794 ft³ reported on a run whose ledger closed to 1.3e-6 ft³ | fixed, #4, merged 15 December 2026; RP-21 |

The release with both fixes is app 1.4.1 with engine 1.3.1 [S461](../sources/S461-swmm5-raspipe-lean-readme.md). F1 is a case of [Continuity is not validation](../concepts/continuity-is-not-validation.md) in the other direction: the printed error is not the solver's.

See [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
