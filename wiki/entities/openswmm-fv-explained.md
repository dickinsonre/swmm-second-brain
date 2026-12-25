---
title: "How OpenSWMM Solves Finite Volume (app)"
type: entity
updated: 2026-12-10
sources: [S440]
tags: [apps, swmm6, openswmm, finite-volume, numerics, verification]
reviewed: 2026-12-25
---
Bob's app How OpenSWMM Solves Finite Volume explains the finite-volume link solver that OpenSWMM 6 ships beside dynamic wave, and runs its kernels, ported to JavaScript line for line, on a reach in the browser. Version 2.0.0, 18 November 2026, pinned to the develop branch at commit 8dd7387c; first built in August on a commit later force-pushed away [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md).

**What was measured, by the engine's own test criteria** [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md)
- Still water holds to 2.220e-15 ft; mass is conserved to about one part in 10^15.
- Ritter dam break: 1.180% relative L1 inside the fan, against a 3% gate. Stoker: 0.446%, the shock 0.41 cells from where theory puts it.
- In a surcharged pipe with FV_SLOT_CELERITY 100 the wave travels at 100.1 ft/s, against 6.16 ft/s half full.

**Why it was rebuilt.** Junctions are now algebraic only, which retired the node time-step bound the August page taught. The physics core is unchanged by git blob hash. The engine's own Chapter 8 still teaches the old junction reservoir, and its CHANGELOG counts seventeen FV_* keys where the parser reads twenty-two [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md).

**What it does not show.** The engine was not compiled or run; the cost comparison quotes the engine authors' reporting [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md).

See [OpenSWMM 6 solvers, measured](../concepts/openswmm6-solvers-measured.md), [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md).
