---
title: "S396: note, five findings in Caleb Buahin's OpenSWMM workbench"
type: source
raw: raw/notes/openswmm-workbench-findings-2026-11-30.md
kind: note
author: Robert Dickinson
published: 2026-11-30
ingested: 2026-12-01
tags: [swmm6, openswmm, apps, verification, bellinge, 2d]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 12/1/2026
---
**What it is.** A note on the browser workbench that Caleb Buahin published for OpenSWMM at https://www.hydrocouple.org/openswmm/, read at commit 3d00869 (29 November 2026) of the site repository HydroCouple/hydrocouple.github.io. It records what a run of the Bellinge example, a read of its report and a read of the code found. Raw file: [raw/notes/openswmm-workbench-findings-2026-11-30.md](../../raw/notes/openswmm-workbench-findings-2026-11-30.md).

**How it was written.** By Claude (Anthropic), who ran the page in headless Chrome, read the report and the code, and wrote the note on 30 November and 1 December 2026 at Bob's direction. "Bob has not yet read this file." The note says Bob passed the findings to Caleb, and that Bob said so on 1 December 2026. The findings come from runs; none has been confirmed by Caleb in a source here.

**Claims worth keeping** (copied from the file)
- The Bellinge example's two rain gages carry a scale factor of 30 (`rg5425 ... MM * 30`), and the report lists them under "Rainfall Scaling Factors". Total precipitation 616.630 mm (24.28 in) against 20.554 mm (0.81 in) from the gage file for 03:00 to 09:00 on 29 June 2012 (19.400 and 23.601 mm at the two gages). The 2D rainfall volume, 22,313,705.42 m3 (18,090 acre-ft), over the 34.89 km2 (13.47 mi2) mesh is 639.5 mm; the deepest legend class is 8.87+ m (29.1 ft). Neither the README nor the example card mentions the factor; "It may be deliberate".
- A startup bug: with "Show at startup" unchecked and a project kept in the browser, a reload throws `Cannot access 'attrQueued' before initialization` and stays at "Opening example…". The note quotes `app.mjs` line 1613, `if (welcomePref === "never") await openDefault();`, and lines 1773 to 1774, `let attrToken = 0, attrQueued = false;`. Moving the startup decision to the end of `app.mjs` removes the error, and the workbench's `tests/browser.mjs` still passes.
- Dark mode: the deepest depth class, #0d366b, against the dry mesh's dark navy measured at (31, 60, 86), contrast 1.05:1. Light mode is fine.
- "2D rainfall: inverse-distance fallback used for 27628 cells outside the gage hull or with degenerate weights": with two gages, no cell gets natural-neighbour weights.
- The workbench's `OutputReader` read an EPA SWMM 5.2.4 `.out` for `examples/network.inp`: J1 maximum depth 0.5201 ft against the report's 0.52; C1 peak 4.2955 cfs against 4.38, the `.out` holding 5-minute report steps.
- The Bellinge run, 6 hours on 27,628 cells, took about 5 minutes (312 s) on two CPU cores with no GPU; 83,306 internal steps, average 0.2593 s.

**Checked at ingest.** Our arithmetic: 616.630 / 30 = 20.554 mm; the gage depths 19.400 and 23.601 mm bracket it, as an area-weighted mean of the two must. 22,313,705.42 / 34,892,436 m2 = 0.6395 m. Conversions: 616.630 mm = 24.28 in; 20.554 mm = 0.81 in; 22,313,705 m3 = 18,090 acre-ft; 8.87 m = 29.1 ft. The 1.05:1 contrast and the timings are the note's measurements and were not rerun.

**Feeds:** [OpenSWMM workbench (Caleb Buahin's app)](../entities/openswmm-workbench.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Bellinge (app)](../entities/bellinge-app.md).
