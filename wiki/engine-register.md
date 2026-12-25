---
title: WASM engine register
type: synthesis
updated: 2026-12-24
reviewed: 2026-12-25
---
Every WebAssembly engine this wiki or a public repository holds, one row per compiled file. Written by `tools/engines.py`; never edited by hand. The same rows, with the full hashes and file paths, are in [engines.csv](../engines.csv). The same engines by repository: [Engine repositories](engine-repositories.md).

**Counts.** 85 compiled files: 36 sit in a public repository and 73 are tied to an app. 11 are used by more than one app. 25 apps speak of a WebAssembly engine without saying which file it is. GitHub was read on 2026-12-24.

**How to read it.** The fingerprint is the first eight characters of the SHA-256. "(script)" means the source gives the hash of the script the engine is packed in, not of the .wasm inside, so a (script) row and another row can be the same engine. "(its repository)" after an app means the file is in that app's repository but its summary does not name the file. "(worked out)" means the summary says where the engine came from and the file there was hashed; the evidence is in `tools/engine_links.tsv`. "Reports" is the version text found inside a file that no source names. "No change named" means the source names no change to EPA's solver; it is not a finding that there is none. A check is quoted from its source and was not rerun. What the checks mean: [WebAssembly builds against native builds](concepts/wasm-against-native-builds.md).

**To look at.**

- dickinsonre/EPANET-SWMM5-Generate holds `artifacts/epanet-swmm-generator/public/js.wasm`, a version that SWMMEnablement/SWMM-Lego-Model replaced in its own copy on 2026-03-17.
- dickinsonre/SWMM-Filebase holds `client/public/swmm/js.wasm`, a version that SWMMEnablement/SWMM-Lego-Model replaced in its own copy on 2026-03-17.
- dickinsonre/swmm-js holds `emscripten/src/js.wasm`, `js.wasm`, `src/js.wasm`, a version that SWMMEnablement/SWMM-Lego-Model replaced in its own copy on 2026-03-17.
- OpenSWMM 6 moves daily. On 2026-12-23 its release branch `swmm6_rel` stood at `b72961d`; the "behind" figures count its commits since each build.

