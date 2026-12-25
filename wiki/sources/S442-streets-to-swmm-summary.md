---
title: "S442: Streets to SWMM, summary written from the page (v0.9.4)"
type: source
raw: raw/apps/streets-to-swmm-v0.9.4.md
kind: app-md
author: Robert Dickinson
published: 2026-12-05
ingested: 2026-12-10
tags: [apps, swmm5, generators, openstreetmap, si-units, wasm]
drafted_by: Claude (Anthropic), from the published page
reviewed: 2026-12-25
---
**What it is.** A technical summary of Bob's app Streets to SWMM, version 0.9.4 (generator 0.9.2), built 5 December 2026. The app lays a storm-drain network under the OpenStreetMap streets of a square window in a city, sizes it, writes an EPA SWMM5 input file and runs it on EPA SWMM 5.2.4 in WebAssembly. Units are SI. Raw file: [raw/apps/streets-to-swmm-v0.9.4.md](../../raw/apps/streets-to-swmm-v0.9.4.md).

**How it was written. A summary written from the page.** The page ships no technical summary. Claude (Anthropic) wrote this file on 10 December 2026 at Bob's request, from the published artifact read in headless Chromium; nothing was run, and Bob has not read it (Q143). The page itself says Claude wrote all of the app's code and text on 5 December 2026 under Bob's direction, and that checks so far are by machine only.

**Claims worth keeping** (copied from the page; US units ours)
- The rules: a pipe under every street, a manhole at every junction (nodes closer than 15 m merged, one about every 120 m on long blocks), a subcatchment around every manhole (the part of the window nearer to it than to any other, so they cannot overlap), outfalls within 150 m of water and at least 450 m apart. Rational-method flows, Manning diameters for a pipe just full, slopes no flatter than a 0.6 m/s self-cleansing rule; pipes never get smaller downstream.
- Checks run 5 December 2026: Astana 395 manholes, 395 pipes, 8 outfalls; window 437.720 ha (1,081.6 ac, ours) equal to the sum of subcatchment polygons; 0 of 4,000 random points inside two polygons; continuity -0.02% runoff and -0.031% routing; 0 manholes flooded. Singapore 368 / 368 / 4; 165.760 ha (409.6 ac, ours); continuity -0.074% and -0.007%; 14 manholes flooded.
- The results reader, a JavaScript port of the Python reader in SWMMBobSWMM6/swmm-run-record-repo, agreed with it on 91 series (6,552 values, exactly).
- The elevation-file loader, on 10 test files of known tilted planes: within 0.9 cm at 750 points; projection maths within 0.68 mm of PROJ.
- Not shown: where the real pipes are (no generated pipe compared with any city's records); real ground levels (in Astana the tiles put the ground at or below river level under two dozen streets); real flood risk (storm depths are placeholders of roughly 10-year size). The page calls itself an early build, without a Doc tab yet.

**Feeds:** [Streets to SWMM (app)](../entities/streets-to-swmm.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
