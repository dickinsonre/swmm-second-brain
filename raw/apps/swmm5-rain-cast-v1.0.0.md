---
name: SWMM5 Rain Cast
file: index.html (Next.js static export of a Farcaster mini app) + engine/swmm5.wasm
version: 1.0.0
date: 2026-12-09
author: Robert Dickinson
links: {netlify: https://swmm5-rain-cast.netlify.app, starter: https://github.com/vrnvrn/farcaster-miniapp-starter, repo: none}
engines:
  - {name: EPA SWMM, version: 5.2.4 (reports 52004), source: github.com/USEPA/Stormwater-Management-Model tag v5.2.4, commit: 7952ca837988b1c32f791812eccc9fd64547e093, license: public domain}
build: {compiler: Zig 0.17.1 (python -m ziglang), target: wasm32-wasi reactor, flags: -O2 -s, wasi-emulated process-clocks and signal, file: swmm5.wasm 524,517 bytes, sha256: 280e2090f58e722ddcad1926321070e14b0565cec3d4b49695d47c0b1a7bd200}
runtime: {wasi: "@bjorn3/browser_wasi_shim 0.3.0 (in-memory files)", worker: Web Worker, instance: fresh per run}
units: SI (FLOW_UNITS CMS; m, mm, ha)
ai_use: built with Claude (Anthropic); see AI use
---

# SWMM5 Rain Cast: EPA SWMM 5.2.4 in a Farcaster mini app

In one sentence: SWMM5 Rain Cast runs EPA SWMM 5.2.4 inside a Farcaster mini app: pick a storm, and a 10 ha network shows when it floods; 50 mm in an hour floods 142 m³ falling evenly and 587 m³ in a burst.

In one paragraph: This app puts the real EPA SWMM 5.2.4 engine, compiled to WebAssembly, inside a phone-sized Farcaster mini app. You choose a rain depth from 5 to 150 mm, a duration from 15 minutes to 6 hours, and an even or peaked shape. The app writes a fresh SI model of a 10 ha catchment with five subcatchments and four pipes, runs it with dynamic wave routing at a 5 second step, and draws the outfall hydrograph, the flooding and a network map. Then it drafts a cast with a link that reopens the same storm. On six storms the browser engine's report matched a native build of the same source line for line. The limit: water that leaves a manhole is counted, then lost.

## What it does
- Storm tab: depth slider 5..150 mm (step 5), duration 15/30/60/120/180/360 min, shape Even or Peaked, four presets; reruns the engine 180 ms after each change; shows peak outfall flow (m³/s), flood volume (m³), flooded junctions, hydrograph (rain, outfall inflow, total flooding), verdict; "Cast this storm" calls composeCast with the text and a link `/?d=&t=&p=` that reopens the storm.
- Network tab: plan map (subcatchments, pipes coloured by peak flow / pipe-full Manning capacity, flood rings) and tables of junction max depth, flood volume, flood hours; pipe peak flow, pipe-full flow, max depth/D.
- Model tab: engine version, continuity errors, the exact .inp just run (copy button).
- About and Doc tabs: credits, AI use, this summary, the essay (also SWMM5-Rain-Cast-Doc.docx).

## How it computes
- Model (lib/model.mjs): 10 ha, SI. Subcatchments S1..S5 = 2.0/2.5/1.5/3.0/1.0 ha, 60/75/85/45/90 % impervious, widths 300/200/200/300/200 m, slopes 1.0/1.5/1.0/2.0/1.0 %, non-overlapping rectangles (checked). N-imperv 0.015, N-perv 0.15, S-imperv 1.5 mm, S-perv 5 mm, 25 % zero storage. Horton 75 → 6.5 mm/h, decay 4 /h, dry 7 d.
- Junctions J1..J4 inverts 100.0/99.5/99.0/98.6 m, max depths 2.5/2.8/3.0/3.2 m; outfall O1 98.3 m FREE. Conduits C1..C4 circular 0.45/0.60/0.75/0.90 m, lengths 200/200/200/150 m, n 0.013; pipe-full Manning capacity C1 0.143, C4 0.810 m³/s.
- Options: DYNWAVE, ROUTING_STEP 5 s, REPORT/WET_STEP 1 min, ALLOW_PONDING NO, INERTIAL_DAMPING PARTIAL, NORMAL_FLOW_LIMITED BOTH, end = rain duration + 3 h.
- Rain: 1-minute INTENSITY timeseries. Even: D/(T/60) mm/h. Peaked: triangle peaking at 0.375 T at 2·D/(T/60) mm/h; values rescaled so the 1-minute sum equals D exactly.
- Engine wrapper (lib/engine.mjs): swmm_open → swmm_start(1) → swmm_step loop; after each step swmm_getValue for NODE_DEPTH (303), NODE_OVERFLOW (308), LINK_FLOW (410), LINK_DEPTH (411), NODE_INFLOW (307) at the outfall, GAGE_RAINFALL (100). Flood volume = Σ overflow × step length. Then swmm_end, swmm_getMassBalErr, swmm_report, swmm_close. Values come back in user (SI) units.
- Build: EPA solver *.c unchanged, plus wasi_shim.c defining mkstemp (fills the XXXXXX template from a counter; SWMM only needs a scratch-file name). Exports swmm_open/start/step/end/report/close/getValue/getCount/getMassBalErr/getError/getVersion/getWarnings/run, malloc, free.

## Inputs and outputs
- Input: three storm values (sliders, presets or URL query d, t, p). Nothing is uploaded; only the theme choice is stored (localStorage rc_theme).
- Output: on-screen results; a cast draft; the .inp text to copy.
- Farcaster: fc:miniapp meta (version 1, launch_miniapp, no fixed url so a storm link opens that storm), /.well-known/farcaster.json (unsigned until Bob signs it for swmm5-rain-cast.netlify.app), generated PNGs icon 1024², embed 1200×800, splash 200², og 1200×630, drawn from the measured 50 mm peaked run.

## Checks
- scripts/runs.mjs: 22-storm sweep (10..150 mm in 60 min, even and peaked) on the WebAssembly engine; and swmm_run on WebAssembly vs a native gcc build of the same 5.2.4 source for six storms (25/60 even, 50/60 even, 50/60 peaked, 100/120 peaked, 150/360 even, 5/15 peaked): 0 differing report lines of 1,372, clock-time lines excluded. Flooding loss both sides: 0, 0.142, 0.587, 1.927, 0, 0 ML.
- scripts/verify.mjs, 15 checks, all pass: hyetographs sum to the depth (8 storms); peaked peak = 2 × average; rectangles match areas and do not overlap, total 10 ha; pipes slope down and grow; capacities C1 0.14, C4 0.81 m³/s; engine version 52004; parity 0/1,372; app flood total = engine report flooding loss and total precipitation = depth for 4 storms; flood volume non-decreasing with depth; continuity errors < 1 % on all 22 runs; essay numbers match the runs; no em dashes.
- Key results: 50 mm/60 min even: peak 1.13 m³/s, 142 m³ flooding (J1 only). 50 mm/60 min peaked: peak 1.32 m³/s at minute 27, 587 m³ (J1 362, J2 224, J3 0.6). 40 mm even: 0; 40 mm peaked: 160 m³. Worst continuity over the sweep: routing 0.12 %, runoff 0.05 %. Run time ≤ 141 ms in Node; about 2,880 steps for a 60 min storm.
- Browser: headless Chromium at 424×695 reproduces the Node numbers (50 mm even: 1.13 m³/s, 142 m³), no console errors.
- Farcaster: starter's npm run check on the static export.
- Complexity (SWMM App Complexity Meter 1.7.0, baseline HC-2026-11-10-h, HydroCouple = 100): 55.1 on 24 hand-written source files (Size 42.3, Structure 62.7, Test evidence 19.0, SWMM vocabulary 75.2); shipped page with Next.js and React bundled 68.1.
- Human review: none yet of the model parameters as a design.

## What this does not show
1. The network is invented; its numbers describe this model, not any real place.
2. Flood water is removed (ALLOW_PONDING NO, no 2D surface): flood volume is what the pipes could not take, not street depth.
3. Storm shapes are even blocks and triangles, not design storms; no return period is claimed.
4. One rain gauge over the whole 10 ha; no groundwater, RDII, water quality or controls.
5. The native comparison covers six storms on this one model, not the EPA test suite.
6. The manifest is not yet signed for swmm5-rain-cast.netlify.app.

## How to reproduce
```
npm ci
node scripts/runs.mjs <native runswmm built from EPA v5.2.4>   # writes lib/runs.json
node scripts/verify.mjs                                         # 15 checks
NEXT_PUBLIC_URL=https://swmm5-rain-cast.netlify.app npm run build && node scripts/postbuild.mjs
node scripts/complexity.mjs <meter folder>
node scripts/build-docx.mjs
npm run check -- https://swmm5-rain-cast.netlify.app
```
Engine: `python -m ziglang cc -target wasm32-wasi -O2 -s -mexec-model=reactor -D_WASI_EMULATED_PROCESS_CLOCKS -D_WASI_EMULATED_SIGNAL -lwasi-emulated-process-clocks -lwasi-emulated-signal -I. -Iinclude -include stdlib.h -Wno-implicit-function-declaration *.c wasi_shim.c -o swmm5.wasm -Wl,--export=...` in src/solver of the v5.2.4 tag.

## Credits and licenses
- EPA SWMM 5.2.4, U.S. Environmental Protection Agency, public domain.
- farcaster-miniapp-starter by vrnvrn; @farcaster/miniapp-sdk; Next.js; React; Tailwind CSS; @bjorn3/browser_wasi_shim (MIT/Apache-2.0); Zig.
- App content and code: Robert Dickinson, 2026.

## AI use
This app was built with Claude, Anthropic's AI model, in December 2026, under the direction of Robert (Bob) Dickinson, who asked for a SWMM5 mini app where someone moves the rain and casts the result. Responsibility for the work is his. Claude designed the 10 ha model, compiled EPA SWMM 5.2.4 to WebAssembly, wrote the engine wrapper, the screens and the figures, ran the storm sweep and the native comparison, and drafted the Doc essay, this summary and the .docx. Checks are mechanical: the WebAssembly report is compared line by line with a native build on six storms, the app's flood totals with the engine's own report, and the Farcaster manifest with the starter's validator. No person has yet reviewed the model's parameters as a design.

## Changes
- 1.0.0 (2026-12-09): first release.
