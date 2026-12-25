---
title: "swmm1-lean (SWMM 1 of 1971 in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S454]
tags: [lean, formal-proofs, swmm1, swmm-history, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm1-lean states theorems about EPA SWMM Version 1 (October 1971, the Volume IV program listing) in Lean 4: 476 theorems in thirty-five files, all compiling under Lean 4.24.0 on 14 December 2026, with no `sorry` and only the three standard axioms [S454](../sources/S454-swmm1-lean-readme.md). Its README says Claude did the work on 12 and 13 December 2026 at Bob's direction, from the engine source, the listing and the book he supplied [S454](../sources/S454-swmm1-lean-readme.md). An AI-written text; nothing in it was rerun for this wiki.

**What it covers.** All four blocks of [SWMM 1 (1971)](swmm-1.md): Runoff (stages 1 to 9), Transport, Storage and Receiving Water, then stages 32 to 35 on the whole program [S454](../sources/S454-swmm1-lean-readme.md). Each definition transcribes the cards, with the card in a comment, in the house style of [swmm5-xsect-lean](swmm5-xsect-lean.md) [S454](../sources/S454-swmm1-lean-readme.md).

**How it ties to the program.** Three legs beside the Lean kernel [S454](../sources/S454-swmm1-lean-readme.md):
- every statement restated for Z3, sympy or exact evaluation;
- 614 Fortran cards compared with the C, and all 402 DO loops of the 65-unit archive censused, one-trip against zero-trip;
- engine experiments on the C of the [SWMM 1 Engine (app)](swmm-1-engine-app.md). Stage 32 builds all 67 C files unchanged on a stand-in FORTRAN runtime and runs ten decks against the 1971 tables.

**One finding stated in the README.** Two gutters draining to each other stop the Runoff C engine on a memory fault [S454](../sources/S454-swmm1-lean-readme.md). The rest are in `FINDINGS.md`, which is not in raw/; the README names findings 86 and 87, a numbering apart from the register's F-0015 to F-0028 in [SWMM 1 listing faults](../concepts/swmm1-listing-faults.md) (Q153).

**Limits it states.** Rationals stand in for IBM 360 reals and C floats; Newton convergence is measured, not proved [S454](../sources/S454-swmm1-lean-readme.md).

See [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
