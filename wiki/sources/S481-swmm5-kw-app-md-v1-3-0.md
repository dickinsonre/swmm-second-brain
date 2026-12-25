---
title: "S481: swmm5-kw app, technical summary v1.3.0 (engine v1.3.1)"
type: source
raw: raw/apps/swmm5-kw-v1.3.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-04
ingested: 2026-12-19
tags: [apps, swmm5, kinematic-wave, steady-flow, engines]
drafted_by: Claude (Anthropic), Opus 5.5, from the v1.3 build and its test runs, updated for v1.3.1
reviewed: 2026-12-25
---
**What it is.** The app's own technical summary, shipped in the repository as `dist/swmm5-kw.md`; front matter version 1.3.0, date 2026-12-04, engine "v1.3.1". It runs a model three ways in the browser: stock EPA 5.2.4, swmm5-kw and stock dynamic wave. Raw file: [raw/apps/swmm5-kw-v1.3.0.md](../../raw/apps/swmm5-kw-v1.3.0.md).

**How it was written.** Its front matter: "this summary was written by Claude from the v1.3 build and its test runs, and updated for v1.3.1." "No person has reviewed the v1.3 or v1.3.1 changes." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Eleven option bits: INLET 1, ENVELOPE 2, AREA_GATE 4, DUMMY 8, FLAT 16, LOOP_SCOPE 32, WEIGHTED_CUTS 64, AITKEN 128, STRICT_KW 256, KW_STORAGE 512, HGL_CHECK 1024.
- STRICT_KW + KW_STORAGE: 0.000% on 18 of 20 kinematic-wave test networks, largest |error| 0.003%.
- v1.3 with no v1.3 option against v1.2: 830 run pairs on 29 networks, 828 identical; the other 2 are OWA user2 under STEADY with AREA, where the v1.2.1 fix applies (flooding 34.25 → 16.19 ac-ft).
- FLAT on the what-if pass: of 1,054 models stopped by an adverse conduit, FLAT runs 996 with reversal off; 662 of them within 1%.
- Wasm against native musl: 287 of 287 `.out` byte-identical.
- What it does not show: no backwater; STRICT_KW's timing; the v1.3 options on real networks; FLAT's 10 ft and 0.001 "Claude's choices, unconfirmed"; no person has reviewed the C.

**Inside the file.** The front matter says version 1.3.0 of 4 December; the Changes list has 1.3.1 (15 December) and two entries numbered 1.3.0, dated 11 December and 4 December (Q157).

**Supersedes** [S195](S195-swmm5-kw-summary.md) (v1.1) as the current summary.

**Feeds:** [swmm5-kw](../entities/swmm5-kw.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md).
