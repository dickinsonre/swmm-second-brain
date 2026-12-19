---
title: "Other schemes inside SWMM 5's dynamic wave"
type: concept
updated: 2026-12-19
sources: [S196, S210, S313, S377, S459]
tags: [hydraulics, swmm5, routing]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split): made from Dynamic wave routing, text moved word for word. New: the opening sentence. Its paragraphs are halves of three on the old page: the RASPIPE bullet of 17 November, the Implicit Box half of the other 17 November paragraph (without its opening, Two apps test the iteration, and with Claude wrote its summary from the page (Q108) for the shared closing sentence), and the Flow Solver Forge sentence of 18 November without its opening sentence. The 19 November paragraph moved whole. Everything else is as Bob read it.; 2026-12-19 (S459 ingest): a paragraph headed Added 19 December 2026 (DIFFWAVE)"
---
Schemes other than SWMM 5's link-node iteration, run inside the same engine or set beside it. Part of [Dynamic wave routing](dynamic-wave-routing.md).

**Added 17 November 2026.** A replacement for the explicit update: [SWMM5 RASPIPE](../entities/swmm5-raspipe.md) solves the pipes semi-implicitly over a mesh of cells, from HEC's public manuals, behind `FLOW_ROUTING RASPIPE` [S196](../sources/S196-swmm5-raspipe-summary.md).

**Added 17 November 2026.** [SWMM5 Implicit Box Solver Test Bench (app)](../entities/swmm5-implicit-box-bench.md) puts an implicit Preissmann box scheme into the same engine: on 16 small models its conduit peaks fall within 5.5 % of stock at 16 times the cost [S210](../sources/S210-swmm5-implicit-box-bench-summary.md). Claude wrote its summary from the page (Q108).

**Added 18 November 2026.** A JavaScript port of SWMM's method matches native EPA SWMM 5.2.4 on a surcharging storm (39.370 against 39.366 cfs, Nash-Sutcliffe 1.00000), yet on Stoker's dam break it misses the front by 27.0% [S313](../sources/S313-flow-solver-forge-summary.md).

**Added 19 November 2026.** [swmm524-fvlink](../entities/swmm524-fvlink.md) runs an explicit finite-volume scheme on chosen conduits inside SWMM 5.2.4's dynamic wave. The FV links are subcycled inside every Picard iteration from the saved start-of-step state, their end faces see the node heads, and the volume crossing each face is booked into node continuity exactly, except at a node surcharged under EXTRAN [S377](../sources/S377-fv-link-lab-app-md.md). FV links take no part in dynamic wave's Courant step. With the 10-ft trunk pipe of a 400-pipe tree made FV, the run took 0.19x stock wall time, with every conduit peak within 0.53 % and every node peak within 0.80 % of stock [S377](../sources/S377-fv-link-lab-app-md.md). The source's warning: an FV link fed from a still pool can run water uphill (FVL-15, open) [S377](../sources/S377-fv-link-lab-app-md.md).

**Added 19 December 2026: DIFFWAVE.** [swmm5-diffwave](../entities/swmm5-diffwave.md) adds `FLOW_ROUTING DIFFWAVE` to 5.2.4 [S459](../sources/S459-swmm5-diffwave-readme.md). It runs dynamic wave's own solver with the inertial damping factor forced to 0 and `rho` set to 1. Its README reports no run [S459](../sources/S459-swmm5-diffwave-readme.md).
