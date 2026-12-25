---
title: "S443: How SWMM6 Works, summary written from the page"
type: source
raw: raw/apps/how-swmm6-works-v2026-10-20.md
kind: app-md
author: Robert Dickinson
published: 2026-10-20
ingested: 2026-12-10
tags: [apps, swmm6, openswmm, source-code, film]
drafted_by: Claude (Anthropic), from the published page
reviewed: 2026-12-25
---
**What it is.** A technical summary of Bob's page How SWMM6 Works: an eleven-scene animated film of how the OpenSWMM Engine runs a model, read from its source on the swmm6_rel branch at commit 93421ef (20 October 2026). The page shows no version number; the file uses the date. Raw file: [raw/apps/how-swmm6-works-v2026-10-20.md](../../raw/apps/how-swmm6-works-v2026-10-20.md).

**How it was written. A summary written from the page.** Claude (Anthropic) wrote this file on 10 December 2026 at Bob's request, from the published artifact read in headless Chromium; nothing was run, and Bob has not read it (Q143). The page says Claude read the source, wrote the scenes, narration, essay and the script that re-checks every cited line, on 20 October 2026 at Bob's request.

**Claims worth keeping** (copied from the page)
- Two engines in one repository: src/legacy, the EPA SWMM 5 lineage in C, wrapped as 5.3.0-beta.3, and src/engine, OpenSWMM Engine 6.0.0-alpha.4 in C++20. Counted line by line the new engine is 3.8 times the old: 231,919 lines of C++ against 60,304 of C.
- About a quarter of the new engine is machinery the old never had: the 2D surface with its aquifer, and the finite-volume pipe solver.
- 89 of 89 cited source lines re-read against commit 93421ef by the build script. The engine was not compiled or run.
- No person has reviewed the narration against the source, and nobody from the OpenSWMM team has reviewed it.

**Feeds:** [How SWMM6 Works (page)](../entities/how-swmm6-works.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
