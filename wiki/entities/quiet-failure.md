---
title: "Quiet Failure (app)"
type: entity
updated: 2026-12-12
sources: [S399, S398, S431, S448]
tags: [apps, verification, continuity, rdii, swmm5]
reviewed: 12/1/2026
changed_after_review: "2026-12-08 (S431 ingest): a paragraph headed Added 8 December 2026 on version 1.2.0; 2026-12-12 (S448 ingest): Added paragraph: RDII continuity test (S448)"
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

**Added 8 December 2026: version 1.2.0.** The current summary is for version 1.2.0, built 3 to 6 December 2026, and the app is now at https://quiet-failure.netlify.app/ [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). The bench numbers above are unchanged. What is new [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md):
- Fit scores. NSE and KGE on link flow, link depth, link velocity and node depth, at every element and period. Flow passes faults that depth, velocity and flooding catch; see [Flow is the forgiving variable](../concepts/flow-is-the-forgiving-variable.md).
- More networks. The five OWA user models, with OpenSWMM 6.0.0-alpha.4 dynamic wave and finite volume and swmm5-kw kinematic wave beside EPA 5.2.4. Null controls are byte-identical on all five.
- Solver tradeoffs. Five methods scored on conveyance, peaks, timing, surcharge and flooding, against EPA dynamic wave, EXTRAN 4.4H, two analytical channels and the Bellinge gauges; see [How far each routing method gets you](../concepts/routing-methods-how-far-each-gets-you.md).
- A case found in the wild. An InfoWorks ICM export, Session 80, runs at +0.133 % continuity with a fifth of the rain; see [Closed balance, wrong answer](../concepts/closed-balance-wrong-answer-swmm.md).
- A QA report tab in the format of Rossman's 2006 EPA report, for any two runs. It gives agreement only when three separate tests pass.
The complexity index was not remeasured for 1.2.0. No person has reviewed the app [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

See [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md), [What the AI raised that Bob did not have in mind](../concepts/ai-raised-findings.md), [Reading SWMM output](../concepts/reading-swmm-output.md).

**Added 12 December 2026: the RDII case tested.** On a six-junction trunk with three-triangle RTK, RDII made and routing received the same volume to 0.0035 ft³ (0.0001 m³), and the same flows given as `[INFLOWS]` gave the same -0.0095%. Halving R moved the error to -0.0114% and removing RDII to -0.0184%, while the routing residual stayed between 519 and 597 ft³ (14.7 and 16.9 m³; conversions ours): the percentage moves because the inflow it is divided by changes [S448](../sources/S448-swmmdynwave-lean-readme.md). That agrees with Bob's reading above. The RDII errors that do exist happen before routing, where the continuity error cannot see them [S448](../sources/S448-swmmdynwave-lean-readme.md). AI-written passage; Claude's runs.
