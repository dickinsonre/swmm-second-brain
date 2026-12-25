---
title: "Flow Calculator Guide (app)"
type: entity
updated: 2026-12-10
sources: [S436]
tags: [apps, icm, ruby, sanitary, peaking-factors, design-flow]
reviewed: 2026-12-25
---
Bob's app Flow Calculator Guide teaches sanitary design flow from population peaking factors as the InfoWorks ICM Design Flow Calculator Ruby script computes it, and restores the published formulas. Version 1.0.0, 21 November 2026, a single-file edition of his Replit app FlowCalculatorGuide [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md).

**Two faults in the ICM script, as the app found them** [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md)
- The presets read the population in people but carry constants written for thousands. At 5,000 people Harmon gives 1.198 instead of 3.245, and Babbitt 0.910 instead of 3.624. The shipped Harmon also drops the 4, and the shipped Ten States is 1 + 18/(4 + sqrt P).
- The upstream trace loses people where pipes split and rejoin: 1,319.7 of 2,500 people reach the relief-sewer outlet (1,680.3 with the other link order).
- Two more: a square box is treated as a circle, and each branch after a split is peaked on its own share of the people.

**How it was checked.** 34 of 34 engine cases against hand forms of each formula. The script's own Ruby, extracted verbatim and run on mock ICM objects on six networks, matches the app on 29 pipes with largest difference 0 [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md).

**What it does not show.** Nothing was run inside ICM. Only the Ten States form was checked against a published source; Harmon, Babbitt and Gifft are attributed as standard references give them. No person has reviewed the build [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md).

See [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
