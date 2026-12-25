---
title: "SWMM5 QA/QC Explorer (app)"
type: entity
updated: 2026-12-10
sources: [S438]
tags: [apps, swmm5, swmm6, dynamic-wave, output, verification, wasm]
reviewed: 2026-12-25
---
Bob's app SWMM5 QA/QC Explorer runs two engines that write out what the dynamic wave solver computed: EPA SWMM 5.2.4 with 130 extra output variables and OpenSWMM 6.0.0-alpha.4 with 87 of the same list. Version 1.0.0, 20 November 2026; engines from github.com/SWMMBobSWMM6/swmm5-qaqc [S438](../sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md).

**Where the variables come from.** The list is Bob's SWMM5.013_QAQC build of 2016 to 2017, with parts from CDM in 2006. The engine copies each conduit's momentum terms, areas and weights as dwflow.c computes them and writes them after the pollutants in the standard binary output; the solver never reads them [S438](../sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md).

**What was checked** [S438](../sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md)
- Null effect on 113 models: with the extra output off the .out is byte-identical to stock; with it on, the report is identical and 160,591,429 standard values are bit-identical.
- Four identities hold with no failures on about 10 million link-periods per engine.
- On Demo_extran1, link 1600 at 01:45, the flow rebuilt from the reported terms is 71.9851 cfs, equal to the engine's.

**What it does not show.** That the 5.2.4 solver is right; 112 of the 130 variables have no independent check; four definitions are the port's reading of the 2017 build, not confirmed by Bob. No one has reviewed the C or C++ changes [S438](../sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md).

See [Reading SWMM output](../concepts/reading-swmm-output.md), [Dynamic wave in SWMM 5.2.4, measured](../concepts/dynamic-wave-measured.md).
