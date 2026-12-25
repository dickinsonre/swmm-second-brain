---
title: "S494: swmm5-transport on swmm5-kw 1.3.1 (README, commit 402c268)"
type: source
raw: raw/notes/swmm5-transport-readme-2026-12-24.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-24
ingested: 2026-12-24
tags: [swmm5, swmm4, transport, kinematic-wave, routing, engines, wasm]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-transport after its base engine moved from swmm5-kw v1.3 to v1.3.1, main at commit 402c268. It replaces the README of 15 December [S457](S457-swmm5-transport-readme.md). Raw file: [raw/notes/swmm5-transport-readme-2026-12-24.md](../../raw/notes/swmm5-transport-readme-2026-12-24.md).

**How it was written.** Its AI-use section: built with Claude in December 2026 at Bob's request. Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file; only what differs from S457)
- Base: swmm5-kw v1.3.1 (main 3af4437). The Transport change is still one new file, `src/solver/tranrout.c`, and hooks in ten others: 12 files, 736 lines added, 2 removed.
- v1.3.1 corrects one opt-in option, ENVELOPE: for an inflow between full flow and maximum flow it takes the inlet area on the rising limb of Q(A), as TRANSPORT already did (finding F-T1).
- Old engine against new on 73 networks: with ENVELOPE off, 0 of 292 `.out` files differ; under TRANSPORT, with ENVELOPE off or on, 0 of 146; with ENVELOPE on under the KW/SF extension, 17 of 73 change.
- Against SWMM 4.4H every score in `results/transport_harness.json` came out the same.
- WebAssembly: `wasm/swmm524tr.wasm`, SHA-256 `dc4f5523`, clang 18 for wasm32-wasi, gives `.out` bytes identical to a native musl build in 292 of 292 runs.

**Limits it states.** The corpus runs did not use ENVELOPE and were not repeated.

**Feeds:** [swmm5-transport](../entities/swmm5-transport.md), [WASM engine register](../engine-register.md).
