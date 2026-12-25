---
title: "Weirs & Transects (app)"
type: entity
updated: 2026-12-10
sources: [S435]
tags: [apps, swmm5, weirs, transects, wasm, verification]
reviewed: 2026-12-25
---
Bob's app Weirs & Transects computes SWMM5 weir and transect hydraulics with JavaScript ported from EPA SWMM 5.2.4 and checks itself against the engine, which it carries compiled to WebAssembly. Version 1.0.0, 21 November 2026; it replaces the Replit app AIChatbotDeepseek, whose name no longer matched what it did [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md).

**What it does.** The five SWMM5 weir types and HEC-2 style transects: shapes, ratings, the 51-row transect tables, normal-flow ratings and a dual-drainage overflow split. It reads and writes [WEIRS], [XSECTIONS] and [TRANSECTS] at the field positions EPA SWMM 5.2.4 reads [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md).

**What was checked** [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md)
- 14 weir cases and 12 transect cases agree with a native EPA 5.2.4 build within 5.00e-7 ft, and the WebAssembly build agrees with the native one to the same figure.
- On a bare junction with a TRANSVERSE weir at a 1 s step, the run settled at a ratio dt (dQ/dh) / A of 7.8 or below and went unstable at 10.5 or above (worst continuity -247.667%).
- Under dynamic wave the DITCH-A ditch carried 208.94 cfs at 300 cfs inflow, against 159.43 cfs from the app's steady split; the app shows both.

**A finding about the engine.** The file says transect.c builds its R table with 1.49 where the rest of the engine uses PHI = 1.486, so irregular channels carry 0.27% less than the subsection sum. AI-written passage, not checked against the code [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md).

**What it does not show.** Whole-network unsteady behavior, SI models, weir coefficient curves and control settings below 1.0. No person has reviewed the numbers [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md).

See [Weirs and outlets](../concepts/weirs-and-outlets.md), [Shape curves, transects and storage curves](../concepts/shape-curves-transects-storage-curves.md).
