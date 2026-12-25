---
title: "S436: Flow Calculator Guide, app .md (v1.0.0)"
type: source
raw: raw/apps/flow-calculator-guide-v1.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-21
ingested: 2026-12-10
tags: [apps, icm, ruby, sanitary, peaking-factors, design-flow]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app Flow Calculator Guide, version 1.0.0 of 21 November 2026, a single-file edition of his Replit app FlowCalculatorGuide. It teaches sanitary design flow from population peaking factors, as the InfoWorks ICM Design Flow Calculator Ruby script computes it. Raw file: [raw/apps/flow-calculator-guide-v1.0.0.md](../../raw/apps/flow-calculator-guide-v1.0.0.md). Its front matter has no `file:` line; the tools group it by name.

**How it was written.** The app ships this file; it was taken unchanged from the artifact on 10 December 2026. Its AI-use section says Claude read the original source and the ICM Ruby script inside it, found the two faults, and wrote the engine, tests, Ruby harness, essay and this file; Bob supplied the Replit source and asked for the app. "Nothing has been run inside InfoWorks ICM ... and no person has reviewed this build yet."

**Claims worth keeping** (copied from the file)
- The script's generalized formula: EFF = c1 + (c2 + m1·P^e1)/(c3 + m2·P^e2), with P in people; PF = min(EFF, cutoff), default cutoff 6; design flow = PF · P · q / 1440 in gpm.
- Defect D1: the shipped presets read P in people but carry constants written for thousands, so at 5,000 people Harmon gives 1.198 instead of 3.245 and Babbitt 0.910 instead of 3.624. D2: the shipped Harmon drops the 4. D3: the shipped Ten States is 1 + 18/(4 + sqrt P), not (18 + sqrt P)/(4 + sqrt P).
- Defect D4: the script's upstream trace loses people where pipes split and rejoin. In a relief-sewer test network the outlet carries 2,500 people by accumulation; the script gives 1,319.7, or 1,680.3 with the other link order.
- Defect D5: a conduit whose height equals its width is treated as circular, so a 24 x 24 in box gets the area of a 24 in pipe.
- After a split the script peaks each branch on its share of the people: P2 gets 219.4 gpm by its rule, against 204.1 gpm as 41% of the peaked flow in P1.
- Checks: 34 of 34 engine cases against hand forms; the script's own Ruby, extracted verbatim and run on mock ICM objects on 6 networks in both link orders, matches the app's replica on 29 pipes with largest difference 0; mutation controls 7 of 7 (engine) and 4 of 4 (chat). Complexity index 52.7.
- Not shown: anything inside ICM; infiltration and inflow; non-domestic loads; diurnal patterns; hydraulics; the original Harmon, Babbitt and Gifft papers (only Ten States was checked against a published source).

**Feeds:** [Flow Calculator Guide (app)](../entities/flow-calculator-guide.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
