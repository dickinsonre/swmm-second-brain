---
title: "swmm5-diffwave (FLOW_ROUTING DIFFWAVE in SWMM 5.2.4)"
type: entity
updated: 2026-12-19
sources: [S459, S431]
tags: [swmm5, dynamic-wave, routing, engines, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5-diffwave is EPA SWMM 5.2.4 with `DIFFWAVE` as a fourth flow routing keyword, beside STEADY, KINWAVE and DYNWAVE,, the diffusion wave form of the St. Venant equations [S459](../sources/S459-swmm5-diffwave-readme.md). The README dates from 18 November 2026 and says Claude wrote the code changes, the test model and the text under Bob's direction [S459](../sources/S459-swmm5-diffwave-readme.md).

**How it works.** DIFFWAVE runs through dynamic wave's own solver: the same iterations, node depths, surface areas and Preissmann slot [S459](../sources/S459-swmm5-diffwave-readme.md). In `dwflow_findConduitFlow()` it forces the inertial damping factor `sigma` to 0, which removes the local and convective acceleration terms, and sets `rho` to 1 [S459](../sources/S459-swmm5-diffwave-readme.md). A macro, `IS_DW_TYPE`, lets it inherit every dynamic wave feature in 14 files [S459](../sources/S459-swmm5-diffwave-readme.md). The README also lists a fix for a `realpath` buffer overflow in `swmm5.c`, "EPA bug, not diffusion-wave-related" [S459](../sources/S459-swmm5-diffwave-readme.md).

**What it claims, and what it does not show.** It keeps the pressure gradient, so it carries backwater; it cannot carry pressure waves, bores or hydraulic jumps [S459](../sources/S459-swmm5-diffwave-readme.md). The README reports no run [S459](../sources/S459-swmm5-diffwave-readme.md).

**Not the same as Quiet Failure's diffusion wave.** [Quiet Failure (app)](quiet-failure.md) scores a "diffusion wave" that is stock 5.2.4 with `INERTIAL_DAMPING FULL` [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). No source here runs DIFFWAVE beside it (Q151).

See [Other schemes inside SWMM 5's dynamic wave](../concepts/dynamic-wave-other-schemes.md), [Dynamic wave routing](../concepts/dynamic-wave-routing.md).
