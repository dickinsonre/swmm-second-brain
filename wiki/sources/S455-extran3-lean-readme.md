---
title: "S455: extran3-lean, EXTRAN III (1981) in Lean 4 with the compiled program beside it (README, v0.9.1, commit 68087b4)"
type: source
raw: raw/notes/extran3-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, extran, swmm-history, surcharge, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/extran3-lean, stages 1 to 9, v0.9.1, commit 68087b4 (14 December 2026). Lean 4 proofs about EXTRAN III, the Extended Transport block of SWMM Version III (Camp Dresser & McKee, 1981), with the compiled program run beside them and EPA SWMM 5.2.4 as an outside reference. The Fortran is the 1981 printed listing as transcribed by the [EXTRAN III Workbench](../entities/extran-iii-workbench.md) project. Raw file: [raw/notes/extran3-lean-readme-2026-12-14.md](../../raw/notes/extran3-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section: done with Claude in a session on 13 December 2026 at Bob's direction. Claude read the listing, wrote the Lean and every proof, the Fortran harnesses, counters, two trial engines, three test decks, the scripts and the text, built EPA SWMM 5.2.4 with one changed line and ran everything. "Whether each Lean function says what the Fortran lines say rests on reading the two side by side. Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 173 theorems in 17 files and 49 worked examples; core Lean 4.24.0, no Mathlib, no `sorry`, no `native_decide`; the 166 public theorems use only propext, Classical.choice and Quot.sound. The file table sums to 173 (our count).
- Engine side: gfortran 13.3.0 with the reconstruction's flags. `engine/compare.py`: 51 Lean values beside harness output, 0 differ, largest relative difference 5e-6. `tools/tables.py` checks the 390 table values.
- The Lean confirms eight of the ten defects the EXTRAN III Workbench fixes.
- **X3-10 (High).** TRANSX 258 and 288 replace a reversing flow of any size by 0.001 cfs. In SWMM 4 deck EXAM57 they act 406 times, on flows up to 1,174 cfs; head-of-system depth reaches 43.48 ft where a hand estimate gives 6.1 to 8.9 ft; without them 9.22 ft; EPA SWMM 5.2.4 gives 6.75 ft. Bugs fixed, removing the two lines moves 32 of 164 decks toward SWMM 5 and 10 away (largest 2.35 ft).
- **X3-19 (High).** The surcharge iteration moves each junction by its own imbalance alone (TRANSX 330). EXAM59, junction 10001, bugs fixed, SURTOL 0.05: ITMAX 8 gives 52.14 ft (hand steady depth 52.13), 30 gives 67.62, 100 gives 98.05. SWMM 5.2.4 uses the same algorithm (dynwave.c 719-735): MAX_TRIALS 8, 30, 100 give 52.44, 70.20, 100.77 ft. Over 164 SWMM 5 models, 8 to 100 trials moves some peak by a foot or more in 39 (31 up).
- A trial 12.566 ft² manhole at surcharged junctions gives EXAM59 52.03 to 52.14 ft at every DELT and ITMAX tried. The same change in 5.2.4 plus counting the manhole water (`swmm524_manhole.patch`): over 3,125 corpus models none that runs fails; 318 change a peak by a foot (292 lower, 26 higher); continuity better in 121, worse in 79. "A release would need the manhole as its own option, not MIN_SURFAREA."
- X3-3 (Medium): signed imbalances in the surcharge test; Example 6, cycle 566, passes at 0.000 cfs with one junction out by 98.65 cfs. X3-4 (Medium): half to three quarters of the water the report says was made is conduit volume moved by surcharged heads. X3-1 (Low): a submerged weir's factor is 0.1, not 0, at equal levels, 4.677 cfs with no head across it. X3-2 (Low): the off-line pump's wet well is stepped on every surcharge iteration, 600 ft³ where 300 is right; no deck changes. X3-17 (Low): no floor on the surcharge tolerance.
- Stage 3, 164 SWMM 4 decks against SWMM 5.2.4, mean largest peak-depth difference: as printed 8.78 ft, bugs fixed 3.56, as printed without the rule 7.80, bugs fixed without the rule 2.72. A correction to v0.2.0: EXAM68 is not the case against removing the rule.

**Limits it states.** Nothing formal ties the Lean to the Fortran; exact rationals, not single precision; several routines not covered; SWMM 5 is a different program run on a translation of each deck; X3-19's Lean model is linear with no inertia.

**Feeds:** [extran3-lean](../entities/extran3-lean.md), [EXTRAN III Workbench (app)](../entities/extran-iii-workbench.md), [EXTRAN](../entities/extran.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
