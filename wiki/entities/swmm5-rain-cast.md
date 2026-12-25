---
title: "SWMM5 Rain Cast (app)"
type: entity
updated: 2026-12-10
sources: [S437]
tags: [apps, swmm5, wasm, farcaster, flooding]
reviewed: 2026-12-25
---
Bob's app SWMM5 Rain Cast runs EPA SWMM 5.2.4, compiled to WebAssembly, inside a Farcaster mini app: pick a rain depth, a duration and a shape, and a 10 ha (24.7 ac, ours) network shows when it floods; then cast the result with a link that reopens the storm. Version 1.0.0, 9 December 2026, at https://swmm5-rain-cast.netlify.app [S437](../sources/S437-swmm5-rain-cast-app-md-v1-0-0.md).

**What it shows.** 50 mm (1.97 in, ours) in an hour floods 142 m³ (5,015 ft³, ours) when it falls evenly and 587 m³ (20,730 ft³, ours) when it peaks; 40 mm floods nothing evenly and 160 m³ peaked [S437](../sources/S437-swmm5-rain-cast-app-md-v1-0-0.md).

**What was checked.** The WebAssembly engine's report matched a native gcc build of the same 5.2.4 source line for line on six storms (0 of 1,372 lines differ); worst continuity over a 22-storm sweep 0.12% routing and 0.05% runoff [S437](../sources/S437-swmm5-rain-cast-app-md-v1-0-0.md).

**What it does not show.** The network is invented; water that leaves a manhole is counted and then lost, since ponding is off and there is no 2D surface; the storms carry no return period [S437](../sources/S437-swmm5-rain-cast-app-md-v1-0-0.md).

See [WebAssembly builds against native builds](../concepts/wasm-against-native-builds.md).
