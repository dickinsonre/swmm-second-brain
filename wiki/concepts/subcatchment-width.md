---
title: Subcatchment width
type: concept
updated: 2026-12-25
sources: [S10, S22, S63, S206, S496]
tags: [hydrology, swmm5, calibration]
reviewed: 12/1/2026
changed_after_review: "2026-12-25 (S496, second batch): a paragraph added at the end, headed Added 25 December 2026 (S496): width from 50 ft and 100 ft flow lengths in CDM's Detroit work, and Bob's response-surface proposal"
---
Subcatchment width is a fitting parameter that the documentation presents as a length you can measure [S22](../sources/S22-li-ten-problems.md).

- One width W is shared by the pervious and impervious subareas, two very different surfaces. This is Bob's long-standing objection [S22](../sources/S22-li-ten-problems.md).
- Overland Manning's n and depression storage are "close behind" as calibration knobs explained as physics [S22](../sources/S22-li-ten-problems.md).
- The cost to users: careful people measured the values, got bad hydrographs and blamed themselves [S22](../sources/S22-li-ten-problems.md).
- Where it came from, in Bob's words: "This goes back to the SWMM1 and the street models used in SWMM1 - the width makes sense if you are only modeling one street." [S22](../sources/S22-li-ten-problems.md)

**An old teaching aid.** [William (Bill) James](../entities/william-james.md) and Mark Robinson had an expert system that quizzed the user on the width parameter of SWMM 3 [S63](../sources/S63-li-edition-53-measure-of-honest-numbers.md).

**How often it is asked.** "Subcatchment parameters as fitting knobs" tags 128 of Bob's 2,879 OpenSWMM thread titles [S10](../sources/S10-openswmm-top25-problems.md).

**Added 17 November 2026.** On the default block of [The Runoff Block (app)](../entities/runoff-block.md), 10 ac at W 800 ft, impervious water flows 218 ft and pervious water 327 ft as 5.2.4 is coded; the commented-out change in subcatch.c would give both 545 ft. From W x 0.25 to W x 4 the peak goes from 14.6 to 25.0 cfs, and halving W and both n values gives the same .out [S206](../sources/S206-runoff-block-summary.md). A summary Claude wrote from the page (Q108).

See also [Runoff surfaces and subarea routing](runoff-surfaces-and-subarea-routing.md) and [The missing specification](the-missing-specification.md).

**Not in the sources yet.** The equation in which width appears, a worked sensitivity, and Bob's proposed alternative.

**Added 25 December 2026 (S496): width on the list in 1998.** In March 1998 a user reported what CDM engineers had told him of their Detroit modeling: width was set from an overland flow length of 50 ft on developed land and 100 ft on undeveloped land, kept short so that infiltration volumes stay reasonable, and a routing channel for each subbasin then carried the timing of the hydrograph. Benjamin Sherman of CDM Detroit confirmed it in the thread [S496](../sources/S496-openswmm-full-text-export.md). In the same thread Bob proposed "a sampled response surface": given the rain, the watershed without its width, the soil, and a measured volume and peak, the program would show which regions of width and infiltration match [S496](../sources/S496-openswmm-full-text-export.md). Forum posts; no model from that work is in `raw/`.
