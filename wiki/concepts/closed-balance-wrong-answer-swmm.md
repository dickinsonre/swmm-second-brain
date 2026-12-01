---
title: "Closed balance, wrong answer: SWMM cases"
type: concept
updated: 2026-12-01
sources: [S04, S67, S75, S81, S196, S300, S399, S398]
tags: [verification, method, continuity]
reviewed: 2026-11-15
changed_after_review: "2026-12-01 (split): made from Continuity is not validation, text moved word for word. The opening sentence is new. The five cases before the first Added heading are as Bob read them on 15 November 2026; those under Added 17 November, 18 November and 1 December 2026 he had not read. The heading of the 1 December paragraph lost the word fifth."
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
