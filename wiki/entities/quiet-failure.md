---
title: "Quiet Failure (app)"
type: entity
updated: 2026-12-01
sources: [S399, S398]
tags: [apps, verification, continuity, rdii, swmm5]
reviewed: 12/1/2026
---
Bob's app Quiet Failure puts a SWMM report file beside the binary output of the same model, for eight models of one synthetic sanitary system: one correct, five wrong on purpose, two null controls. Version 1.1.0, 1 December 2026; version 1.0.0 was built on 7 November 2026. No Netlify address yet [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md).

**What it shows** [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md)
- Every faulty model reports a clean continuity error, -0.027 to -0.062 percent against the correct model's -0.052, with no warnings and no errors.
- The output says otherwise: 58.8 to 88.2 percent of conduits move past a tenth of their own peak in the three worst faults, and node depths move by up to 13.4 ft.
- Halving the RDII brings the continuity error closer to zero, -0.027 percent. Ranked by continuity error, the broken model looks best.
- With Manning's n raised from 0.0130 to 0.0163, every volume in the report is identical to the correct model's; the report holds nothing to compare.
- The checks that work: three runs byte-identical at 2,420,387 bytes, so the noise floor is zero, and a deliberately loud fault that the report does catch, at 0.897 percent.

**Bob's reading of the RDII case.** He called it expected: "for rdii just menas the inflow was changed so that makes sense" [S398](../sources/S398-note-ai-findings-new-to-bob.md). The app makes the same point from the other side: the report's volume table does show RDII falling from 5.016 to 2.508 ac-ft, and reading that as wrong needs an expectation an inherited model does not come with [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md).

**What it does not show** [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md). No observed flow, so it cannot say which model matches a real sewer; one network of 17 circular conduits, no pumps or weirs; five chosen faults, not a survey. The numbers were rerun on 1 December 2026 and matched the November build exactly; no person has reviewed the app.

See [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md), [What the AI raised that Bob did not have in mind](../concepts/ai-raised-findings.md), [Reading SWMM output](../concepts/reading-swmm-output.md).
