---
title: "Network Mentor AI (app)"
type: entity
updated: 2026-12-01
sources: [S349, S393]
tags: [apps, teaching, onboarding, swmm5]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (ingest on a branch, merged after Bob's review of the same day): the page rewritten for version 1.1.0, which ships its own summary (S393)"
---
Bob's app Network Mentor AI: a single-file studio for writing guided tours of six drainage programs (InfoWorks ICM, ICM SWMM networks, EPA SWMM 5, OpenSWMM 6 with HydroCouple, InfoDrainage and Civil 3D drainage) on replicas that share one SWMM model. Version 1.1.0, 19 November 2026, at https://network-mentor-ai.netlify.app [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md). It began as Bob's Lovable project network-mentor-ai, MIT License [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md).

**Its sources.** Version 1.0.0 shipped no technical summary, so [S349](../sources/S349-network-mentor-ai-summary.md) was written by Claude from the published page, with nothing rerun (Q116, settled). Version 1.1.0 ships its own summary [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md), which is the current source.

**Why it was rebuilt.** The Lovable original's run window printed "Continuity 99.6%" for every product, and reading its source turned up eighteen defects [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md). Its template steps found their target 39 times in 43, read from the source and not run; the rebuild finds 47 of 47 in both themes [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md).

**The demo model** [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md)
- Three subcatchments, S1 to S3, 11.36, 11.62 and 12.43 ac (35.4 ac), polygons that do not overlap; impervious 50, 65 and 40 percent; Horton 3.0 / 0.5 in/hr.
- Four circular conduits, 30, 54, 60 and 60 in, n = 0.013; J1 is 6.0 ft deep and "meant to flood".
- An SCS Type II 24-hour storm of 5.00 in; DYNWAVE, 15 s routing step, 5-minute report step.
- Run once in EPA SWMM 5.2.4 (swmm-toolkit 0.17.0, engine version 52004); the page replays the results.

**What it checks** [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md)
- 13 of 13 page numbers agree with the report: runoff continuity -0.026 percent, routing -0.007 percent, J1 flooding 0.12 h at 8.23 cfs, C1 Max/Full Flow 1.40 (41.97 / 29.92).
- 31 of 31 functional checks; contrast 52 of 52 in each theme; no sideways scroll at 375 px.
- Complexity 59.3 on the meter's scale (HydroCouple = 100), 56.7 for the shipped file alone. Test evidence reads 0, because the analyzer does not count its Playwright checks.

Our arithmetic at ingest: Manning full flow for C1 from the inverts of J1 and J2 gives 29.92 cfs, the page's figure [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md).

**What it does not show** [S393](../sources/S393-network-mentor-ai-app-md-v1-1-0.md). The replicas copy layouts, not solvers: the ICM, InfoDrainage and Civil 3D replicas show the EPA SWMM 5.2.4 numbers and say so, and neither ICM SWMM networks nor OpenSWMM 6 was run. One network and one storm. No person has checked the template prose about ICM, InfoDrainage and Civil 3D behavior, or the HydroCouple sketch.

See [Apps summarized on 18 November 2026: papers, AI and films about the work](../concepts/apps-from-pages-papers-ai-and-films.md), [Six quality markers for app-building work](../concepts/app-quality-markers.md).
