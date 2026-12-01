# A WebAssembly build of EPA SWMM 5.2.4 matched the native build on three of four models and parted from it on Hydraulics_380_nodes.inp

**Status:** working
**Date:** 2026-11-30

## The idea
On 30 November 2026 Claude built EPA SWMM 5.2.4 for the browser and compared it with a native build of the same source on four models. Three gave byte-identical `.out` files. The fourth, `Hydraulics_380_nodes.inp` from Bob's corpus (380 junctions, 382 warnings, heavy flooding), did not, and not by a little: its flow routing continuity error is -0.516 percent in the browser build against -0.078 percent native. Two native builds at different optimization levels agree exactly, so the difference comes with the WebAssembly build, not with the compiler's optimizer. The most likely cause is the C math library, as the Mirab Test Bench found on 59 other models; that was not tested here.

| Model | Junctions | Browser `.out` against native |
|---|---:|---|
| `network.inp` (the OpenSWMM workbench's 1D example) | 3 | byte-identical; reports identical apart from clock lines |
| `Hydraulics_72_H&H_Elements.inp` | 36 | byte-identical (27.6 s in the browser, 24.7 s native) |
| `gate-control-3/model.inp` (OpenSWMM benchmark corpus, OWA update v5.1.11) | 110 | byte-identical (2.2 s, 2.1 s) |
| `Hydraulics_380_nodes.inp` | 380 | different (below) |

A fifth model, `don/model.inp`, stops in native 5.2.4 with "ERROR 207: duplicate ID name VCL at line 2626 of [CONDUIT] section" and was left out.

**Hydraulics_380_nodes.inp, flow routing continuity (acre-feet)**

| | Native | Browser |
|---|---:|---|
| External outflow | 4.596 | 4.595 |
| Flooding loss | 14.629 | 14.720 |
| Final stored volume | 1.979 | 1.979 |
| Continuity error (%) | -0.078 | -0.516 |

Measured over the whole `.out`, as the largest difference at any instant divided by the element's own peak, with a 1 L/s (0.0353 cfs) floor: 381 of 382 links differ by more than 1 percent and 280 by more than 10 percent; the worst, link 293, by 129 percent (peaks 0.861 and 0.597 cfs). 374 of 383 nodes differ in depth by more than 1 percent and 110 by more than 10 percent; the worst, node 9006, by 86 percent.

## Proof / from scratch
- Source: USEPA/Stormwater-Management-Model, tag v5.2.4 (commit 7952ca8), `src/solver/*.c` unchanged.
- Native: CMake Release build with gcc, with `-U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0` (5.2.4 aborts in `realpath` under modern glibc otherwise). A second native build with `-O0` gave a `.out` identical to the Release build on the 380-node model (0 of 382 links differ), and the Release build run twice gave identical files.
- Browser: Emscripten 3.1.6, `-O2`, `MODULARIZE`, `EXPORT_ES6`; `swmm5.wasm` 458,824 bytes, SHA-256 05a08940105e666f58392bd62e97f661acd9c839f2355f5f09462e39dda72c25. The same `.wasm` run in Node and in a browser page gave the same `.out`.
- Comparison: both `.out` files read with OpenSWMM's `OutputReader`; every link's flow and every node's depth at every report step.
- Not done: a native build linked against musl, the test that settled the 59 models of the Mirab Test Bench.
- How this note was made: Claude (Anthropic's AI model) built both engines, ran the models and wrote this note on 30 November and 1 December 2026, at Bob's direction. Bob has not yet read this file.

## Links
- [openswmm-workbench-findings-2026-11-30.md](./openswmm-workbench-findings-2026-11-30.md): the session this came from
- The Mirab Test Bench's result: 59 of 449 models differ between a native glibc build and the browser, and all 59 match once the native build is linked against musl
