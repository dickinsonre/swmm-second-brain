---
title: "swmm6-lean (OpenSWMM 6 in Lean 4)"
type: entity
updated: 2026-12-23
sources: [S464, S476, S486, S491]
tags: [lean, formal-proofs, swmm6, surcharge, continuity, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/Swmm6-lean proves properties of OpenSWMM 6.0.0-alpha.4 (`swmm6_rel` at `ec9f139f`, 9 December 2026) in Lean 4: 172 theorems on its dynamic wave options, its cross-section tables and the SWMM5 findings that carry into it [S464](../sources/S464-swmm6-lean-readme.md). The README says Claude (Opus 5.5) did the work after Bob asked for SWMM6 proofs like the SWMM5 ones, "and to keep going" [S464](../sources/S464-swmm6-lean-readme.md).

**Tied to the engine.** Each transcription names its C++ lines. The two node updates were run on 128,122 recorded engine calls, largest difference 5.3e-15 ft [S464](../sources/S464-swmm6-lean-readme.md).

**Findings and where they stand at `598b907f` (15 December 2026)** [S464](../sources/S464-swmm6-lean-readme.md)
- Fixed upstream: S6-3 (a conduit started above its crown; the README thanks Caleb Buahin and the OpenSWMM team for fixing it on 11 December), S6-7 (virtual junctions under SEMI_IMPLICIT; issue #268 cites this repository), S6-1 for variable steps.
- Mostly fixed: S6-11, the SLOT hot start.
- Open: S6-10, S6-12/13 and S6-9.
  - S6-10: under SLOT a junction above its crown rises on the MIN_SURFAREA floor but only the slot books the water. Small_Pump_FM loses 45.854 % in SWMM6 and 44.091 % in 5.2.4. A Newton-step candidate brings the three force mains to 0.305 %, 0.383 % and −1.452 %.
  - S6-12/13: the dynamic slot's end credit.
  - S6-9: an unwritable hot-start path.

**Since then: S6-10 and the other open ones are changed upstream (23 December 2026).** The list above stops at 598b907f. Later commits on `swmm6_rel` name S6-7, S6-9, S6-10, S6-11, S6-12, S6-13 and S6-17 and credit Bob [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- S6-10: Small_Pump_FM goes from 45.854 to 0.000 % under SLOT with EXPLICIT node continuity [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). The project left out the under-relaxation the proposed patch had [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- A side effect, then a second fix: extran3-rtc failed to converge in 47.57 % of steps after the first change and 0.69 % after the joint solve of 21 December [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- The project's numbers; nothing was rerun here.

**On the corpus.** 397 dynamic wave decks run five ways, 259 with a result every way: median routing continuity 0.143 % in 5.2.4 and 0.130 % in SWMM6; SWMM6 within 0.05 points of 5.2.4 on 228 [S464](../sources/S464-swmm6-lean-readme.md).

**A SWMM5 finding removed.** OpenSWMM 6's rebuilt egg table (27 November 2026) removes finding 1 of [swmm5-xsect-lean](swmm5-xsect-lean.md), proved both ways (`egg6_fixed`, `egg524_fails`) [S464](../sources/S464-swmm6-lean-readme.md). A check of 17 December reads the same lookup code in OpenSWMM 6 and calls finding 1 carried [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md). Both hold: the code is carried, and the rebuilt tables no longer trigger it [S491](../sources/S491-swmm6-lean-findings-document.md).

**The findings document (15 December 2026)** [S491](../sources/S491-swmm6-lean-findings-document.md). It runs each SWMM5 finding's own deck on both engines at ec9f139f: 24 of the 30 that apply carry over, before the upstream changes above. Findings 1, 5 and 21 are fixed. Finding 19 is fixed only under SEMI_IMPLICIT, which also switches the orifice, weir and outlet laws. S6-1's variable-step fix came from William Katzenmeyer; see [floodproofs](floodproofs.md).

See [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
