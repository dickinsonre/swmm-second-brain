---
title: "S393: Network Mentor AI, app .md (v1.1.0)"
type: source
raw: raw/apps/network-mentor-ai.md
kind: app-md
author: Robert Dickinson
published: 2026-11-19
ingested: 2026-12-01
tags: [apps, teaching, onboarding, swmm5, verification]
drafted_by: Claude (Anthropic), with the app
reviewed: 12/1/2026
---
**What it is.** The technical summary that Network Mentor AI now ships, version 1.1.0 of 19 November 2026: a studio for writing guided tours of six drainage programs on replicas that share one SWMM model. It replaces [S349](S349-network-mentor-ai-summary.md), which Claude wrote from the published page because version 1.0.0 shipped no summary. Raw file: [raw/apps/network-mentor-ai.md](../../raw/apps/network-mentor-ai.md).

**How it was written.** The app ships this file. Its AI-use section: the app "was rebuilt with Claude, Anthropic's AI model, in Claude sessions in October and November 2026, under the direction of Robert (Bob) Dickinson, who wrote the original Lovable app, chose the rebuild, set the house rules the November revision follows, and is responsible for it." Claude read the Lovable source and wrote the findings register, designed the demo network's SWMM input and ran it through EPA SWMM 5.2.4, and wrote the page's code, the corrected tour templates, the help articles, the Doc essay, the Word document and this file. "Not yet checked by a person": the corrected template prose about ICM, InfoDrainage and Civil 3D behavior, and the illustrative HydroCouple workflow.

**Claims worth keeping** (copied from the file)
- Replicas of six programs: InfoWorks ICM, ICM SWMM networks, EPA SWMM 5, OpenSWMM 6 with HydroCouple, InfoDrainage and Civil 3D drainage. Users play 9 templates, write tours in an editor, have Claude draft one (inside Claude) or get an offline draft, and share tours as codes, JSON, PDF or CSV.
- The Lovable original's run window printed "Continuity 99.6%" for every product; reading its source turned up eighteen defects.
- The demo model: subcatchments S1, S2, S3 = 11.36, 11.62, 12.43 ac (35.4 ac), polygons that do not overlap; impervious 50, 65, 40 percent; Horton 3.0 / 0.5 in/hr, decay 4.0 /hr; conduits C1 to C4 circular 30, 54, 60, 60 in, n = 0.013; an SCS Type II 24-hour storm of 5.00 in; DYNWAVE, routing step 15 s, report step 5 min. J1's maximum depth is 6.0 ft, and "J1 is meant to flood".
- Engine numbers, 13 of 13 agree with the EPA SWMM 5.2.4 report (swmm-toolkit 0.17.0, engine version 52004): runoff continuity -0.026 percent, routing -0.007 percent, J1 flooding 0.12 h at 8.23 cfs, C1 Max/Full Flow 1.40 (41.97 / 29.92 = 1.403). Routing continuity recomputed from the printed volumes gives -0.011 percent against the report's -0.007, "within the rounding band".
- Template targets: 47 of 47 steps light their target in both themes; the Lovable build 39 of 43, read from its source, not run.
- 31 of 31 functional checks pass; contrast on the QA tab, dark 52 of 52 (lowest 5.49:1), light 52 of 52 (lowest 4.56:1); 7 of 7 views without sideways scroll at 375 px.
- Netlify: https://network-mentor-ai.netlify.app. Version 1.0.0 had none [S349](S349-network-mentor-ai-summary.md).
- Complexity (HydroCouple = 100, meter-core.js 1.7.0, baseline HC-2026-11-10-h): 59.3 for 18 hand-written source files, 56.7 for the shipped .html alone; "Test evidence reads 0: the analyzer does not count the Playwright `ok()` checks."
- 1.1.0 reworked the Doc tab and Word edition to the house rules (what is unique, summaries in one sentence, one paragraph and one page, four questions, related topics, complexity box) and added this file.

**Limits it states.** The replicas copy layouts, not solvers; the ICM, InfoDrainage and Civil 3D replicas show the EPA SWMM 5.2.4 numbers and say so. ICM SWMM networks and OpenSWMM 6 were not run. One network and one storm. The Claude draft path was not exercised from the build session. Human review: none recorded for this build.

**Checked at ingest.** Our arithmetic: 11.36 + 11.62 + 12.43 = 35.41 ac. Manning full flow for C1, 30 in circular at n = 0.013, with the slope from the inverts of J1 and J2 over 657.6 ft (3.5 / 657.6 = 0.00532), gives 29.92 cfs, the file's figure, assuming no conduit offsets. 41.97 / 29.92 = 1.403. The `written_from:` caution of [S349](S349-network-mentor-ai-summary.md) no longer applies: this summary ships with the app.

**Feeds:** [Network Mentor AI (app)](../entities/network-mentor-ai.md), [Apps summarized on 18 November 2026: papers, AI and films about the work](../concepts/apps-from-pages-papers-ai-and-films.md).
