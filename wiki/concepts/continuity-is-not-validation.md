---
title: Continuity is not validation
type: concept
updated: 2026-12-23
sources: [S04, S60, S05, S59, S62, S273, S295, S428, S458, S461, S495]
tags: [verification, method]
reviewed: 12/1/2026
changed_after_review: "2026-12-06 (S428 ingest): one line added at the end, headed Added 6 December 2026; 2026-12-19 (S458 and S461 ingest): a paragraph headed Added 19 December 2026 (printed error not the solver's); 2026-12-23 (S495 ingest): a paragraph added at the end, headed Added 23 December 2026 (S495): a 1997 list post on continuity errors that offset"
---
A closed mass balance shows that water was not lost. It does not show that the answer is right.

The cases are on three pages: [Closed balance, wrong answer: SWMM cases](closed-balance-wrong-answer-swmm.md), eight of them; [Closed balance, wrong answer: other models](closed-balance-wrong-answer-other-models.md), four; and [The continuity error as a measurement](continuity-error-as-a-measurement.md), twelve cases where the number itself was wrong or caught a real fault.

**The rule the register draws from this.** Its entries say "checked against the engine" rather than "continuity closed" because of this class of bug [S04](../sources/S04-findings-register-seed.md).

**What the EPA manual claims for the continuity error.** Only this: a system continuity error above 5 to 10 percent may be a sign of numerical instability, "although other factors can affect the continuity error as well". [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**The practice is growing.** The share of Bob's app-building conversations that verified against engine output rose from 28 % in 2026Q2 to 60 % in 2026Q3 [S05](../sources/S05-swmm5org-article-facts.md). See [Six quality markers for app-building work](app-quality-markers.md).

**Checks that fail loudly.** The [Topsoil Recovery Check (app)](../entities/topsoil-recovery-check.md) verify script checks each group's case count against a manifest and exits 1 on a missing engine, failed run, missing file, count mismatch or moved number; 1,181 of 1,181 cases passed on 12 November 2026 [S59](../sources/S59-topsoil-recovery-check-app-md.md).

**A passing test suite is not validation either.** The summary of the [Rules for Responsible Modeling (app)](../entities/rules-for-responsible-modeling-app.md) reports 61 of 61 tests and a tutorial run with continuity errors of -0.011 % and 0.019 %, and then says: "These are measured software checks, not field validation, native-solver equivalence or engineering approval." The app's own checklist takes continuity below 1 % as one item among several, with validation and a data audit as separate items [S62](../sources/S62-rules-for-responsible-modeling-app-md.md). See [Calibration, validation and uncertainty](calibration-validation-uncertainty.md).

**Added 18 November 2026.** Agreement between two engines describes the regime when the physics forces the same answer; the finding is where they part [S273](../sources/S273-agreement-is-the-null-summary.md). A model can close its mass balance and still miss the peak, the timing or the flood extent [S295](../sources/S295-water-modeling-to-3000-summary.md).

See also [Verification against printed runs](verification-against-printed-runs.md) and [The SWMM findings register](findings-register.md).

**Added 6 December 2026.** Bob's wider claim, that people do not know how to compare models because of assumptions and wishful thinking, is argued case by case in [Comparing models: what the comparison assumes](comparing-models-assumptions.md) [S428](../sources/S428-note-comparing-models-assumptions.md).

**Added 19 December 2026.** The reverse case also happens: a printed continuity error that is not the solver's error. For a RASPIPE run the error is a booking term between SWMM's books and the solver's, proved and matched on 39 decks [S461](../sources/S461-swmm5-raspipe-lean-readme.md). Under TRANSPORT it is the water made or lost by the no-root rules [S458](../sources/S458-swmm5-transport-lean-readme.md).

**Added 23 December 2026 (S495): the same warning on the list in 1997.** In April 1997 Reinhard Sprenger wrote on the SWMM-USERS list that Runoff and Extran lose water on the rising limb of a hydrograph and make water on the falling limb, so the two errors offset and the printed continuity error comes out too small. His check: run until flows fall to near zero, note the time of peak, then run again and stop at that time. The error at the peak is larger, and it is the one that bears on a design peak [S495](../sources/S495-openswmm-full-text-export.md). This is a forum post about SWMM 4; no run of it is recorded here.