## EPA SWMM 5, no change named

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `4602e507` (script) | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md), [Collatz Wave Maker](sources/S327-collatz-wave-maker-summary.md), [Cymatic Synapse Generator](sources/S283-cymatic-synapse-generator-summary.md), [Forma × SWMM6](sources/S282-forma-swmm6-summary.md), [Four Ways to K](sources/S386-four-ways-to-k-summary-v1-0-1.md), [Legacy SWMM Converter](sources/S322-legacy-swmm-converter-summary.md), [Non-Prismatic Channel Lab](sources/S240-non-prismatic-channel-lab-summary.md), [Ommatidia Flyover](sources/S487-ommatidia-flyover-app-md-v1-4-2.md), [Seven SWMM Engines](sources/S199-seven-swmm-engines-summary.md), [SWMM Front Door](sources/S307-swmm-front-door-summary.md), [SWMM Inlet Library](sources/S234-swmm-inlet-library-summary.md), [SWMM5 Code House](sources/S68-swmm5-code-house-app-md.md) | 75 of 78 corpus models identical to the stored native output [S68](sources/S68-swmm5-code-house-app-md.md) |
| `56d9191b` | EPA SWMM 5.2.4 |  | [SWMMBobSWMM6/swmm5-cplus](https://github.com/SWMMBobSWMM6/swmm5-cplus/blob/9121a53e31720a91d31ccceb0a2ceca91176ff56/dist/swmm5-cplus.html), [SWMMBobSWMM6/swmm5-rust](https://github.com/SWMMBobSWMM6/swmm5-rust/blob/c2af2d321ad5c8c5b9ed714dbb97e4c94ce563fe/dist/swmm5-rust.html) | [SWMM Engine Map](sources/S263-swmm-engine-map-summary.md) (worked out), [swmm5-cplus](../raw/apps/swmm5-cplus-v2026.11.21.md) (worked out), [swmm5-rust](../raw/apps/swmm5-rust.md) |  |
| `caa1a50a` | EPA SWMM 5.2.4 | Emscripten 3.1.51 | [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner/blob/b793404bfce8894e3fd05a4af6d6277f95baa387/client/public/wasm/swmm5.wasm) | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository), [SWMM Run Supervisor](sources/S217-swmm-run-supervisor-summary.md) (worked out), [SWMM6 Shoebox](sources/S285-swmm6-shoebox-summary.md) (worked out) |  |
| `333b09c2` | EPA SWMM 5.2.2 (npm @fileops/swmm-wasm-web 0.0.4) |  |  | [Agent Relay](sources/S289-agent-relay-app-md.md) (worked out), [Seven Studies for SWMM](sources/S291-seven-studies-swmm-app-md.md) (worked out) | 216,840 series values, largest difference from native 5.2.4: 0 [S291](sources/S291-seven-studies-swmm-app-md.md) |
| `9714657c` | EPA SWMM 5.2.4 | wasm32-wasi | [SWMMBobSWMM6/swmm5-kw](https://github.com/SWMMBobSWMM6/swmm5-kw/blob/3af4437c9937c78c2e657667accdec528bf97c4d/wasm/swmm524.wasm), [SWMMBobSWMM6/swmm5-transport](https://github.com/SWMMBobSWMM6/swmm5-transport/blob/402c2689c9c5327ad34f7d0eddfc05e66fe0e673/wasm/swmm524.wasm) | [Rule 110 in SWMM5](sources/S229-rule110-swmm5-summary.md), [swmm5-kw](sources/S481-swmm5-kw-app-md-v1-3-0.md) | 23 of 23 .out files byte-identical to native [S479](sources/S479-swmm5-kw-readme-2026-12-15.md) |
| `5847388b` | EPA SWMM (unpatched control) 5.2.4 |  |  | [Under Load](sources/S77-under-load-app-md.md) |  |
| `0225fd30` | EPA SWMM 5.2.4 | clang 18 |  | [People as Pollutants](sources/S83-people-as-pollutants-summary.md) |  |
| `280e2090` | EPA SWMM 5.2.4 | zig 0.17.1 |  | [SWMM5 Rain Cast](sources/S437-swmm5-rain-cast-app-md-v1-0-0.md) | 0 differing report lines of 1,372 on six storms [S437](sources/S437-swmm5-rain-cast-app-md-v1-0-0.md) |
| `3bb276e4` | EPA SWMM 5.2.4 |  |  | [Exam-First SWMM Harness](sources/S286-exam-first-swmm-harness-summary.md) |  |
| `411d0bc8` (script) | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [Geo Flow Population Calculator](sources/S338-geo-flow-population-calculator-summary.md) |  |
| `50346aae` | EPA SWMM 5.2.4 | clang |  | [Control Section Lab](sources/S80-control-section-lab-summary.md) | .out files of its test models byte-identical to native [S80](sources/S80-control-section-lab-summary.md) |
| `52f33fa6` | EPA SWMM 5.2.4 | zig 0.17.0 |  | [SWMM vs EPANET](sources/S317-swmm-vs-epanet-summary.md) |  |
| `5673fede` | EPA SWMM 5.2.4 | wasi-sdk 24 |  | [SWMMCRAFT Ultimate](sources/S231-swmmcraft-ultimate-app-md.md) | 13 of 13 identical to native [S231](sources/S231-swmmcraft-ultimate-app-md.md) |
| `5e50cc3e` | EPA SWMM 5.2.4 | clang 18 |  | [LSTM + SWMM5](sources/S157-lstm-swmm5-summary.md) | 6 of 6 probe models identical; calibration demo differs in 56 of 4,032 periods [S157](sources/S157-lstm-swmm5-summary.md) |
| `624c7d2b` | EPA SWMM 5.2.4 |  |  | [Tri-Pyramid](sources/S274-tri-pyramid-summary.md) | One 319,329-byte .out byte-identical to native [S274](sources/S274-tri-pyramid-summary.md) |
| `6a647df1` | EPA SWMM 5.2.4 | zig cc 0.17.1 |  | [Weirs & Transects](sources/S435-weirs-and-transects-app-md-v1-0-0.md) | 26 cases, largest difference 5.00e-7 ft [S435](sources/S435-weirs-and-transects-app-md-v1-0-0.md) |
| `6f2e7d58` | EPA SWMM 5.2.4 |  |  | [EXTRAN III Workbench](sources/S74-extran3-workbench-app-md.md) |  |
| `7a3ac713` | EPA SWMM 5.2.4 |  | [SWMMEnablement/rulesforresponsiblemodeling](https://github.com/SWMMEnablement/rulesforresponsiblemodeling/blob/0354c6a9a582e7589c7753b440bd0bd92405e30a/public/wasm/swmm5.wasm) | [Rules for Responsible Modeling](sources/S62-rules-for-responsible-modeling-app-md.md) |  |
| `846b5d17` (script) | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [BlueSky-ICM](sources/S328-bluesky-icm-summary.md) | Byte-identical to native on both demo models [S328](sources/S328-bluesky-icm-summary.md) |
| `cd3f7b8b` | EPA SWMM 5.2.4 | wasi-sdk 24 |  | [Walk the Mesh](sources/S242-walk-the-mesh-summary.md) | Byte-identical for fixed-step surges; variable step within 0.0007 ft [S242](sources/S242-walk-the-mesh-summary.md) |
| `ce6fde67` | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [FV Link Lab](sources/S377-fv-link-lab-app-md.md) (worked out) | 65 of 73 EPA models identical to native [S377](sources/S377-fv-link-lab-app-md.md) |
| `d001434e` | EPA SWMM 5.2.4 |  |  | [Topsoil Recovery Check](sources/S203-topsoil-recovery-check-v2026-11-17.md) |  |
| `e371a849` | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [SWMM5 Code House](sources/S68-swmm5-code-house-app-md.md) | Shipped beside the script 4602e507 in the same app [S68](sources/S68-swmm5-code-house-app-md.md) |
| `e448f692` | EPA SWMM 5.2.4 | clang 18.1.3 |  | [SWMM5 Network Miner (single-file edition)](sources/S326-swmm5-network-miner-summary.md) |  |
| `edf4f4ee` | EPA SWMM 5.2.4 | clang 18 |  | [Fractal SWMM5/SWMM6 Network Generator](sources/S78-fractal-swmm-generator-app-md.md) |  |
| `f35be71b` | EPA SWMM 5.2.4 | zig 0.13.0 |  | [OpenSWMM Gymnasium](sources/S306-openswmm-gymnasium-summary.md) |  |
| `fbbfb0a2` | EPA SWMM 5.2.4 | Emscripten 3.1.51 |  | [SWMM5 Engine Race](sources/S197-swmm5-engine-race-app-md.md) | Not byte-identical to native: a different libm pow [S197](sources/S197-swmm5-engine-race-app-md.md) |
| `ff21e656` | EPA SWMM 5.2.4 | zig 0.13.0 |  | [Logic-Based Generative SWMM5](sources/S228-logic-based-generative-swmm5-summary.md) | 3 of 3 default designs byte-identical to native [S228](sources/S228-logic-based-generative-swmm5-summary.md) |
| `b1dbb263` | EPA SWMM 5.2.4 (stock, for the patched one beside it) |  | [dickinsonre/swmm5-xsect-lean](https://github.com/dickinsonre/swmm5-xsect-lean/blob/31ff1e9325e9579e675086906594caccc0cd2a5a/wasm/swmm524_stock.wasm) |  |  |

## SWMM 5 with changes

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `3b894cbb` | EPA SWMM 5.2.4 + fidelity.c 1.0 | clang 18.1.3 |  | [Selective Fidelity](sources/S265-selective-fidelity-summary.md) |  |
| `da1db78e` | EPA SWMM 5.2.4 + KW/SF extension |  |  | [Kleinian SWMM](sources/S450-kleinian-swmm-app-md-v1-7-0.md) |  |
| `e62aa569` | EPA SWMM 5.2.4 + KW/SF patch |  |  | [Inside the Network](sources/S268-inside-the-network-cfd-app-md.md) | Identical to native on 3 twin models and 4 EXTRAN examples [S76](sources/S76-inside-the-network-cfd-app-md.md) |
| `034bc710` | EPA SWMM 5.2.4 + MaxInfil fix |  |  | [Topsoil Recovery Check](sources/S203-topsoil-recovery-check-v2026-11-17.md) |  |
| `35767fbb` | EPA SWMM 5.2.4 + swmm524-fast-io.patch | Emscripten 3.1.51 |  | [SWMM5 Engine Race](sources/S197-swmm5-engine-race-app-md.md) |  |
| `a910812d` | EPA SWMM 5.2.4 + swmm524-fvlink.patch | Emscripten 3.1.51 |  | [FV Link Lab](sources/S377-fv-link-lab-app-md.md) (worked out) | 65 of 73 EPA models identical to native [S377](sources/S377-fv-link-lab-app-md.md) |
| `2eeb51fd` | EPA SWMM 5.2.4 with four patches |  |  | [Teacher-Forced SWMM](sources/S79-teacher-forced-swmm-summary.md) | 15 of 15 runs equal to native [S79](sources/S79-teacher-forced-swmm-summary.md) |
| `65fe3773` | EPA SWMM 5.2.4 with local LID changes |  | [dickinsonre/Swmm5-UI-Engine](https://github.com/dickinsonre/Swmm5-UI-Engine/blob/5ff266be21ec1b3681659d80543ead74db87f6af/client/public/swmm_engine.wasm) | [SWMM5-UI](sources/S96-swmm5-ui-replit-summary.md) (its repository) |  |
| `661fc2b6` | EPA SWMM 5.2.4, patched | zig 0.17.0 |  | [Under Load](sources/S77-under-load-app-md.md) | 63 of 72 models identical to native [S77](sources/S77-under-load-app-md.md) |
| `53189574` | OWA SWMM, 5.1 lineage |  | [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner/blob/b793404bfce8894e3fd05a4af6d6277f95baa387/client/public/wasm-owa/swmm-owa.wasm) | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository) |  |
| `c7e77ead` | SWMM5 RASPIPE | zig cc | [SWMMBobSWMM6/swmm5-raspipe](https://github.com/SWMMBobSWMM6/swmm5-raspipe/blob/8db890e6bc149b82ccc7f8c376f5cd8738b53f65/wasm/swmm5_rp.wasm) | [SWMM5 RASPIPE](sources/S483-swmm5-raspipe-app-md-v1-4-1.md) (worked out) |  |
| `7b2ef97a` | swmm5-kw 1.3.1 | wasm32-wasi | [SWMMBobSWMM6/swmm5-kw](https://github.com/SWMMBobSWMM6/swmm5-kw/blob/3af4437c9937c78c2e657667accdec528bf97c4d/wasm/swmm524kw.wasm), [SWMMBobSWMM6/swmm5-transport](https://github.com/SWMMBobSWMM6/swmm5-transport/blob/402c2689c9c5327ad34f7d0eddfc05e66fe0e673/wasm/swmm524kw.wasm) | [swmm5-kw](sources/S481-swmm5-kw-app-md-v1-3-0.md) | 115 of 115 .out files byte-identical to native [S479](sources/S479-swmm5-kw-readme-2026-12-15.md) |
| `9fcbfd0f` | swmm5-qaqc, on EPA SWMM 5.2.4 |  | [SWMMBobSWMM6/swmm5-qaqc](https://github.com/SWMMBobSWMM6/swmm5-qaqc/blob/0100014f1fb58ea16166b185342d2d5b8494db3e/wasm/swmm5-qaqc/swmm5-qaqc.wasm) | [SWMM5 QA/QC Explorer](sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md) | 113 of 113 identical to stock WebAssembly with its output off [S438](sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md) |
| `5d7f4bb9` | swmm524-curves |  |  | [SWMM5 · SWMM6 Curve Sections](sources/S262-swmm5-swmm6-curve-sections-summary.md) |  |
| `74900d29` | swmm524-perched | zig cc | [SWMMBobSWMM6/swmm524-perched](https://github.com/SWMMBobSWMM6/swmm524-perched/blob/f63365dec67ef6e13f8e119ca69c4f1c0dde92b6/wasm/swmm524-perched.wasm) | [The Runoff Block](sources/S206-runoff-block-summary.md) (worked out) |  |
| `2bca9e49` | swmm524-perched 5.2.4 + SOIL2/STRUCT/VG |  |  | [Topsoil Recovery Check](sources/S203-topsoil-recovery-check-v2026-11-17.md) |  |
| `3c1d6f16` | EPA SWMM 5.2.4 with the xsect-lean patches |  | [dickinsonre/swmm5-xsect-lean](https://github.com/dickinsonre/swmm5-xsect-lean/blob/31ff1e9325e9579e675086906594caccc0cd2a5a/wasm/swmm524_fixed.wasm) |  |  |
| `dc4f5523` | swmm5-transport 0.1 on swmm5-kw 1.3.1 | clang 18 | [SWMMBobSWMM6/swmm5-transport](https://github.com/SWMMBobSWMM6/swmm5-transport/blob/402c2689c9c5327ad34f7d0eddfc05e66fe0e673/wasm/swmm524tr.wasm) |  | 292 of 292 runs identical to native [S494](sources/S494-swmm5-transport-readme-2026-12-24.md) |

## SWMM 5, source not stated

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `b0b48b33` | reports 5.1.015 |  | [dickinsonre/EPANET-SWMM5-Generate](https://github.com/dickinsonre/EPANET-SWMM5-Generate/blob/b47833d922b158f0af84b9604a1310a1915039d3/artifacts/epanet-swmm-generator/public/js.wasm), [dickinsonre/SWMM-Filebase](https://github.com/dickinsonre/SWMM-Filebase/blob/2573d6a46faaf8e95e20771e5e9d7b5db8269b3e/client/public/swmm/js.wasm), [dickinsonre/swmm-js](https://github.com/dickinsonre/swmm-js/blob/9967460e998fc244eed7fb011295db1f72dad5d3/emscripten/src/js.wasm) | [EPANET 2.3 Generator](sources/S128-epanet-23-generator-replit-summary.md) (its repository), [SWMM5 Network Miner](sources/S97-swmm5-network-miner-replit-summary.md) (its repository) |  |
| `a6a6dc24` | reports 5.2.4 |  | [SWMMEnablement/SWMM-Lego-Model](https://github.com/SWMMEnablement/SWMM-Lego-Model/blob/e0890864e69a3e07f68fad8fdb480f174019b750/artifacts/swmm5-lego/public/swmm/js.wasm) | [SWMM5 Lego Model](sources/S99-swmm5-lego-model-replit-summary.md) (its repository) |  |
| `923f79bf` | reports 5.1.013 |  | [dickinsonre/swmm-js](https://github.com/dickinsonre/swmm-js/blob/9967460e998fc244eed7fb011295db1f72dad5d3/js/js.wasm) |  |  |
| `aa10416d` | reports 5.1.015 |  | [dickinsonre/swmm-js](https://github.com/dickinsonre/swmm-js/blob/9967460e998fc244eed7fb011295db1f72dad5d3/src/js.wasm) |  |  |
| `5f2e3f13` | reports 5.2.4 |  | [dickinsonre/Open-SWMM-Core](https://github.com/dickinsonre/Open-SWMM-Core/blob/0b7c23f4d41d65d4a31e65a8e9e7268467e2c9fd/artifacts/openswmm-engine/public/wasm/swmm5.wasm) |  |  |
| `7973d813` | reports 5.2.4 |  | [SWMMEnablement/SWMM-Engine](https://github.com/SWMMEnablement/SWMM-Engine/blob/ca3e0e4e6d937b123cee81a225da831c4a713734/client/public/wasm/swmm5.wasm) |  |  |
| `8b60c670` | reports 5.2.4 |  | [dickinsonre/Swmm5-UI-Engine](https://github.com/dickinsonre/Swmm5-UI-Engine/blob/5ff266be21ec1b3681659d80543ead74db87f6af/swmm-engine/backup/swmm_engine.wasm) |  |  |

## SWMM 5 in other languages

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `a16d08e7` | swmm5-cplus |  | [SWMMBobSWMM6/swmm5-rust](https://github.com/SWMMBobSWMM6/swmm5-rust/blob/c2af2d321ad5c8c5b9ed714dbb97e4c94ce563fe/dist/swmm5-rust.html) | [SWMM Engine Map](sources/S263-swmm-engine-map-summary.md) (worked out), [swmm5-rust](../raw/apps/swmm5-rust.md) |  |
| `da181e90` | swmm5-rust |  | [SWMMBobSWMM6/swmm5-rust](https://github.com/SWMMBobSWMM6/swmm5-rust/blob/c2af2d321ad5c8c5b9ed714dbb97e4c94ce563fe/dist/swmm5-rust.html) | [SWMM Engine Map](sources/S263-swmm-engine-map-summary.md) (worked out), [swmm5-rust](../raw/apps/swmm5-rust.md) |  |
| `099874a4` | swmm5-cplus at be57fec |  | [SWMMBobSWMM6/swmm5-cplus](https://github.com/SWMMBobSWMM6/swmm5-cplus/blob/9121a53e31720a91d31ccceb0a2ceca91176ff56/dist/swmm5-cplus.html) | [swmm5-cplus](../raw/apps/swmm5-cplus-v2026.11.21.md) (worked out) |  |
| `8da45af3` | swmm5-rs, a Rust engine |  | [dickinsonre/Code-Rosetta-Stone](https://github.com/dickinsonre/Code-Rosetta-Stone/blob/23ecf90aad74573f2da541a41f3cb96b08deb053/src/engines/wasm/swmm5_rs_bg.wasm) | [SWMM5 Rosetta Stone](sources/S119-code-rosetta-stone-replit-summary.md) (its repository) |  |

## OpenSWMM 6

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `5ae19ddf` (script) | OpenSWMM 6.0.0-alpha.4, commit `3c30f1e6` (1416 behind) | Emscripten 3.1.51 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md), [Cymatic Synapse Generator](sources/S283-cymatic-synapse-generator-summary.md), [Forma × SWMM6](sources/S282-forma-swmm6-summary.md), [Seven SWMM Engines](sources/S199-seven-swmm-engines-summary.md), [SWMM Inlet Library](sources/S234-swmm-inlet-library-summary.md) |  |
| `a857f2de` | OpenSWMM Engine 6.0.0-alpha.4, commit `137e65e4` (not on the release branch now) | Emscripten 3.1.51 | [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner/blob/b793404bfce8894e3fd05a4af6d6277f95baa387/client/public/wasm6/openswmm6.wasm) | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository), [SWMM6 Always-On Calibrator](../raw/apps/swmm6-always-on-calibrator-v1.0.0.md), [SWMM6 Hands-On Watershed](sources/S385-swmm6-hands-on-watershed-summary-v1-1-1.md), [SWMM6 Shoebox](sources/S285-swmm6-shoebox-summary.md) (worked out) |  |
| `ff5f687c` (script) | OpenSWMM 6.0.0-alpha.1, commit `74ef6e27` (2428 behind) | Emscripten 3.1.51 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md) |  |
| `6e78f5ca` (script) | OpenSWMM 6.0.0-alpha.2, commit `0df29948` (2220 behind) | Emscripten 3.1.51 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md) |  |
| `d0a8eadd` | OpenSWMM 6.0.0-alpha.2 |  | [dickinsonre/LocalSWMM](https://github.com/dickinsonre/LocalSWMM/blob/164beb8ddd12bd346424825e807b9ae59fe12717/public/swmm6wasm.wasm) | [SWMM5 → SWMM6 EXTRAN Features Upgrader](sources/S395-swmm5-to-swmm6-extran-upgrader-app-md-v2-0-1.md) |  |
| `61421f75` (script) | OpenSWMM 6.0.0-alpha.3, commit `86c28a88` (2036 behind) | Emscripten 3.1.51 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md) |  |
| `94e1d73c` | OpenSWMM 6.0.0-alpha.3, develop |  | [dickinsonre/Swmm5-UI-Engine](https://github.com/dickinsonre/Swmm5-UI-Engine/blob/5ff266be21ec1b3681659d80543ead74db87f6af/client/public/wasm6dev/openswmm6dev.wasm) | [SWMM5-UI](sources/S96-swmm5-ui-replit-summary.md) (its repository) |  |
| `c0a7d079` | OpenSWMM 6.0.0-alpha.3, develop |  | [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner/blob/b793404bfce8894e3fd05a4af6d6277f95baa387/client/public/wasm6dev/openswmm6dev.wasm) | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository) |  |
| `8701d183` | OpenSWMM 6.0.0-alpha.3, release branch |  | [dickinsonre/Swmm5-UI-Engine](https://github.com/dickinsonre/Swmm5-UI-Engine/blob/5ff266be21ec1b3681659d80543ead74db87f6af/client/public/wasm6/openswmm6.wasm) | [SWMM5-UI](sources/S96-swmm5-ui-replit-summary.md) (its repository) |  |
| `c4414b53` | OpenSWMM 6.0.0-alpha.4, commit `3c30f1e6` (1416 behind) |  | [SWMMBobSWMM6/swmm5-raspipe](https://github.com/SWMMBobSWMM6/swmm5-raspipe/blob/8db890e6bc149b82ccc7f8c376f5cd8738b53f65/app/dist/SWMM5-RASPIPE.html) | [SWMM5 RASPIPE](sources/S483-swmm5-raspipe-app-md-v1-4-1.md) (worked out) |  |
| `d7892e95` | OpenSWMM 6.0.0-alpha.4, commit `3c30f1e6` (1416 behind) |  |  | [Exam-First SWMM Harness](sources/S286-exam-first-swmm-harness-summary.md) |  |
| `d80bb560` | OpenSWMM 6.0.0-alpha.4, commit `13746831` (1140 behind) |  |  | [Topsoil Recovery Check](sources/S203-topsoil-recovery-check-v2026-11-17.md) |  |
| `f46bea53` | OpenSWMM 6.0.0-alpha.4, commit `64d517f1` (1428 behind) | wasi-sdk-34 |  | [Control Section Lab](sources/S80-control-section-lab-summary.md) |  |
| `3766ad15` | swmm6-qaqc, on OpenSWMM Engine 6.0.0-alpha.4 |  | [SWMMBobSWMM6/swmm5-qaqc](https://github.com/SWMMBobSWMM6/swmm5-qaqc/blob/0100014f1fb58ea16166b185342d2d5b8494db3e/wasm/swmm6-qaqc/swmm6-qaqc.wasm) | [SWMM5 QA/QC Explorer](sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md) |  |
| `9d107dd3` | OpenSWMM 6.0.0-alpha.2 with 2D |  | [dickinsonre/LocalSWMM](https://github.com/dickinsonre/LocalSWMM/blob/164beb8ddd12bd346424825e807b9ae59fe12717/public/openswmm2d.wasm) |  |  |
| `5010da9a` | OpenSWMM 6.0.0-alpha.4, HydroCouple build |  | [HydroCouple/hydrocouple.github.io](https://github.com/HydroCouple/hydrocouple.github.io/blob/cab8e0701ec04b50fef61a1699e654b34605f9a0/openswmm/vendor/engine/openswmm_engine.wasm) |  |  |
| `9b05b661` | OpenSWMM 6.0.0-alpha.4, HydroCouple build (SIMD) |  | [HydroCouple/hydrocouple.github.io](https://github.com/HydroCouple/hydrocouple.github.io/blob/cab8e0701ec04b50fef61a1699e654b34605f9a0/openswmm/vendor/simd/openswmm_engine.wasm) |  |  |
| `e03820d7` | OpenSWMM 6.0.0-alpha.4, HydroCouple build (threads) |  | [HydroCouple/hydrocouple.github.io](https://github.com/HydroCouple/hydrocouple.github.io/blob/cab8e0701ec04b50fef61a1699e654b34605f9a0/openswmm/vendor/threads/openswmm_engine.wasm) |  |  |

## OpenSWMM legacy 5.3

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `c87b5626` | OpenSWMM legacy 5.3.0-beta.3 |  |  | [Topsoil Recovery Check](sources/S203-topsoil-recovery-check-v2026-11-17.md) |  |

## Older SWMM

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `7274315f` (script) | SWMM 4.4H, corrected build | Emscripten 3.1.6 |  | [Bellinge](sources/S389-bellinge-app-md-v2-4.md), [Legacy SWMM Converter](sources/S322-legacy-swmm-converter-summary.md) |  |
| `651fc2a0` | EXTRAN III as printed | clang |  | [EXTRAN III Workbench](sources/S74-extran3-workbench-app-md.md) |  |
| `56a0d9fe` | EXTRAN III as printed with enlarged arrays |  |  | [EXTRAN III Workbench](sources/S74-extran3-workbench-app-md.md) |  |
| `34e36309` | EXTRAN III bugs fixed |  |  | [EXTRAN III Workbench](sources/S74-extran3-workbench-app-md.md) |  |
| `88e04412` | EXTRAN III bugs fixed with enlarged arrays |  |  | [EXTRAN III Workbench](sources/S74-extran3-workbench-app-md.md) |  |

## EPANET

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `d5ed4ea0` | OWA EPANET 2.3.5 | zig 0.17.0 |  | [SWMM vs EPANET](sources/S317-swmm-vs-epanet-summary.md) |  |
| `f3f0f4aa` | OWA EPANET 2.3.5 (CODEVERSION 20305) |  |  | [EPANET Web](sources/S316-epanet-web-summary.md) |  |

## Other

| Fingerprint | Engine | Built with | Repository | Apps | Check on record |
|---|---|---|---|---|---|
| `aca71c11` | Hydra 12.1.0 |  | [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner/blob/b793404bfce8894e3fd05a4af6d6277f95baa387/client/public/wasmhydra/hydra_bg.wasm) | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository) |  |

## Apps that do not say which file they run

Each speaks of a WebAssembly engine in its header and gives no fingerprint. A new version of the summary with `wasm_sha256:` on the engine line moves the app into the tables above.

| App | Engine as the summary names it |
|---|---|
| [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) | SWMM5 WASM 5.2.4 |
| [Des Moines Sewer to SWMM5](sources/S275-des-moines-sewer-swmm5-summary.md) | EPA SWMM 5.2.4 |
| [EPANET 2.3 Generator](sources/S128-epanet-23-generator-replit-summary.md) | EPANET 2.3 (app label); SWMM 5.1.015 (bundled runner) |
| [Flow Solver Forge](sources/S313-flow-solver-forge-summary.md) | EPA SWMM 5.2.4 |
| [Hedron Walk](sources/S226-hedron-walk-summary.md) | EPA SWMM 5.2.4 |
| [Lead Pump Pointer](sources/S214-lead-pump-pointer-summary.md) | EPA SWMM 5.2.4 |
| [Mirab Test Bench](sources/S82-mirab-test-bench-summary.md) | EPA SWMM 5.2.4 |
| [OpenSWMM Engine](sources/S153-openswmm-engine-app-alpha2-replit-summary.md) | OpenSWMMCore legacy SWMM solver (WebAssembly) Legacy SWMM 5.3.0; app release 6.0.0-alpha.2 |
| [Streets to SWMM](sources/S442-streets-to-swmm-summary.md) | EPA SWMM 5.2.4 |
| [SWMM 1 Engine](sources/S391-swmm1-engine-app-md-v3-15.md) | SWMM Version 1 (full program) October 1971; SWMM Version 1 Runoff Block (workbench) October 1971 |
| [SWMM 3 Runoff & Transport](sources/S193-swmm3-runoff-transport-summary.md) | SWMM Version III Runoff and Transport blocks (November 1981 release), derived by subtraction from the SWMM 4.4 Fortran and hand-translated to C |
| [SWMM 4 Twin Engines](sources/S194-swmm4-twin-engines-summary.md) | SWMM 4.4 Runoff and Transport (original) |
| [SWMM 4.4H Workbench](sources/S271-swmm44h-workbench-summary.md) | EPA SWMM 4.4H CDM/OSU release of 23 July 2004 (Moore, Dickinson, Huber) |
| [SWMM Clean Repro](sources/S219-swmm-clean-repro-summary.md) | EPA SWMM 5.2.4 |
| [SWMM5 / SWMM6 Mograph](sources/S302-swmm5-swmm6-mograph-summary.md) | EPA SWMM 5.2.4; OpenSWMM 6 6.0.0-alpha.4 through swmm6-go, the Go translation, compiled to WebAssembly |
| [SWMM5 Implicit Box Solver Test Bench](sources/S210-swmm5-implicit-box-bench-summary.md) | EPA SWMM 5.2.4 + pbox.c |
| [SWMM5 Lego Model](sources/S99-swmm5-lego-model-replit-summary.md) | EPA SWMM5 WASM 5.2.4 |
| [SWMM5 Modeler](sources/S123-swmm5-modeler-replit-summary.md) | EPA SWMM5 5.1.14 |
| [SWMM5 Network Miner](sources/S97-swmm5-network-miner-replit-summary.md) | Bundled browser SWMM WebAssembly module not stated |
| [SWMM5 Residual Walk](sources/S212-swmm5-residual-walk-summary.md) | EPA SWMM 5.2.4 |
| [SWMM5 Self-Regeneration](sources/S211-swmm5-self-regeneration-summary.md) | EPA SWMM 5.2.4 |
| [SWMM5+ Bench](sources/S222-swmm5plus-bench-summary.md) | EPA SWMM 5.2.4 |
| [swmm5-rust in RustGIS](sources/S221-swmm5-rust-rustgis-summary.md) | EPA SWMM 5.2.4 |
| [SWMM5-UI](sources/S96-swmm5-ui-replit-summary.md) | OpenSWMM release browser 6.0.0-alpha.3; OpenSWMM develop browser 6.0.0-alpha.3 |
| [SWMManywhere Explorer](sources/S147-swmmanywhere-explorer-swm-replit-summary.md) | EPA SWMM5 WebAssembly not checked |
