---
title: "S399: Quiet Failure, app .md (v1.1.0)"
type: source
raw: raw/apps/quiet-failure-v1.1.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-01
ingested: 2026-12-01
tags: [apps, verification, continuity, rdii, swmm5]
drafted_by: Claude (Anthropic), with the app
reviewed: 12/1/2026
superseded_by: S431
---
**What it is.** The technical summary of Bob's app Quiet Failure, version 1.1.0 of 1 December 2026: eight SWMM models of one synthetic sanitary system, five wrong on purpose, and what the report file fails to notice. Version 1.0.0 (7 November 2026) shipped no summary; this is the first. Raw file: [raw/apps/quiet-failure-v1.1.0.md](../../raw/apps/quiet-failure-v1.1.0.md).

**How it was written.** The app ships this file. Its AI-use section, in Bob's voice: the page, its documents and the experiment "were built with Claude (Anthropic) under my direction, and the extent was substantial"; Claude wrote the model generator, the variants, the run harness, the figures, the app and the first draft of the essay; Bob "specified the experiment, chose which five faults to introduce, and decided what the results meant". "The engine runs are not AI output: EPA SWMM 5.2.4 produced every `.rpt` and `.out` file." No person has reviewed the Doc tab, the figures or the file.

**Claims worth keeping** (copied from the file)
- The test bed: 4 basins, 17 conduits, 18 nodes, 1 outfall, all `CIRCULAR`, `DYNWAVE`; 10 days from 2026-03-01, four storms; report step 5 min, routing step 30 s. The correct model has four inflows: DWF on a 24-hour pattern at 82 gpcd, three-term RTK RDII per basin, a groundwater baseline and a 0.30 cfs watermain leak, the last two as `[INFLOWS]`.
- The five faults: `q1_noinflows` (no `[INFLOWS]` section), `q2_rdii_half` (every RTK R times 0.5), `q3_rough` (Manning's n 0.0130 to 0.0163), `q4_bigstep` (routing step 30 to 120 s), `loud` (outfall invert 78.00 to 95.00 ft, meant to be caught). Null controls: `repeat` and `null_comment`.
- Continuity error, percent: correct -0.052, q1 -0.062, q2 -0.027, q3 -0.062, q4 -0.057, loud 0.897. Warnings and errors: 0 and 0 in all six.
- Conduits past 10 percent of their own peak: q1 58.82 %, q2 88.24 %, q3 58.82 %, q4 5.88 %, loud 41.18 %. Worst conduit: 44.94, 65.42, 37.61, 11.25 and 215.75 % of its own peak. Largest node depth difference: 11.288, 13.422, 13.271, 3.480 and 12.938 ft.
- RDII inflow 5.016 ac-ft in the correct model, 2.508 in q2; external inflow 10.849 ac-ft, 0.0 in q1. In q3, dry weather inflow, RDII and external inflow are identical to the correct model "to all printed digits".
- `base.out`, `repeat.out` and `null_comment.out` are byte-identical, 2,420,387 bytes, SHA-256 prefix `b8935eefce67198f`; the run-to-run noise floor is zero.
- All eight runs and five comparisons were rerun on 1 December 2026, and "Every figure above reproduced the 7 November 2026 build exactly".
- The comparison is `out-diff.js` from the corinne-testing skill, run unmodified: the largest difference divided by the element's own peak, with a 1 L/s floor.
- Complexity: 55.0 for the hand-written source, 48.7 for the shipped `.html` (HydroCouple = 100, meter-core.js 1.7.0).

**Limits it states.** No observed flow; one network shape, conduits only (no pumps, orifices, weirs or outlets); one storm pattern; one machine and one engine build; five chosen faults, not a survey; the motivating failure of an AI-written model writer is a single case. "The continuity error is blind; the report is not entirely blind": the volume table shows external inflow falling to 0.0 and RDII to 2.508 ac-ft, but nothing flags either. Netlify: "none yet"; artifact: "pending".

**Checked at ingest.** Our arithmetic: 10, 15, 1 and 7 of 17 conduits are 58.82, 88.24, 5.88 and 41.18 %; 5.016 / 2 = 2.508; 10 days at 5 minutes is 2,880 report periods; 0.0130 x 1.25 = 0.01625, printed as 0.0163. The numbers match those recorded for the 7 November build in Bob's chat of that day, which is not a source here.

**Feeds:** [Quiet Failure (app)](../entities/quiet-failure.md), [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [What the AI raised that Bob did not have in mind](../concepts/ai-raised-findings.md).
