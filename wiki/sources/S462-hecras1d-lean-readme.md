---
title: "S462: hecras1d-lean, the HEC-RAS 1D pipe network method in Lean 4 (README, commit 6216595)"
type: source
raw: raw/notes/hecras1d-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, hec-ras, pipe-networks, surcharge, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/hecras1d-lean at commit 6216595 (14 December 2026). Lean 4 proofs about the HEC-RAS 1D pipe network solution as HEC publishes it: the semi-implicit finite-volume method with cell volume tables split into rising and falling parts, used by HEC-RAS 6.6 and 7.0. "Not SWMM5 RASPIPE ... and not HEC's code, which is closed." Raw file: [raw/notes/hecras1d-lean-readme-2026-12-14.md](../../raw/notes/hecras1d-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section: built with Claude in December 2026 at Bob's direction; Bob asked for a Lean proof of the HEC-RAS 1D solution rather than of his SWMM5 version, "and ... ran HEC-RAS 7.0.2 on HEC's EXTRAN examples". Claude read HEC's manual pages, chose the theorems, wrote the Lean, the Python cross-check and the figure. "The papers were not read directly, and no person has yet checked the correspondence. None of the findings has been raised with HEC." Nothing was rerun for this wiki.

**Sources it names.** The HEC-RAS Hydraulic Reference Manual page on modeling pipe networks; the HEC-RAS 7.0 User's Manual page on pipe network simulations (diffusion wave the default; adaptive step with a residence-time Courant target of 0.9); Casulli and Stelling (2013); Casulli and Zanolli (2012); HEC-RAS 7.0.2 runs of HEC's EXTRAN examples 1, 2, 4 and 5 kept in swmm5-raspipe (`hecras/runC`).

**Claims worth keeping** (copied from the file)
- 10 files, 128 theorems and lemmas, about 1,700 lines; 49 main theorems audited.
- Nine stages: the volume split T = T1 − T2 and V = V1 − V2; monotone volume from nonnegative plan area; nested Newton for one cell stays in its bracket; conservation over a network (Tellegen's identity); levels unique wherever flowing faces reach a stage boundary or a wet free-surface cell; storage above the crown; lake at rest and no new maximum or minimum; implicit friction `Q/(1 + c)` never reverses or grows a flow, explicit `Q(1 − c)` reverses at c > 1; the residence-time Courant step.
- **F1.** Plain Newton cycles for ever on every closed cell table when a dry cell starts to fill and the face coefficient is small. On the 232 cells of RAS's EXTRAN 1 geometry, plain Newton failed in 4,409 of 12,528 cases; nested Newton solved all 12,528 in at most 5 outer and 5 inner steps. "This is not a defect in HEC-RAS: it is the reason for the extra iteration loop."
- **F2.** With tables flat above the crown, a sealed run of full cells has no unique pressure; any storage P > 0 above the crown removes it.
- **F3.** HEC-RAS 7.0.2 stores water above full crowns. On EXTRAN 1's upper subsystem the mass balance exceeds the volume RAS's own tables hold by 10,864 ft³ (307.6 m³) at minute 133, with 864.2 ft of summed head above the crowns: 12.57 ft² per full cell per ft of head (least squares 12.30 ft²). EXTRAN 2 gives 10,713 ft³, 12.39 and 12.11 ft². "The value is close to 4π ft² (12.566 ft²), SWMM's default minimum surface area, but nothing here shows that is how RAS sets it."
- Every RAS table in the four plans meets the hypotheses of stages 1 to 3: 0 unsorted, 0 with falling volume, 0 tangent violations.

**Arithmetic checked.** 10,864 / 864.2 = 12.57 (our check); within F1, 4,407 failures inside the condition plus two outside make 4,409 (our check).

**Limits it states.** Closed source; proofs about the published method, not HEC's code. Classic 1D river solver, 2D, culverts and inlets not covered. Rationals, not doubles. Existence assumed. F3 is one subsystem in two plans from 1-minute output.

**Feeds:** [hecras1d-lean](../entities/hecras1d-lean.md), [HEC-RAS](../entities/hec-ras.md), [SWMM5 RASPIPE](../entities/swmm5-raspipe.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
