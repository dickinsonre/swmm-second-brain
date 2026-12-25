---
title: "S459: swmm5-diffwave, SWMM 5.2.4 with FLOW_ROUTING DIFFWAVE (README, commit ef1da1b)"
type: source
raw: raw/notes/swmm5-diffwave-readme-2026-11-18.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-18
ingested: 2026-12-19
tags: [swmm5, dynamic-wave, routing, engines]
drafted_by: Claude (Anthropic), per its AI-use disclosure
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-diffwave at commit ef1da1b (18 November 2026). A modified EPA SWMM 5.2.4 that adds `DIFFWAVE` as a flow routing option, the diffusion wave approximation of the St. Venant equations. Raw file: [raw/notes/swmm5-diffwave-readme-2026-11-18.md](../../raw/notes/swmm5-diffwave-readme-2026-11-18.md).

**How it was written.** Its AI-use disclosure: built with Claude (Anthropic), "which wrote the code changes, the test model, and this README under the direction of Robert Dickinson." The README reports no run and no result. Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- The diffusion wave keeps the pressure gradient term, so it propagates backwater; it drops both inertia terms, so it cannot propagate pressure waves or bore-like transients. Momentum reduces to `Sf = S0 − ∂y/∂x`.
- New enum value `DIFFW` between `EKW` and `DW`; new keyword `DIFFWAVE`. `DIFFW` runs through `dynwave_execute()`: the same iteration loop, node depth solver, surface area tracking and Preissmann slot.
- The change: in `dwflow_findConduitFlow()`, when `RouteModel == DIFFW`, the inertial damping factor `sigma` is forced to 0.0, which zeros `dq3` (local acceleration) and `dq4` (convective acceleration); `rho` is set to 1.0.
- A macro `IS_DW_TYPE(m)` replaces `RouteModel == DW` checks in 14 files so DIFFW inherits surcharge, force mains, regulators, pumps and the slot.
- `swmm5.c`: a fix of a pre-existing `realpath` buffer overflow, "EPA bug, not diffusion-wave-related".
- All other DW options work as usual (`SURCHARGE_METHOD`, `INERTIAL_DAMPING`, `VARIABLE_STEP`, `MAX_TRIALS`).
- When to use it: large dendritic collection systems that need backwater, screening, comparison studies, mostly subcritical gravity sewers. When not: force-main transients, bore-like filling, hydraulic jumps.

**Not in the file.** No test result, no comparison with stock dynamic wave, and no comparison with stock `INERTIAL_DAMPING FULL`, which [Quiet Failure (app)](../entities/quiet-failure.md) calls diffusion wave (Q151).

**Feeds:** [swmm5-diffwave](../entities/swmm5-diffwave.md), [Other schemes inside SWMM 5's dynamic wave](../concepts/dynamic-wave-other-schemes.md), [How far each routing method gets you](../concepts/routing-methods-how-far-each-gets-you.md).
