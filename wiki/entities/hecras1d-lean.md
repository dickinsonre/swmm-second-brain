---
title: "hecras1d-lean (the HEC-RAS 1D pipe network method in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S462]
tags: [lean, formal-proofs, hec-ras, pipe-networks, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/hecras1d-lean proves properties of the HEC-RAS 1D pipe network solution as HEC publishes it, the semi-implicit finite-volume method with split cell volume tables used by [HEC-RAS](hec-ras.md) 6.6 and 7.0: 128 theorems and lemmas in nine stages, 14 December 2026 [S462](../sources/S462-hecras1d-lean-readme.md). HEC's code is closed, so the proofs are about the method in HEC's manuals and the papers they cite, not about HEC's program [S462](../sources/S462-hecras1d-lean-readme.md). The README says Claude read the manual pages but not the papers, and no person has checked the correspondence [S462](../sources/S462-hecras1d-lean-readme.md).

**Real HEC-RAS output.** Bob ran HEC-RAS 7.0.2 on HEC's EXTRAN examples 1, 2, 4 and 5; the runs are kept in [SWMM5 RASPIPE](swmm5-raspipe.md)'s repository, and a script tests the theorems' hypotheses on RAS's own cell tables [S462](../sources/S462-hecras1d-lean-readme.md). Every table in the four plans meets them [S462](../sources/S462-hecras1d-lean-readme.md).

**Findings** [S462](../sources/S462-hecras1d-lean-readme.md)
- F1: plain Newton cycles for ever on a closed cell table when a dry cell starts to fill and the face coefficient is small. On RAS's EXTRAN 1 cells it failed in 4,409 of 12,528 cases; nested Newton solved all of them. The README calls this the reason for HEC's extra loop, not a defect.
- F2: with tables flat above the crown, a sealed run of full cells has no unique pressure. Any storage above the crown removes the problem.
- F3: HEC-RAS 7.0.2 keeps such storage. Its mass balance exceeds what its own tables hold by 12.57 ft² per full cell per ft of head on EXTRAN 1, and 12.39 ft² on EXTRAN 2. The README notes the closeness to 4π ft² (12.566), SWMM's default minimum surface area, and says nothing shows RAS sets it that way.

None of the findings has been raised with HEC [S462](../sources/S462-hecras1d-lean-readme.md).

See [swmm5-raspipe-lean](swmm5-raspipe-lean.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
