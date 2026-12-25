---
title: "Streets to SWMM (app)"
type: entity
updated: 2026-12-10
sources: [S442]
tags: [apps, swmm5, generators, openstreetmap, si-units, wasm]
reviewed: 2026-12-25
---
Bob's app Streets to SWMM lays a storm-drain network under the OpenStreetMap streets of any city by rule, sizes it, writes an EPA SWMM5 input file in SI units and runs it on EPA SWMM 5.2.4 in WebAssembly. Version 0.9.4, built 5 December 2026; an early build without a Doc tab. Summary written from the page; Bob has not read it (Q143) [S442](../sources/S442-streets-to-swmm-summary.md).

**What is real and what is invented.** Streets, water, buildings and land use come from OpenStreetMap, and ground from 30 m elevation tiles or a file the user loads. Which streets carry pipes, the flow directions, outfalls, sizes, inverts and the storm depths are invented by rule [S442](../sources/S442-streets-to-swmm-summary.md).

**What was checked.** Astana (395 manholes) and Singapore (368) ran with continuity errors of 0.074% or smaller, and their subcatchment polygons tile each window exactly (437.720 ha, or 1,081.6 ac, ours, in Astana) [S442](../sources/S442-streets-to-swmm-summary.md).

**What it does not show.** No generated pipe has been compared with a city's drainage records, and the storm depths are placeholders [S442](../sources/S442-streets-to-swmm-summary.md).

See [Fractal SWMM5/SWMM6 Network Generator (app)](fractal-swmm-generator.md).
