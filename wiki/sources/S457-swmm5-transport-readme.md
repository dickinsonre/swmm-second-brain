---
title: "S457: swmm5-transport, SWMM 5.2.4 with the SWMM4 Transport block as FLOW_ROUTING TRANSPORT (README, v0.1, commit cfe977b)"
type: source
raw: raw/notes/swmm5-transport-readme-2026-12-15.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [swmm5, swmm4, transport, kinematic-wave, routing, engines]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
superseded_by: S494
---
**What it is.** The README of SWMMBobSWMM6/swmm5-transport, v0.1, commit cfe977b (15 December 2026). EPA SWMM 5.2.4 with a fourth routing method, `FLOW_ROUTING TRANSPORT`: the SWMM4 Transport block's conduit solution inside SWMM5, with SWMM5's objects around it. Raw file: [raw/notes/swmm5-transport-readme-2026-12-15.md](../../raw/notes/swmm5-transport-readme-2026-12-15.md).

**How it was written.** Its AI-use section: built with Claude in December 2026 at Bob's request. He chose the problem and supplied the SWMM 4.4H source and the swmm5-kw engine. Claude read the Transport Fortran, wrote `tranrout.c` and its hooks, the SWMM4 build, the harness, networks and scripts, ran them and wrote the README. "No person has yet reviewed the C changes line by line. Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- WebAssembly: `wasm/swmm524tr.wasm`, SHA-256 `ac9b2532`, built with clang 18 for wasm32-wasi, gives `.out` bytes identical to a native musl build in 113 of 113 runs.
- What it restores: SWMM5's KINWAVE kept Transport's continuity equation (weights 0.6 and 0.6) and dropped three things: a full flow corrected every step by the slope of the total head, a conduit that runs to its maximum normal flow and then surcharges, and surcharged water held at the upstream manhole until the pipe can take it.
- Base: swmm5-kw v1.3 (main 8bdb3c0). Change: one new file, `src/solver/tranrout.c`, and hooks in ten others, 12 files, 736 lines added, 2 removed. The KW/SF extension is on by default under TRANSPORT.
- Switch: `FLOW_ROUTING TRANSPORT` (stock EPA stops with ERROR 205), or `;;KW_OPTIONS ROUTING=TRANSPORT` in a KINWAVE file, or `swmm_setTransport(1)` / `KWTRANSPORT=1`.
- Against SWMM 4.4H Transport, eleven networks written both ways: every printed hydrograph NSE 1.0000, peaks within 0.28%, volumes within 0.24%; stock KINWAVE drops to NSE 0.9087, misses peaks by up to 11%, loses 13% of the volume on the surcharge case. Peak storage at the first manhole 1.74E+04 ft³ in both.
- Null effect: with Transport off, `.out` and `.rpt` match swmm5-kw v1.3 byte for byte, 160 runs on 40 networks in four KW/SF settings, 0 differences.
- Corpus: 3,218 DYNWAVE models forced to TRANSPORT; it finishes exactly the 1,782 the KW/SF extension finishes. In the 1,009 where DYNWAVE, KINWAVE and TRANSPORT all finished with flow to an outfall, TRANSPORT keeps routing continuity within 1% in 770 (KINWAVE 699, DYNWAVE 618), floods in 75 against KINWAVE's 394, and lands nearer dynamic wave on outfall volume but not on peaks.
- The app `dist/swmm5-transport.html` runs TRANSPORT, KINWAVE with KW/SF and DYNWAVE in one WebAssembly build; its Verify tab reruns the eleven cases (11 of 11 the same as the native build). The wasm gives identical `.out` bytes to a native musl build in 113 of 113 runs.

**Limits it states.** Transport has no water level: a normal-flow depth stands in for pump curves, regulators and control rules; outfall stages are ignored; pipes never run backwards or under pressure. A surcharged junction keeps its water without limit, so nothing floods. "Use TRANSPORT to reproduce or screen Transport-era work, never where backwater or pressure decides the answer."

**Feeds:** [swmm5-transport](../entities/swmm5-transport.md), [swmm5-kw](../entities/swmm5-kw.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [How far each routing method gets you](../concepts/routing-methods-how-far-each-gets-you.md), [The 1729 corpus](../entities/corpus-1729.md).
