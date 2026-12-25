---
title: Engine repositories
type: synthesis
updated: 2026-12-24
reviewed: 2026-12-25
---
The public repositories connected to an engine: first those that hold a WebAssembly file, then those that hold engine source and no such file. Written by `tools/engines.py`; never edited by hand. The engines themselves: [WASM engine register](engine-register.md). Repositories of every other kind: [Bob's GitHub repositories](entities/bobs-github-repositories.md).

**Counts.** 312 public repositories were read on 2026-12-24, default branch only, under dickinsonre, SWMMBobSWMM6, SWMMEnablement, Robert-Dickinson-NS-Apps, HydroCouple, CIMM-ORG. 20 hold a WebAssembly engine; 83 more are engine repositories by name.

**What it does not see.** Private repositories, other branches, and pages that are published but not in a repository.

## Repositories that hold a WebAssembly engine

| Repository | Last push | Engine files | Apps that use them |
|---|---|---|---|
| [dickinsonre/BatchSWMMRunner](https://github.com/dickinsonre/BatchSWMMRunner) | 2026-09-29 | `client/public/wasm-owa/swmm-owa.wasm` `53189574` OWA SWMM, 5.1 lineage; `client/public/wasm/swmm5.wasm` `caa1a50a` EPA SWMM 5.2.4; `client/public/wasm6/openswmm6.wasm` `a857f2de` OpenSWMM Engine 6.0.0-alpha.4; `client/public/wasm6dev/openswmm6dev.wasm` `c0a7d079` OpenSWMM 6.0.0-alpha.3, develop; `client/public/wasmhydra/hydra_bg.wasm` `aca71c11` Hydra 12.1.0 | [BatchSWMM56](sources/S117-batchswmm56-replit-summary.md) (its repository), [SWMM Run Supervisor](sources/S217-swmm-run-supervisor-summary.md) (worked out), [SWMM6 Always-On Calibrator](../raw/apps/swmm6-always-on-calibrator-v1.0.0.md), [SWMM6 Hands-On Watershed](sources/S385-swmm6-hands-on-watershed-summary-v1-1-1.md), [SWMM6 Shoebox](sources/S285-swmm6-shoebox-summary.md) (worked out) |
| [dickinsonre/Code-Rosetta-Stone](https://github.com/dickinsonre/Code-Rosetta-Stone) | 2026-10-30 | `src/engines/wasm/swmm5_rs_bg.wasm` `8da45af3` swmm5-rs, a Rust engine | [SWMM5 Rosetta Stone](sources/S119-code-rosetta-stone-replit-summary.md) (its repository) |
| [dickinsonre/EPANET-SWMM5-Generate](https://github.com/dickinsonre/EPANET-SWMM5-Generate) | 2026-10-28 | `artifacts/epanet-swmm-generator/public/js.wasm` `b0b48b33` reports 5.1.015 | [EPANET 2.3 Generator](sources/S128-epanet-23-generator-replit-summary.md) (its repository) |
| [dickinsonre/LocalSWMM](https://github.com/dickinsonre/LocalSWMM) | 2026-07-29 | `public/openswmm2d.wasm` `9d107dd3` OpenSWMM 6.0.0-alpha.2 with 2D; `public/swmm6wasm.wasm` `d0a8eadd` OpenSWMM 6.0.0-alpha.2 | [SWMM5 → SWMM6 EXTRAN Features Upgrader](sources/S395-swmm5-to-swmm6-extran-upgrader-app-md-v2-0-1.md) |
| [dickinsonre/Open-SWMM-Core](https://github.com/dickinsonre/Open-SWMM-Core) | 2026-07-23 | `artifacts/openswmm-engine/public/wasm/swmm5.wasm` `5f2e3f13` reports 5.2.4 |  |
| [dickinsonre/SWMM-Filebase](https://github.com/dickinsonre/SWMM-Filebase) | 2026-06-09 | `client/public/swmm/js.wasm` `b0b48b33` reports 5.1.015 | [SWMM5 Network Miner](sources/S97-swmm5-network-miner-replit-summary.md) (its repository) |
| [dickinsonre/swmm-js](https://github.com/dickinsonre/swmm-js) | 2026-03-17 | `emscripten/src/js.wasm` `b0b48b33` reports 5.1.015; `js.wasm` `b0b48b33` reports 5.1.015; `js/js.wasm` `923f79bf` reports 5.1.013; `src/js.wasm` `aa10416d` reports 5.1.015; `src/js/js.wasm` `923f79bf` reports 5.1.013 |  |
| [dickinsonre/Swmm5-UI-Engine](https://github.com/dickinsonre/Swmm5-UI-Engine) | 2026-09-19 | `client/public/swmm_engine.wasm` `65fe3773` EPA SWMM 5.2.4 with local LID changes; `client/public/wasm6/openswmm6.wasm` `8701d183` OpenSWMM 6.0.0-alpha.3, release branch; `client/public/wasm6dev/openswmm6dev.wasm` `94e1d73c` OpenSWMM 6.0.0-alpha.3, develop; `swmm-engine/backup/swmm_engine.wasm` `8b60c670` reports 5.2.4 | [SWMM5-UI](sources/S96-swmm5-ui-replit-summary.md) (its repository) |
| [dickinsonre/swmm5-xsect-lean](https://github.com/dickinsonre/swmm5-xsect-lean) | 2026-12-17 | `wasm/swmm524-stock-vs-fixed.html` `b1dbb263` EPA SWMM 5.2.4 (stock, for the patched one beside it); `wasm/swmm524-stock-vs-fixed.html` `3c1d6f16` EPA SWMM 5.2.4 with the xsect-lean patches; `wasm/swmm524_fixed.wasm` `3c1d6f16` EPA SWMM 5.2.4 with the xsect-lean patches; `wasm/swmm524_stock.wasm` `b1dbb263` EPA SWMM 5.2.4 (stock, for the patched one beside it) |  |
| [HydroCouple/hydrocouple.github.io](https://github.com/HydroCouple/hydrocouple.github.io) | 2026-12-20 | `openswmm/vendor/engine/openswmm_engine.wasm` `5010da9a` OpenSWMM 6.0.0-alpha.4, HydroCouple build; `openswmm/vendor/simd/openswmm_engine.wasm` `9b05b661` OpenSWMM 6.0.0-alpha.4, HydroCouple build (SIMD); `openswmm/vendor/threads/openswmm_engine.wasm` `e03820d7` OpenSWMM 6.0.0-alpha.4, HydroCouple build (threads) |  |
| [SWMMBobSWMM6/swmm5-cplus](https://github.com/SWMMBobSWMM6/swmm5-cplus) | 2026-11-12 | `dist/swmm5-cplus.html` `56d9191b` EPA SWMM 5.2.4; `dist/swmm5-cplus.html` `099874a4` swmm5-cplus at be57fec | [SWMM Engine Map](sources/S263-swmm-engine-map-summary.md) (worked out), [swmm5-cplus](../raw/apps/swmm5-cplus-v2026.11.21.md) (worked out), [swmm5-rust](../raw/apps/swmm5-rust.md) |
| [SWMMBobSWMM6/swmm5-kw](https://github.com/SWMMBobSWMM6/swmm5-kw) | 2026-12-15 | `dist/swmm5-kw.html` `9714657c` EPA SWMM 5.2.4; `dist/swmm5-kw.html` `7b2ef97a` swmm5-kw 1.3.1; `wasm/swmm524.wasm` `9714657c` EPA SWMM 5.2.4; `wasm/swmm524kw.wasm` `7b2ef97a` swmm5-kw 1.3.1 | [Rule 110 in SWMM5](sources/S229-rule110-swmm5-summary.md), [swmm5-kw](sources/S481-swmm5-kw-app-md-v1-3-0.md) |
| [SWMMBobSWMM6/swmm5-qaqc](https://github.com/SWMMBobSWMM6/swmm5-qaqc) | 2026-11-20 | `wasm/swmm5-qaqc/swmm5-qaqc.wasm` `9fcbfd0f` swmm5-qaqc, on EPA SWMM 5.2.4; `wasm/swmm6-qaqc/swmm6-qaqc.wasm` `3766ad15` swmm6-qaqc, on OpenSWMM Engine 6.0.0-alpha.4 | [SWMM5 QA/QC Explorer](sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md) |
| [SWMMBobSWMM6/swmm5-raspipe](https://github.com/SWMMBobSWMM6/swmm5-raspipe) | 2026-12-15 | `app/dist/SWMM5-RASPIPE.html` `c7e77ead` SWMM5 RASPIPE; `app/dist/SWMM5-RASPIPE.html` `c4414b53` OpenSWMM 6.0.0-alpha.4; `wasm/swmm5_rp.wasm` `c7e77ead` SWMM5 RASPIPE | [SWMM5 RASPIPE](sources/S483-swmm5-raspipe-app-md-v1-4-1.md) (worked out) |
| [SWMMBobSWMM6/swmm5-rust](https://github.com/SWMMBobSWMM6/swmm5-rust) | 2026-11-20 | `dist/swmm5-rust.html` `56d9191b` EPA SWMM 5.2.4; `dist/swmm5-rust.html` `a16d08e7` swmm5-cplus; `dist/swmm5-rust.html` `da181e90` swmm5-rust | [SWMM Engine Map](sources/S263-swmm-engine-map-summary.md) (worked out), [swmm5-cplus](../raw/apps/swmm5-cplus-v2026.11.21.md) (worked out), [swmm5-rust](../raw/apps/swmm5-rust.md) |
| [SWMMBobSWMM6/swmm5-transport](https://github.com/SWMMBobSWMM6/swmm5-transport) | 2026-12-24 | `dist/swmm5-kw.html` `9714657c` EPA SWMM 5.2.4; `dist/swmm5-kw.html` `7b2ef97a` swmm5-kw 1.3.1; `dist/swmm5-transport.html` `dc4f5523` swmm5-transport 0.1 on swmm5-kw 1.3.1; `wasm/swmm524.wasm` `9714657c` EPA SWMM 5.2.4; `wasm/swmm524kw.wasm` `7b2ef97a` swmm5-kw 1.3.1; `wasm/swmm524tr.wasm` `dc4f5523` swmm5-transport 0.1 on swmm5-kw 1.3.1 | [Rule 110 in SWMM5](sources/S229-rule110-swmm5-summary.md), [swmm5-kw](sources/S481-swmm5-kw-app-md-v1-3-0.md) |
| [SWMMBobSWMM6/swmm524-perched](https://github.com/SWMMBobSWMM6/swmm524-perched) | 2026-12-01 | `wasm/swmm524-perched.wasm` `74900d29` swmm524-perched | [The Runoff Block](sources/S206-runoff-block-summary.md) (worked out) |
| [SWMMEnablement/rulesforresponsiblemodeling](https://github.com/SWMMEnablement/rulesforresponsiblemodeling) | 2026-11-14 | `public/wasm/swmm5.wasm` `7a3ac713` EPA SWMM 5.2.4 | [Rules for Responsible Modeling](sources/S62-rules-for-responsible-modeling-app-md.md) |
| [SWMMEnablement/SWMM-Engine](https://github.com/SWMMEnablement/SWMM-Engine) | 2026-08-03 | `client/public/wasm/swmm5.wasm` `7973d813` reports 5.2.4 |  |
| [SWMMEnablement/SWMM-Lego-Model](https://github.com/SWMMEnablement/SWMM-Lego-Model) | 2026-07-24 | `artifacts/swmm5-lego/public/swmm/js.wasm` `a6a6dc24` reports 5.2.4 | [SWMM5 Lego Model](sources/S99-swmm5-lego-model-replit-summary.md) (its repository) |

## Engine repositories with no WebAssembly file

"Builds WebAssembly" means the repository has a script or source file for it, though no compiled file is committed.

| Repository | Last push | Builds WebAssembly |
|---|---|---|
| [CIMM-ORG/openswmm.engine](https://github.com/CIMM-ORG/openswmm.engine) | 2026-03-29 |  |
| [CIMM-ORG/SWMM5plus](https://github.com/CIMM-ORG/SWMM5plus) | 2024-11-25 |  |
| [CIMM-ORG/SWMM5plus-1](https://github.com/CIMM-ORG/SWMM5plus-1) | 2026-01-04 |  |
| [dickinsonre/EPANET](https://github.com/dickinsonre/EPANET) | 2026-06-06 |  |
| [dickinsonre/EPANET-legacy-user-interface](https://github.com/dickinsonre/EPANET-legacy-user-interface) | 2026-06-06 |  |
| [dickinsonre/EPANET-UI](https://github.com/dickinsonre/EPANET-UI) | 2026-08-08 |  |
| [dickinsonre/Stormwater-Management-Model](https://github.com/dickinsonre/Stormwater-Management-Model) | 2026-06-07 |  |
| [dickinsonre/swmm5-dickinson](https://github.com/dickinsonre/swmm5-dickinson) | 2026-03-01 |  |
| [dickinsonre/swmm5-ea](https://github.com/dickinsonre/swmm5-ea) | 2026-06-07 |  |
| [dickinsonre/SWMM5NetworkAnalyzer](https://github.com/dickinsonre/SWMM5NetworkAnalyzer) | 2026-06-09 |  |
| [dickinsonre/SWMM5plus](https://github.com/dickinsonre/SWMM5plus) | 2026-06-07 |  |
| [HydroCouple/openswmm.engine](https://github.com/HydroCouple/openswmm.engine) | 2026-12-24 |  |
| [HydroCouple/openswmm.engine.benchmarks](https://github.com/HydroCouple/openswmm.engine.benchmarks) | 2026-12-23 |  |
| [HydroCouple/openswmm.engine.wasm](https://github.com/HydroCouple/openswmm.engine.wasm) | 2026-12-23 | yes |
| [HydroCouple/openswmm.gui](https://github.com/HydroCouple/openswmm.gui) | 2026-12-23 |  |
| [HydroCouple/openswmm.gymnasium](https://github.com/HydroCouple/openswmm.gymnasium) | 2026-12-23 |  |
| [HydroCouple/openswmm.lab](https://github.com/HydroCouple/openswmm.lab) | 2026-08-11 |  |
| [HydroCouple/openswmm.mcp](https://github.com/HydroCouple/openswmm.mcp) | 2026-12-24 |  |
| [SWMMBobSWMM6/epanet23-lean](https://github.com/SWMMBobSWMM6/epanet23-lean) | 2026-12-14 |  |
| [SWMMBobSWMM6/extran3-lean](https://github.com/SWMMBobSWMM6/extran3-lean) | 2026-12-14 |  |
| [SWMMBobSWMM6/hecras1d-lean](https://github.com/SWMMBobSWMM6/hecras1d-lean) | 2026-12-15 |  |
| [SWMMBobSWMM6/ITM_SWMM](https://github.com/SWMMBobSWMM6/ITM_SWMM) | 2026-07-24 |  |
| [SWMMBobSWMM6/openswmm.engine](https://github.com/SWMMBobSWMM6/openswmm.engine) | 2026-12-17 |  |
| [SWMMBobSWMM6/openswmm.engine.benchmarks](https://github.com/SWMMBobSWMM6/openswmm.engine.benchmarks) | 2026-08-15 |  |
| [SWMMBobSWMM6/openswmm.engine.wasm](https://github.com/SWMMBobSWMM6/openswmm.engine.wasm) | 2026-10-29 | yes |
| [SWMMBobSWMM6/openswmm.gui](https://github.com/SWMMBobSWMM6/openswmm.gui) | 2026-10-30 |  |
| [SWMMBobSWMM6/openswmm.gymnasium](https://github.com/SWMMBobSWMM6/openswmm.gymnasium) | 2026-12-09 |  |
| [SWMMBobSWMM6/Stormwater-Management-Model](https://github.com/SWMMBobSWMM6/Stormwater-Management-Model) | 2026-11-18 |  |
| [SWMMBobSWMM6/swmm1-lean](https://github.com/SWMMBobSWMM6/swmm1-lean) | 2026-12-14 |  |
| [SWMMBobSWMM6/Swmm4-lean](https://github.com/SWMMBobSWMM6/Swmm4-lean) | 2026-12-14 |  |
| [SWMMBobSWMM6/swmm5-csharp](https://github.com/SWMMBobSWMM6/swmm5-csharp) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-diffwave](https://github.com/SWMMBobSWMM6/swmm5-diffwave) | 2026-11-20 |  |
| [SWMMBobSWMM6/swmm5-fortran](https://github.com/SWMMBobSWMM6/swmm5-fortran) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-fsharp](https://github.com/SWMMBobSWMM6/swmm5-fsharp) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-go](https://github.com/SWMMBobSWMM6/swmm5-go) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-groovy](https://github.com/SWMMBobSWMM6/swmm5-groovy) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-hy](https://github.com/SWMMBobSWMM6/swmm5-hy) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm5-infosewer](https://github.com/SWMMBobSWMM6/swmm5-infosewer) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm5-java](https://github.com/SWMMBobSWMM6/swmm5-java) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-javascript](https://github.com/SWMMBobSWMM6/swmm5-javascript) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-kotlin](https://github.com/SWMMBobSWMM6/swmm5-kotlin) | 2026-11-08 |  |
| [SWMMBobSWMM6/swmm5-lua](https://github.com/SWMMBobSWMM6/swmm5-lua) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-mojo](https://github.com/SWMMBobSWMM6/swmm5-mojo) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm5-pascal](https://github.com/SWMMBobSWMM6/swmm5-pascal) | 2026-11-08 |  |
| [SWMMBobSWMM6/swmm5-perl](https://github.com/SWMMBobSWMM6/swmm5-perl) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-php](https://github.com/SWMMBobSWMM6/swmm5-php) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-python](https://github.com/SWMMBobSWMM6/swmm5-python) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-r](https://github.com/SWMMBobSWMM6/swmm5-r) | 2026-11-12 |  |
| [SWMMBobSWMM6/swmm5-raspipe-lean](https://github.com/SWMMBobSWMM6/swmm5-raspipe-lean) | 2026-12-15 |  |
| [SWMMBobSWMM6/swmm5-ruby](https://github.com/SWMMBobSWMM6/swmm5-ruby) | 2026-11-09 |  |
| [SWMMBobSWMM6/swmm5-runoff-explorer](https://github.com/SWMMBobSWMM6/swmm5-runoff-explorer) | 2026-07-23 |  |
| [SWMMBobSWMM6/swmm5-transport-lean](https://github.com/SWMMBobSWMM6/swmm5-transport-lean) | 2026-12-15 |  |
| [SWMMBobSWMM6/swmm5-typescript](https://github.com/SWMMBobSWMM6/swmm5-typescript) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm5-xsect-rattle](https://github.com/SWMMBobSWMM6/swmm5-xsect-rattle) | 2026-12-19 |  |
| [SWMMBobSWMM6/swmm5-zig](https://github.com/SWMMBobSWMM6/swmm5-zig) | 2026-11-08 |  |
| [SWMMBobSWMM6/swmm5plus-lean](https://github.com/SWMMBobSWMM6/swmm5plus-lean) | 2026-12-12 |  |
| [SWMMBobSWMM6/swmm6-csharp](https://github.com/SWMMBobSWMM6/swmm6-csharp) | 2026-12-01 |  |
| [SWMMBobSWMM6/swmm6-fortran](https://github.com/SWMMBobSWMM6/swmm6-fortran) | 2026-12-01 |  |
| [SWMMBobSWMM6/swmm6-fsharp](https://github.com/SWMMBobSWMM6/swmm6-fsharp) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm6-go](https://github.com/SWMMBobSWMM6/swmm6-go) | 2026-11-04 |  |
| [SWMMBobSWMM6/swmm6-groovy](https://github.com/SWMMBobSWMM6/swmm6-groovy) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm6-hy](https://github.com/SWMMBobSWMM6/swmm6-hy) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm6-java](https://github.com/SWMMBobSWMM6/swmm6-java) | 2026-11-04 |  |
| [SWMMBobSWMM6/swmm6-javascript](https://github.com/SWMMBobSWMM6/swmm6-javascript) | 2026-11-10 |  |
| [SWMMBobSWMM6/swmm6-kotlin](https://github.com/SWMMBobSWMM6/swmm6-kotlin) | 2026-11-10 |  |
| [SWMMBobSWMM6/Swmm6-lean](https://github.com/SWMMBobSWMM6/Swmm6-lean) | 2026-12-17 |  |
| [SWMMBobSWMM6/swmm6-lua](https://github.com/SWMMBobSWMM6/swmm6-lua) | 2026-11-20 |  |
| [SWMMBobSWMM6/swmm6-mojo](https://github.com/SWMMBobSWMM6/swmm6-mojo) | 2026-11-20 |  |
| [SWMMBobSWMM6/swmm6-pascal](https://github.com/SWMMBobSWMM6/swmm6-pascal) | 2026-11-19 |  |
| [SWMMBobSWMM6/swmm6-perl](https://github.com/SWMMBobSWMM6/swmm6-perl) | 2026-11-16 |  |
| [SWMMBobSWMM6/swmm6-php](https://github.com/SWMMBobSWMM6/swmm6-php) | 2026-11-15 |  |
| [SWMMBobSWMM6/swmm6-python](https://github.com/SWMMBobSWMM6/swmm6-python) | 2026-11-06 |  |
| [SWMMBobSWMM6/swmm6-ruby](https://github.com/SWMMBobSWMM6/swmm6-ruby) | 2026-11-12 |  |
| [SWMMBobSWMM6/swmm6-rust](https://github.com/SWMMBobSWMM6/swmm6-rust) | 2026-11-12 |  |
| [SWMMBobSWMM6/swmm6-typescript](https://github.com/SWMMBobSWMM6/swmm6-typescript) | 2026-11-05 |  |
| [SWMMBobSWMM6/swmm6-zig](https://github.com/SWMMBobSWMM6/swmm6-zig) | 2026-11-19 |  |
| [SWMMEnablement/EPANET-SWMM-Experts](https://github.com/SWMMEnablement/EPANET-SWMM-Experts) | 2026-07-24 |  |
| [SWMMEnablement/Stormwater-Management-Model](https://github.com/SWMMEnablement/Stormwater-Management-Model) | 2026-07-24 |  |
| [SWMMEnablement/Swmm5AppEngine](https://github.com/SWMMEnablement/Swmm5AppEngine) | 2026-07-24 |  |
| [SWMMEnablement/SWMM5InpReader](https://github.com/SWMMEnablement/SWMM5InpReader) | 2026-05-29 |  |
| [SWMMEnablement/SWMM5plus](https://github.com/SWMMEnablement/SWMM5plus) | 2023-01-17 |  |
| [SWMMEnablement/SWMM5QuizMaster](https://github.com/SWMMEnablement/SWMM5QuizMaster) | 2026-07-24 |  |
| [SWMMEnablement/SWMM5ReportReader](https://github.com/SWMMEnablement/SWMM5ReportReader) | 2026-05-29 |  |

Empty on GitHub at the scan: SWMMBobSWMM6/swmm5-scala, SWMMBobSWMM6/swmm5plus-native, SWMMBobSWMM6/swmm6-r.
