---
title: "S461: swmm5-raspipe-lean, the RASPIPE solver's C checked in Lean 4 (README, commit f2bc50d)"
type: source
raw: raw/notes/swmm5-raspipe-lean-readme-2026-12-15.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [lean, formal-proofs, raspipe, hec-ras, continuity, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-raspipe-lean at commit f2bc50d (15 December 2026). Lean 4 proofs about the code of [SWMM5 RASPIPE](../entities/swmm5-raspipe.md) (engine 1.3, build `239a0d3a930f`): the semi-implicit pipe solver in `src/solver/raspipe.c`. The companion [hecras1d-lean](../entities/hecras1d-lean.md) proves the method as HEC publishes it; this one models the C functions loop by loop and checks the models against the compiled C. Raw file: [raw/notes/swmm5-raspipe-lean-readme-2026-12-15.md](../../raw/notes/swmm5-raspipe-lean-readme-2026-12-15.md).

**How it was written.** Its AI-use section: built with Claude in December 2026 at Bob's request, after the proof of HEC's published method. Claude chose the functions and theorems, wrote the Lean, the C harness, the cross-checks and the text, found the three findings and wrote the fixes for F2 and F3. "`raspipe.c` itself was also written by Claude (November 2026), so code and proofs share an author; the mechanical checks are what keeps that from being self-grading." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 12 files, 174 theorems and lemmas, about 2,700 lines; core Lean, no Mathlib; 60 main theorems audited for the three standard axioms; GitHub Actions rebuilds every stage.
- Ten stages: the table split and lookup; the face law; the assembled matrix is a Z-matrix with every column summing to at least its plan area; every pivot is at least the column bound (`SEALAREA = 1e-6 ft²` for nested Newton); a comparison principle, so cell volumes are unique and an outer nested-Newton iterate never holds more water than the solution; the solver's ledger is exact; the sub-step loop ends; the backtrack stays within the old velocities.
- **F1.** SWMM's flow routing continuity error for a RASPIPE run is a booking term, not the solver's error: `routing_execute` books each step's flows half at its start and half at its end (`routing.c` 220, 264), while RASPIPE hands over means over the step. The identity holds on all 39 RASPIPE decks to 9.8e-7 ft³. On `tests/v/w1.inp`, steady 5 cfs, SWMM books 12.5 ft³ that never moved and prints 0.033%; the solver's ledger closes to 6.0e-5 ft³. Not changed; RP-22.
- **F2.** A manhole that can pond stopped counting `RASPIPE_PRESSURE_AREA` storage above its last table point (lines 1366-1371): 1000 ft² above the rim where 1012.566 ft² was meant, at all 8 manholes of EXTRAN 1 with ponding. Fixed (#3, merged); 58 of 63 decks unchanged byte for byte, the other 5 differ in flooding rate by under 1e-6 cfs. RP-20.
- **F3.** "Largest volume residual" counted thrown-away solves: `tests/v/f2.inp` reported 3,794 ft³ with no step unsolved and a ledger of 1.3e-6 ft³; fixed (#4, merged), it now reads 3.400e-07 ft³ with the worst unconverged solve on its own line. RP-21.
- Bob merged the F2 and F3 fixes on 15 December 2026; the release that carries them is app 1.4.1 with engine 1.3.1 (#5).
- Cross-check: four functions extracted from `raspipe.c` unchanged and run against the Lean models on 39,643 values, 0 disagreements; four deliberate one-line mutations are each caught.

**Limits it states.** Four functions are tied to the compiled C; the others are modelled by hand. Rationals, not doubles. Convergence and existence are not proved. Theorems describe the build before the fixes. "The choice of what to model, and the reading of the code behind each model, have not been checked by a person."

**Feeds:** [swmm5-raspipe-lean](../entities/swmm5-raspipe-lean.md), [SWMM5 RASPIPE](../entities/swmm5-raspipe.md), [hecras1d-lean](../entities/hecras1d-lean.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
