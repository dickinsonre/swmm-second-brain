---
title: "S438: SWMM5 QA/QC Explorer, app .md (v1.0.0)"
type: source
raw: raw/apps/swmm5-qaqc-explorer-v1.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-20
ingested: 2026-12-10
tags: [apps, swmm5, swmm6, dynamic-wave, output, verification, wasm]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app SWMM5 QA/QC Explorer, version 1.0.0 of 20 November 2026. The page runs two WebAssembly engines from github.com/SWMMBobSWMM6/swmm5-qaqc that write the dynamic wave solver's own intermediate values into the binary output file. Raw file: [raw/apps/swmm5-qaqc-explorer-v1.0.0.md](../../raw/apps/swmm5-qaqc-explorer-v1.0.0.md).

**How it was written.** The app ships this file (the copy embedded in the page, taken unchanged on 10 December 2026). Its AI-use section says Claude (Claude Fable 5.2) read four files of Bob's 2017 source, wrote the capture and output code for both engines, built them, wrote the readers, tests, page and text, and ran every check; Bob said the solver, not the app, must compute the variables. "No one has reviewed the C or C++ changes ... 112 of the 130 variables have no independent check."

**Claims worth keeping** (copied from the file)
- 130 extra variables in the SWMM5 engine (67 link, 20 node, 37 subcatchment, 6 system), from EPA 5.2.4 at commit 7952ca8; 87 of the same list in the SWMM6 engine (OpenSWMM 6.0.0-alpha.4, swmm6_rel da2b248). The variable list is Bob's SWMM5.013_QAQC build (2016 to 2017, with parts from CDM in 2006).
- The flow update captured from dwflow.c: q = (qOld - dq2 + dq3 + dq4 + dq6) / (1 + dq1 + dq5). The solver never reads the captured slots; every changed engine line is tagged `QAQC:`.
- Null effect on 113 BatchSWMMRunner models (10 stop with an input error): with the extra output off, the .out is byte-identical to stock in 113 of 113 (SWMM5 native and WebAssembly, SWMM6 native); with it on, the report is identical in 113 of 113 and the standard values bit-identical in 103 of 103 (160,591,429 values for SWMM5, 160,599,317 for SWMM6).
- Four identities hold with 0 failures on 10,085,911 to 10,162,934 link-periods per engine and build.
- SWMM5 against SWMM6 on 5,576,520 link-periods in 64 models with bit-identical standard results: 50 of 67 link variables agree on at least 99.9%; lowest LINK_W1 94.66%, LINK_TS 98.28%.
- Worked example, Demo_extran1, link 1600 at 01:45: rebuilt flow 71.9851 cfs equals LINK_VENANT 71.9851 cfs; largest residual on that link over 480 periods 0.00004 cfs.
- Not shown: that the 5.2.4 solver is right; 112 of the 130 variables; that each definition matches the 2017 build (LINK_AKON, LINK_UP_N_AREA, LINK_DN_N_AREA and LINK_SWMM3/4/5 are the port's reading); the cause of the routing-step difference between the engines.

**Feeds:** [SWMM5 QA/QC Explorer (app)](../entities/swmm5-qaqc-explorer.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
