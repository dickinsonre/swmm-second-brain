---
title: "The continuity error as a measurement"
type: concept
updated: 2026-12-01
sources: [S01, S20, S59, S75, S199, S194, S201, S282, S287, S275, S301, S328]
tags: [verification, method, continuity]
reviewed: 2026-11-15
changed_after_review: "2026-12-01 (split): made from Continuity is not validation, text moved word for word. The opening sentence is new. The four cases before the first Added heading are as Bob read them on 15 November 2026, except that the fourth now names the study (the St. Venant Solver Rosetta Stone) where it said the same study; those under Added 17 and 18 November 2026 he had not read."
---
When the continuity number was itself wrong, when it caught a real fault, and what it means from one engine to another. Part of [Continuity is not validation](continuity-is-not-validation.md).

- **A continuity check that was itself wrong.** In the 1971 listing of [SWMM 1 (1971)](../entities/swmm-1.md), card `HYDR137` leaves `WAREA(J)` out of the pervious storage term. On the Cincinnati deck the printed continuity error is 17.76170 %; with the factor added in an experimental build it is 0.07075 %, and the rest of the printout is identical. The flows were right; the check was wrong [S01](../sources/S01-swmm1-engine-app-md.md).
- **Two solvers, two typical error bands.** SWMM 5 typically reports 0.1 to 0.5 % and ICM 0.01 to 0.1 %, which the source puts down to ICM's volume accounting at several points per conduit [S20](../sources/S20-li-edition-54-two-solvers.md).
- **When the check does catch it.** Defect D2 in [LID bio-retention layers](lid-bioretention-layers.md): a drain on a bio-retention cell with no storage layer reports 232.85 in of drain flow from 20.55 in of rain, and the runoff continuity error is -1,100.9 %. The made-up flow is proportional to the drain coefficient, 2.3 in at 0.001 [S59](../sources/S59-topsoil-recovery-check-app-md.md).
- On EXTRAN Example 1, in the [St. Venant Solver Rosetta Stone (app)](../entities/st-venant-solver-rosetta-stone.md), an independent mass balance, worked from each engine's printed hydrograph, agreed with the engine's own continuity figure within 0.03 point in 55 of 59 runs; the four that did not were ZROUTE runs at long time steps [S75](../sources/S75-st-venant-rosetta-stone-app-md.md).

**Added 17 November 2026.**
- [Seven SWMM Engines](../entities/seven-swmm-engines.md): on Example 1 every engine closes flow continuity within 0.03 percent, while TSS continuity runs from -1.65 % to -85.40 % [S199](../sources/S199-seven-swmm-engines-summary.md).
- [SWMM 4 Twin Engines](../entities/swmm4-twin-engines.md): a printed continuity error of 56.180 % exposed a real Transport defect, and the page adds that "a small continuity error is not a correct answer" [S194](../sources/S194-swmm4-twin-engines-summary.md).
- [swmm5-infosewer](../entities/swmm5-infosewer.md) matches the InfoSewer engine bit for bit, and InfoSewer's own mass balance on the same 2009 network leaves 339,295 ft3 unaccounted, printed as 14.6 percent (Q101). The page says the engine copies InfoSewer's rules, "oddities included" [S201](../sources/S201-infosewer-2009-app-md.md).

**Added 18 November 2026.**
- Every dynamic-wave run of a still pool, EPA 5.2.4 included, reads -3.713% routing continuity with every flow zero [S282](../sources/S282-forma-swmm6-summary.md).
- On a benchmark's hump test, EPA SWMM 5.2.4 at settings near its defaults left 98.6% of steps unconverged with -39% continuity, and the benchmark scored the run anyway [S287](../sources/S287-openhydro-bench-review-summary.md).
- A city's sanitary sample as published runs at 6.184% routing continuity; two adverse-node repairs bring it to -0.040% [S275](../sources/S275-des-moines-sewer-swmm5-summary.md).
- OpenSWMM 6 alpha.2 reads -29.401% routing continuity on a run whose link flows match EPA 5.2.4 within 0.30% of each peak [S301](../sources/S301-st-venant-term-budget-summary.md).
- A scaffolder's continuity regex captured the dot leaders, so every report read 0.00% [S328](../sources/S328-bluesky-icm-summary.md).
