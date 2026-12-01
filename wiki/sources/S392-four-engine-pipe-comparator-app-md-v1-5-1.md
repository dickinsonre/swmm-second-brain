---
title: "S392: Four-Engine Pipe Comparator, app .md (v1.5.1)"
type: source
raw: raw/apps/four-engine-pipe-comparator-v1.5.1.md
kind: app-md
author: Robert Dickinson
published: 2026-11-21
ingested: 2026-12-01
tags: [apps, hec-ras, icm, swmm5, swmm6, pressurization]
drafted_by: Claude (Anthropic), with the app
reviewed: 12/1/2026
---
**What it is.** The technical summary of the app Four-Engine Pipe Comparator, version 1.5.1. It replaces [S378](S378-four-engine-pipe-comparator-app-md.md) (version 1.5.0) as the current source for the app. Raw file: [raw/apps/four-engine-pipe-comparator-v1.5.1.md](../../raw/apps/four-engine-pipe-comparator-v1.5.1.md).

**How it was written.** As for 1.5.0 [S378](S378-four-engine-pipe-comparator-app-md.md): the app ships this file, and its AI-use section says Claude (Anthropic) wrote all page code, the four test suites, the build scripts, the Doc essay, every figure and the file.

**Claims worth keeping** (copied from the file)
- The one change, 1.5.1 (2026-11-21): "Opens dark whatever the device setting; the Benchmark System tab fits a 390 px phone screen (its two-column grids could not shrink below their widest line). Nothing that computes changed."
- Every other line is as in 1.5.0, so the numbers of [S378](S378-four-engine-pipe-comparator-app-md.md) stand: on a 3 ft pipe, 330 ft long, at 3 ft/s and Cr 0.75, SWMM5 SLOT 2.75 s, SWMM5 EXTRAN 14.72 s, ICM 5 to 60 s, HEC-RAS 82.5 s, SWMM6 FV substep 0.400 s; 204 checks in four suites; complexity 52.9 (the shipped .html alone 47.7).

**Limits it states.** Unchanged from 1.5.0: no engine has run inside the page, and the finite volume cost figures are quoted from upstream, not measured [S378](S378-four-engine-pipe-comparator-app-md.md).

**Checked at ingest.** Compared line by line with the 1.5.0 file: the version, the date and one change entry differ; nothing else. The `links:` line still names no Netlify address ("none recorded").

**Feeds:** [Four-Engine Pipe Comparator (app)](../entities/four-engine-pipe-comparator.md).
