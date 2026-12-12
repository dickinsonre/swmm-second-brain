---
title: "Closed balance, wrong answer: SWMM cases"
type: concept
updated: 2026-12-12
sources: [S04, S67, S75, S81, S196, S300, S399, S398, S431, S434, S448]
tags: [verification, method, continuity]
reviewed: 12/1/2026
changed_after_review: "2026-12-08 (S431 ingest): a paragraph headed Added 8 December 2026; 2026-12-09 (S434 ingest): a paragraph added at the end, headed Added 9 December 2026; 2026-12-12 (S448 ingest): Added paragraph: findings 9, 10, 12, 22 (S448)"
---
Cases from the SWMM findings register and from runs of SWMM engines in which the mass balance closed and the answer was wrong. Part of [Continuity is not validation](continuity-is-not-validation.md).

- **A sign error that conserves mass perfectly.** With the Audusse well-balancing correction applied to the wrong side of a cell face, still water is destroyed completely while mass conservation is unaffected. After the fix, 39 of 39 analytic cases pass (F-0003, status fixed) [S04](../sources/S04-findings-register-seed.md).
- **Storage that does not exist.** [Conduit lengthening](conduit-lengthening.md) adds about 106,000 cu ft (3,000 m³ in the source) of storage to 150 short stubs, and continuity closes throughout (F-0007, unconfirmed) [S04](../sources/S04-findings-register-seed.md).
- **A solver that drops a term on some steps.** In a note not yet rerun, a Green-Ampt run at a 15 s wet step infiltrates 0.868 in where four other step sizes give 1.096 to 1.097 in, and its continuity error is -0.001 % [S67](../sources/S67-note-green-ampt-newton-test-order.md). See [Green-Ampt Newton test order](green-ampt-newton-test-order.md).
- On EXTRAN Example 1 the OpenSWMM 6 finite-volume solver at its default mesh prints a continuity error of 0.000 % and reports no flooding at all, while at 25 ft cells it prints the same 0.000 % and loses 80,673 ft³; six other solutions lose 78,582 to 114,824 ft³, and ZROUTE as distributed, which has a fault of its own, also reports none [S75](../sources/S75-st-venant-rosetta-stone-app-md.md). A closed balance did not make the default-mesh answer agree with anything.
- On the Bellinge model, EPA SWMM 5.2.4 and OpenSWMM 6 both close routing continuity within 0.35 % on the 48-hour run and report 466 and 61 flooding nodes [S81](../sources/S81-bellinge-summary.md). The Bellinge essay's line: "Agreement between engines is not correctness." See [OpenSWMM 6 solvers, measured](openswmm6-solvers-measured.md).

**Added 17 November 2026.**
- [SWMM5 RASPIPE](../entities/swmm5-raspipe.md) takes the median routing continuity error of 1,163 corpus models from 0.795 % to 0.005 %. Its page says agreement with Manning, a pump curve and another solver "shows the arithmetic, not whether a model predicts a real sewer", and that nobody has sorted out which engine is right where they disagree [S196](../sources/S196-swmm5-raspipe-summary.md).

**Added 18 November 2026.**
- In the 2D Flood Lab the engine's default tier setting brings the flood to one survey point between 400 and 500 s instead of between 200 and 300 s, and every run closes its volume balance, so the continuity line shows none of it [S300](../sources/S300-swmm6-2d-flood-lab-summary.md).

**Added 1 December 2026: a case built to measure it.** [Quiet Failure (app)](../entities/quiet-failure.md) ran one correct model and five faulty ones on EPA SWMM 5.2.4. All six reported continuity errors between -0.027 and -0.062 percent with no warnings, while up to 88.24 percent of conduits moved past a tenth of their own peak [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md). Halving the RDII gave the error closest to zero, -0.027 percent against the correct -0.052 [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md). Bob's reading: the inflow changed, so the change in the error makes sense [S398](../sources/S398-note-ai-findings-new-to-bob.md). The app adds that the report's volume table does show the change, from 5.016 to 2.508 ac-ft, though nothing flags it [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md).

**Added 8 December 2026: two more cases** [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).
- Session 80, a training network exported from InfoWorks ICM, runs without an error at +0.133 % continuity. It receives 0.257 in of rain instead of 1.283 in, and its outfall peaks at 30.25 cfs instead of 172.10. The export wrote GAGE1's recording interval as 1 minute against a 5-minute series. EPA SWMM 5.2.4 says so once, as WARNING 09. With the interval set to 00:05 the export gives 1.283 in, 172.11 cfs and +0.056 %.
- On a channel with water held at the downstream end, kinematic wave and steady flow are 3.60 ft (1.097 m; conversion ours) low and report -0.591 % and 0.000 % continuity, with no warnings.

**Added 9 December 2026: how common the Session 80 case is.** In the 1729 corpus 67 used rain gages record faster than their series step; EPA 5.2.4 warns (WARNING 09) and runs, and the 49 with intensity data keep from under 1 % to 50 % of the series' rain [S434](../sources/S434-note-corpus-1729-census-epa524.md). Measured: a 15-minute gage on an hourly series received 1.000 in of 4.0 in [S434](../sources/S434-note-corpus-1729-census-epa524.md). 44 of the 49 are in the OpenSWMM review and engine test folders [S434](../sources/S434-note-corpus-1729-census-epa524.md). See [What EPA SWMM 5.2.4 reads differently from what a line says](epa-524-silent-readings.md).

**Added 12 December 2026: four more from the Lean work.** A clay-lined pond seeps 24% less at a 10 s routing step while flow routing continuity reads 0.002% (Green-Ampt, finding 9); a roof with roughness 0 stores 63.4 in of 64.9 in of rain (1,610.5 of 1,649 mm) with LID continuity 0.00% (finding 12); RDII from resampled rain is 1.5 times too large while the RDII Ratio prints 0.100 (finding 10); and any imbalance under 1 ft³ prints as 0.000%, so a lab flume with a 7.2% imbalance reports 0.000% (finding 22) [S448](../sources/S448-swmmdynwave-lean-readme.md) (conversions ours). Claude's runs, AI-written passage. See [Lean findings in EPA SWMM 5.2.4](lean-findings-swmm524.md).
