---
title: SWMM5 RASPIPE
type: entity
updated: 2026-12-19
sources: [S196, S461, S462, S482, S483]
tags: [swmm5, swmm6, engine, dynamic-wave, finite-volume, hec-ras]
reviewed: 12/1/2026
changed_after_review: "2026-12-19 (S461 and S462 ingest): a paragraph headed Added 19 December 2026 (Lean proofs of the code, fixes merged, HEC-RAS 7.0.2 runs); 2026-12-19 (S482 and S483 ingest): a second paragraph headed Added 19 December 2026 (version 1.4.1 and the HEC-RAS 7.0.2 comparison); the last line of the first changed to point to it"
---
One of Bob's variants of [EPA SWMM 5](swmm-5.md): 5.2.4 with a semi-implicit finite-volume pipe solver written from HEC's public manuals, switched on by `FLOW_ROUTING RASPIPE`. Version 1.3; a page runs it beside EPA 5.2.4 and OpenSWMM 6.0.0-alpha.4 [S196](../sources/S196-swmm5-raspipe-summary.md).

**A caution about its source.** [S196](../sources/S196-swmm5-raspipe-summary.md) was written by Claude on 16 November 2026 from the page, with nothing rerun, and Bob has not yet read it (Q99). The page itself says Bob has not reviewed this build.

**What it is and is not.** One new file, `raspipe.c`, about 2,500 lines, that replaces dynamic wave's explicit link and node update with a semi-implicit solve over a mesh of pipe cells. Hydrology, controls, statistics and the .out format are EPA's. Without the option line it is EPA 5.2.4 byte for byte. The page states: "Not HEC-RAS. ... It contains no HEC-RAS code, and it has not been compared with a run of HEC-RAS." [S196](../sources/S196-swmm5-raspipe-summary.md)

**The options** [S196](../sources/S196-swmm5-raspipe-summary.md): diffusion wave or full shallow-water equations; cell length (100 by default) and at most 20 cells per conduit; implicit weighting theta from 0.5 to 1.0; a residence-time Courant target of 0.9, HEC's default; start-up stages and warm-up steps. A manhole is a real tank up to its MaxDepth.

**What the corpus sweep showed** (1,163 models that finished in both engines) [S196](../sources/S196-swmm5-raspipe-summary.md)

| | EPA 5.2.4 | RASPIPE |
|---|---|---|
| Median routing continuity error | 0.795 % | 0.005 % |
| Models past 1 % | 552 | 2 |
| Median run time, against EPA | (the reference) | 2.6 times |
| Models at the 60 s limit | 26 | 124 |

A smaller continuity error is not a better answer; see [Continuity is not validation](../concepts/continuity-is-not-validation.md).

**Beside SWMM6.** On 87 corpus models, SWMM6's modified dynamic wave had a median continuity error of 0.701 % against EPA's 0.941 %. On one deck it sent none of the 0.26 ac-ft out the outfall where EPA sent 0.24 [S196](../sources/S196-swmm5-raspipe-summary.md). See [OpenSWMM 6 solvers, measured](../concepts/openswmm6-solvers-measured.md).

**What it does not show.** No field data. Not run against HEC-RAS. Where the engines disagree in the corpus, nobody has sorted out which is right. Hot-start files carry no cell states. No person has reviewed the code [S196](../sources/S196-swmm5-raspipe-summary.md).

**Related.** [Dynamic wave routing](../concepts/dynamic-wave-routing.md), [Wrap, translate or extend](../concepts/wrap-translate-or-extend.md).

**Added 19 December 2026: proofs of the code, and real HEC-RAS runs.** [swmm5-raspipe-lean](swmm5-raspipe-lean.md) proves properties of `raspipe.c` (engine 1.3) in 174 theorems and lemmas and ties four of its functions to the compiled C [S461](../sources/S461-swmm5-raspipe-lean-readme.md). It found three faults [S461](../sources/S461-swmm5-raspipe-lean-readme.md):
- F1: SWMM's continuity line for a RASPIPE run is a booking term, not the solver's error. It is not changed.
- F2: lost pressure storage at ponding manholes. Fixed.
- F3: a report line that counted thrown-away solves. Fixed.

Bob merged the F2 and F3 fixes on 15 December 2026; the release is app 1.4.1 with engine 1.3.1 [S461](../sources/S461-swmm5-raspipe-lean-readme.md). That README also says `raspipe.c` was written by Claude in November 2026 [S461](../sources/S461-swmm5-raspipe-lean-readme.md). Since S196, Bob has run HEC-RAS 7.0.2 on HEC's EXTRAN examples 1, 2, 4 and 5, and the runs are kept in this repository [S462](../sources/S462-hecras1d-lean-readme.md). The comparison itself is in the 1.4.1 summary; see below (Q154, now settled).

**Added 19 December 2026: version 1.4.1, and how it compares with HEC-RAS 7.0.2.** The app is now 1.4.1 with engine 1.3.1 [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md). Its summary and the repository README replace S196 as the current description [S482](../sources/S482-swmm5-raspipe-readme.md).

The README now says its results "have been compared with HEC-RAS 7.0.2 runs of four of HEC's EXTRAN examples, and they differ" [S482](../sources/S482-swmm5-raspipe-readme.md). Mean head difference from HEC-RAS 7.0.2, rim matched [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md):

| Plan | RASPIPE | RASPIPE, 12.566 ft² above the crown | EPA 5.2.4 dynamic wave |
|---|---|---|---|
| EXTRAN 1 | 0.192 ft | 0.111 ft | 0.382 ft |
| EXTRAN 2 | 0.187 ft | 0.113 ft | 0.374 ft |
| EXTRAN 4, weir | 0.157 ft | 0.157 ft | 0.327 ft |
| EXTRAN 5, orifice | 0.710 ft | 0.721 ft | 0.894 ft |

Every plan misses the pass band set beforehand (90 % of nodes and pipes within 0.1 ft and 2 % of peak at 90 % of instants). EXTRAN 5's 0.7 ft is open and not traced (RP-19) [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md). The storage value, 12.566 ft², was set on EXTRAN 1 from RAS's own results and not retuned for the other plans [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md). Two runs of HEC-RAS 7.0.2 on Bob's machine matched each other to the last bit in all 1,075 result datasets [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md). No field data [S483](../sources/S483-swmm5-raspipe-app-md-v1-4-1.md).
