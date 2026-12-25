---
title: "S450: Kleinian SWMM, technical summary (app .md, v1.7.0)"
type: source
raw: raw/apps/kleinian-swmm-v1.7.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-04
ingested: 2026-12-19
tags: [apps, swmm5, generators, kinematic-wave, wasm]
drafted_by: Claude (Anthropic), 4 December 2026, from the v1.7.0 page and its test runs
reviewed: 2026-12-25
---
**What it is.** The technical summary of Kleinian SWMM version 1.7.0, 4 December 2026. The app grows a storm sewer from a Kleinian (Schottky) group, or from a finite group read mod p, and runs it in the page on EPA SWMM 5.2.4 with the KW/SF extension, compiled to WebAssembly. Version 1.7.0 changes only the engine and the Your model checks: it carries swmm5-kw engine v1.2 in place of v1.1, and adds a switch, Conduits drawn uphill (Stock or Reverse). Raw file: [raw/apps/kleinian-swmm-v1.7.0.md](../../raw/apps/kleinian-swmm-v1.7.0.md). It follows [S227](S227-kleinian-swmm-summary.md), the summary of 1.6.1.

**How it was written.** Claude (Anthropic) wrote the file on 4 December 2026 from the v1.7.0 build and the test runs it lists. Unlike S227, it ships with the app and reports runs. The file says Claude wrote all of the code, swapped in engine v1.2 the same day at Bob's request, and that no person has reviewed the v1.7.0 changes. The checks are mechanical, run in headless Chromium with `test_v17.js`.

**Claims worth keeping** (copied from the file)
- Engine: EPA SWMM 5.2.4 plus the KW/SF extension v1.2 (`kwmod.c`), github.com/SWMMBobSWMM6/swmm5-kw commit 074276c; wasm32-wasi build of 857,943 bytes, sha256 da1db78e.
- `swmm_setKwReverse(1)` reverses every adverse conduit as dynamic wave does; flow is then reported negative in the drawn direction. Page default: Stock (ERROR 115).
- At a junction whose outlets include weirs, orifices or outlets (no pumps, no DUMMY links), engine v1.2 finds one common level by bisection; each conduit flows at normal flow capped at full, each regulator by SWMM5's own equation. The same rule is used under Head, Capacity and Area, "Bob's decision of 4 December 2026".
- Null effect: the default Pearl necklace under DYNWAVE, KINWAVE and STEADY gives `.out` files byte-identical between 1.6.1 and 1.7.0 (49,291 bytes each).
- Page against native: 13 models in 5 settings, 65 runs; every `.out` the page wrote is byte-identical to the native musl build of the same source on the same .inp, 65 of 65.
- The page's predicted ERROR codes (133, 139, 115) equal the engine's in 65 of 65 runs.
- OWA models forced to kinematic wave, musl/wasm numbers: user2 at Head, loops, reverse: routing continuity +15.372 %, peak system outflow 1,670.5 cfs; user2 at Capacity: +15.278 %, 1,671.0 cfs; user5 at Head: -0.51 %, 2,653.2 cfs; user5 at Capacity: -0.396 %, 2,901.8 cfs; user4 at Head, loops, no reverse: +0.254 %, 142.3 cfs.
- Positive continuity means water lost. user2's loss is stock 5.2.4 behaviour at its small storage units, swmm5-kw finding F4.

**Limits it states.** A reversed conduit is right for a pipe drawn backwards; where a bed really rises, kinematic wave carries water uphill and the run still finishes (user2 `TW01210`, `TW01230`; user5 `704chan`). Kinematic wave does not match dynamic wave on user2 and user5. The Doc tab's figures are from 1.6.1 and earlier, and the essay predates Bob's newer Doc standard. The engine's own gates were not rerun for this page.

**Checked at ingest.** user2 at Head with reversal is +15.372 % here and 15.415 % in [S431](S431-quiet-failure-app-md-v1-2-0.md), which ran the same engine v1.2 (074276c); the two sources do not say why they differ (Q148). The front matter names commit 074276c for the engine and the reproduction steps name ef8765f; both are recorded as written.

**Feeds:** [Kleinian SWMM (app)](../entities/kleinian-swmm.md), [swmm5-kw](../entities/swmm5-kw.md).
