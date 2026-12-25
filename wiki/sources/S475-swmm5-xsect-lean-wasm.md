---
title: "S475: EPA SWMM 5.2.4 in WebAssembly, stock and with the 25 test fixes (14 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-wasm-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [swmm5, wasm, patches, verification]
drafted_by: Claude (Anthropic), per its AI-use line
reviewed: 2026-12-25
---
**What it is.** `wasm/README.md` in dickinsonre/swmm5-xsect-lean (14 December 2026): stock and patched EPA SWMM 5.2.4 built for WASI with zig 0.13, a loader, and a one-file side-by-side page. Raw file: [raw/notes/swmm5-xsect-lean-wasm-readme-2026-12-14.md](../../raw/notes/swmm5-xsect-lean-wasm-readme-2026-12-14.md).

**How it was written.** "AI use: Claude (Anthropic) wrote the patches, the build, the loader and the page." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- `swmm524_stock.wasm` and `swmm524_fixed.wasm`, 661 KB each; `swmm524-stock-vs-fixed.html` embeds both.
- 72 runs (36 corpus models × both engines) gave `.out` files byte-identical to native Linux builds with 17 patches. With 25 patches, 3 of 4 further decks; EPA's High_Low_Flow, with 59% of its steps not converging, differs in 14 stored values for both builds and gives the same continuity.
- "Identity is not guaranteed: WebAssembly's math library can round the last bit differently from glibc." On XPSWMM/2E-v1 stock gives −23.602% native and −23.605% in WebAssembly.
- WASI, not Emscripten, because the Emscripten SDK could not be downloaded in the session; `mkstemp`, `realpath` and `ctime` needed stand-ins.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [WebAssembly against native builds](../concepts/wasm-against-native-builds.md).
