---
title: "S437: SWMM5 Rain Cast, app .md (v1.0.0)"
type: source
raw: raw/apps/swmm5-rain-cast-v1.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-09
ingested: 2026-12-10
tags: [apps, swmm5, wasm, farcaster, flooding]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app SWMM5 Rain Cast, version 1.0.0 of 9 December 2026: EPA SWMM 5.2.4, compiled to WebAssembly, inside a Farcaster mini app built from vrnvrn's farcaster-miniapp-starter. Netlify: https://swmm5-rain-cast.netlify.app. Raw file: [raw/apps/swmm5-rain-cast-v1.0.0.md](../../raw/apps/swmm5-rain-cast-v1.0.0.md). Its `file:` line names "index.html (Next.js static export of a Farcaster mini app) + engine/swmm5.wasm".

**How it was written.** The app ships this file; it was taken unchanged from the artifact on 10 December 2026. Its AI-use section says Claude designed the model, compiled the engine, wrote the wrapper, screens and figures, ran the storm sweep and the native comparison, and drafted the essay and this file; Bob asked for a SWMM5 mini app where someone moves the rain and casts the result. "No person has yet reviewed the model's parameters as a design."

**Claims worth keeping** (copied from the file; US units ours)
- The model: 10 ha (24.7 ac), five subcatchments, four circular pipes of 0.45 to 0.90 m, one free outfall; SI (FLOW_UNITS CMS); DYNWAVE at a 5 s routing step; ALLOW_PONDING NO. Rain is a 1-minute intensity series, even or a triangle peaking at 0.375 of the duration at twice the average.
- 50 mm (1.97 in, ours) in 60 min, even: peak 1.13 m³/s (39.9 cfs, ours), flooding 142 m³ (5,015 ft³, ours), at J1 only. Peaked: 1.32 m³/s (46.6 cfs, ours) at minute 27, flooding 587 m³ (20,730 ft³, ours). 40 mm even floods nothing; 40 mm peaked floods 160 m³.
- WebAssembly against a native gcc build of the same 5.2.4 source on six storms: 0 differing report lines of 1,372 (clock-time lines excluded).
- 15 of 15 build checks pass; worst continuity over a 22-storm sweep: routing 0.12%, runoff 0.05%. Complexity index 55.1 on hand-written source.
- Not shown: the network is invented; flood water leaves the model (no ponding, no 2D); the storms are blocks and triangles with no return period; one gauge; the manifest for the Netlify address was not yet signed.

**Feeds:** [SWMM5 Rain Cast (app)](../entities/swmm5-rain-cast.md), [WebAssembly builds against native builds](../concepts/wasm-against-native-builds.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
