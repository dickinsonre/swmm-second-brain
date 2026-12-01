---
title: "OpenSWMM workbench (Caleb Buahin's app)"
type: entity
updated: 2026-12-01
sources: [S81, S396]
tags: [swmm6, openswmm, apps, 2d, bellinge]
reviewed: 12/1/2026
---
Caleb Buahin's browser workbench for OpenSWMM, at https://www.hydrocouple.org/openswmm/, served from the folder `openswmm/` of the site repository HydroCouple/hydrocouple.github.io. It looks and works like a desktop GIS: a layer tree, an inspector, a run bar, and five bundled examples that run offline [S396](../sources/S396-note-openswmm-workbench-findings.md). It is not one of Bob's apps; the engine inside it is [OpenSWMM 6](openswmm-6-and-hydrocouple.md).

**What a run found, at commit 3d00869** (29 November 2026), at the note's word; Bob passed the findings to Caleb [S396](../sources/S396-note-openswmm-workbench-findings.md):
- The Bellinge example rains 30 times its recorded storm. Both gage lines end `MM * 30`; total precipitation is 616.630 mm (24.28 in) against 20.554 mm (0.81 in) in the gage file for the six hours the model runs. That is where the 2D rainfall volume of 18,090 acre-ft and the deepest legend class of 29.1 ft (8.87+ m) come from. Nothing on the page mentions the factor (Q128).
- A startup bug: with "Show at startup" off and a project kept in the browser, a reload throws `Cannot access 'attrQueued' before initialization`, because `app.mjs` opens a project at line 1613 (`if (welcomePref === "never") await openDefault();`), before `attrQueued` is declared at line 1774.
- In dark mode the deepest depth class and the dry mesh differ by a contrast ratio of 1.05:1, so dry ground reads as deep water.
- With two rain gages, natural-neighbour weights fall back to inverse distance on all 27,628 cells, as the report says.
- Its results reader also reads an EPA SWMM 5.2.4 `.out`: J1's maximum depth 0.5201 ft against the 5.2.4 report's 0.52.

**Speed, as measured once.** Bellinge, 6 hours on 27,628 cells, about 5 minutes (312 s) on two CPU cores with no GPU, 83,306 internal steps [S396](../sources/S396-note-openswmm-workbench-findings.md).

**The model it uses.** Its Bellinge example is a model of Bellinge in Odense, Denmark, the catchment Bob's [Bellinge (app)](bellinge-app.md) runs through seven SWMM engines [S81](../sources/S81-bellinge-summary.md). The workbench's deck is `BellingeSWMM_v021_nopervious.inp` [S396](../sources/S396-note-openswmm-workbench-findings.md).

See [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md), [WebAssembly builds against native builds](../concepts/wasm-against-native-builds.md).
