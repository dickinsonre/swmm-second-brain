---
title: Continuity is not validation
type: concept
updated: 2026-12-01
sources: [S04, S60, S05, S59, S62, S273, S295]
tags: [verification, method]
reviewed: 2026-11-15
changed_after_review: "2026-12-01 (split): the cases moved word for word to three new pages (Closed balance, wrong answer: SWMM cases; Closed balance, wrong answer: other models; The continuity error as a measurement). New here: the paragraph pointing to them. Unchanged and as Bob read them on 15 November 2026: the opening two sentences and the paragraphs on the register rule, the EPA manual, the practice, checks that fail loudly and test suites. One paragraph he had not read stays, headed Added 18 November 2026 (S273, S295)."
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
