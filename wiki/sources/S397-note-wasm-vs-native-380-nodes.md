---
title: "S397: note, a browser build of EPA SWMM 5.2.4 parts from the native build on one of four models"
type: source
raw: raw/notes/wasm-vs-native-swmm524-380-nodes-2026-11-30.md
kind: note
author: Robert Dickinson
published: 2026-11-30
ingested: 2026-12-01
tags: [wasm, verification, swmm5, math-library]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 12/1/2026
---
**What it is.** A note comparing a WebAssembly build of EPA SWMM 5.2.4 with a native build of the same source on four models. Raw file: [raw/notes/wasm-vs-native-swmm524-380-nodes-2026-11-30.md](../../raw/notes/wasm-vs-native-swmm524-380-nodes-2026-11-30.md).

**How it was written.** By Claude (Anthropic), who built both engines, ran the models and wrote the note on 30 November and 1 December 2026 at Bob's direction. "Bob has not yet read this file."

**Claims worth keeping** (copied from the file)
- Builds: tag v5.2.4 (commit 7952ca8), `src/solver/*.c` unchanged. Native: CMake Release with gcc and `-D_FORTIFY_SOURCE=0`. Browser: Emscripten 3.1.6, `-O2`; `swmm5.wasm` 458,824 bytes, SHA-256 05a08940….
- Byte-identical `.out` on three models: `network.inp` (3 junctions), `Hydraulics_72_H&H_Elements.inp` (36), `gate-control-3/model.inp` (110).
- Different on `Hydraulics_380_nodes.inp` (380 junctions, 382 warnings): flow routing continuity -0.516 percent in the browser against -0.078 native; flooding loss 14.720 against 14.629 acre-ft. 381 of 382 links differ by more than 1 percent of their own peak at some instant and 280 by more than 10 percent; worst, link 293, 129 percent. 374 of 383 nodes differ in depth by more than 1 percent; worst, node 9006, 86 percent.
- Two native builds, `-O0` and Release, give identical `.out` files on that model, so the difference comes with the WebAssembly build. The likely cause is the math library, as on the Mirab Test Bench; "that was not tested here": no native build linked against musl was made.
- `don/model.inp` stops in native 5.2.4 with "ERROR 207: duplicate ID name VCL at line 2626 of [CONDUIT] section".

**Checked at ingest.** Not rerun. The note's result fits what [S82](S82-mirab-test-bench-summary.md) found on 59 of 449 models: differences between a native glibc build and the browser, all removed by linking the native build against musl, with 11 of the 59 above 10 percent.

**Feeds:** [WebAssembly builds against native builds](../concepts/wasm-against-native-builds.md).
