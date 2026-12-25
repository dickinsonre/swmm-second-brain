---
title: "extran3-lean (EXTRAN III of 1981 in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S455]
tags: [lean, formal-proofs, extran, swmm-history, surcharge, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/extran3-lean proves properties of EXTRAN III, the Extended Transport block of SWMM Version III (Camp Dresser & McKee, 1981), from the printed listing as the [EXTRAN III Workbench (app)](extran-iii-workbench.md) transcribed it, and runs the compiled program beside the Lean [S455](../sources/S455-extran3-lean-readme.md). Version 0.9.1, stages 1 to 9, 14 December 2026: 173 theorems, 49 worked examples [S455](../sources/S455-extran3-lean-readme.md). The README says Claude did the work on 13 December 2026 at Bob's direction [S455](../sources/S455-extran3-lean-readme.md). An AI-written text; nothing in it was rerun for this wiki.

**Ties to the program.** 51 Lean values beside the gfortran harness, 0 different, largest relative difference 5e-6; 390 table values checked against `blkdat.f` [S455](../sources/S455-extran3-lean-readme.md). The Lean confirms eight of the ten defects the Workbench fixes [S455](../sources/S455-extran3-lean-readme.md).

**The two High findings** [S455](../sources/S455-extran3-lean-readme.md)
- X3-10: the reversal rule (TRANSX 258, 288) replaces a reversing flow of any size by 0.001 cfs. On EXAM57 the head of the system reaches 43.48 ft with it, 9.22 ft without it, and 6.75 ft in EPA SWMM 5.2.4.
- X3-19: the surcharge iteration moves each junction by its own imbalance, so the answer depends on where the pass limit stops it. EXAM59 gives 52.14, 67.62 and 98.05 ft at ITMAX 8, 30 and 100; SWMM 5.2.4 does the same at MAX_TRIALS 8, 30 and 100 (52.44, 70.20, 100.77 ft), from the same algorithm in `dynwave.c`.

**A trial cure.** A 12.566 ft² manhole at surcharged junctions settles EXAM59 at 52.03 to 52.14 ft in EXTRAN III, and at 52.11 to 52.13 ft in 5.2.4 with the manhole water counted. Over 3,125 corpus models it fails none and moves 318 peaks by a foot or more [S455](../sources/S455-extran3-lean-readme.md). The README says a release "would need the manhole as its own option, not MIN_SURFAREA" [S455](../sources/S455-extran3-lean-readme.md). See [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md).

**Against SWMM 5.2.4.** Over 164 SWMM 4 decks, the mean largest peak-depth difference falls from 8.78 ft as printed to 3.56 ft with the bugs fixed and 2.72 ft without the reversal rule [S455](../sources/S455-extran3-lean-readme.md). The README warns that a difference from SWMM 5 is not by itself an error in either [S455](../sources/S455-extran3-lean-readme.md).

See [EXTRAN](extran.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
