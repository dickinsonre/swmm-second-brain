---
title: "S487: Ommatidia Flyover, app .md (v1.4.2)"
type: source
raw: raw/apps/ommatidia-flyover-v1.4.2.md
kind: app-md
author: Robert Dickinson
published: 2026-12-19
ingested: 2026-12-23
tags: [apps, swmm5, out-reader, storms]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The app's own technical summary, version 1.4.2 of 19 December 2026. The Doc tab was rebuilt; `ommatidia.js` and the engine did not change from 1.4.1. Raw file: [raw/apps/ommatidia-flyover-v1.4.2.md](../../raw/apps/ommatidia-flyover-v1.4.2.md).

**How it was written.** Claude built the app and wrote this text under Bob's direction. Its commit says it was written from the build's source and test results. Every check it lists is mechanical; no person has checked it. Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Ommatidia Town, a synthetic town, in EPA SWMM 5.2.4, with 2.7 in of rain both ways. A storm that walks to the outfall gives a 766 cfs peak, 46 flooded nodes and 1.2 ac-ft of flood volume. The same rain at once gives 876 cfs, 147 nodes and 14.5 ac-ft.
- Continuity on the town: −0.04 % runoff, 0.21 % routing.
- The .out reader matched 8,875,800 values from four models with 0 wrong; 31 of 31 regression cases pass, 0 on version 1.3.
- Steering: the track reaches 10 of 13 trunk pipes within 4 minutes of their peaks.
- Complexity index 60.6 (HydroCouple = 100).
- The live address is https://ommatidia-flyover.netlify.app.

**Limits it states.** The town is uncalibrated and has no dry-weather flow. Between saved reports the app draws a straight line SWMM never computed. A .out from another storm on the same network passes its check with no warning. The page states no license.

**Supersedes** [S359](S359-ommatidia-flyover-summary.md) (v1.4.1, written from the page) as the current summary.

**Feeds:** [Ommatidia Flyover (app)](../entities/ommatidia-flyover.md).
