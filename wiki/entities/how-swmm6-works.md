---
title: "How SWMM6 Works (page)"
type: entity
updated: 2026-12-10
sources: [S443]
tags: [apps, swmm6, openswmm, source-code, film]
reviewed: 2026-12-25
---
Bob's page How SWMM6 Works is an eleven-scene film of how the OpenSWMM Engine runs a model, from input text to results, with each scene tied to the source lines behind it. Read from the swmm6_rel branch at commit 93421ef, 20 October 2026. Summary written from the page; Bob has not read it (Q143) [S443](../sources/S443-how-swmm6-works-summary.md).

**What it says about the code.** The repository carries src/legacy (5.3.0-beta.3, C) and src/engine (6.0.0-alpha.4, C++20); the new engine is 231,919 lines against 60,304, 3.8 times the size, and about a quarter of it is the 2D surface, its aquifer and the finite-volume pipe solver [S443](../sources/S443-how-swmm6-works-summary.md).

**What was checked.** 89 of 89 cited lines re-read against the source by the build script. The engine was not compiled or run, and no one from the OpenSWMM team has reviewed the page [S443](../sources/S443-how-swmm6-works-summary.md).

See [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md), [SWMM6 Code House (app)](swmm6-code-house.md).
