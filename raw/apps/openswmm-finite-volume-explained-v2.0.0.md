---
name: How OpenSWMM Solves Finite Volume
file: openswmm-finite-volume-explained.html
version: 2.0.0
date: 2026-11-18
author: Robert Dickinson
links: {netlify: not yet deployed, artifact: see delivery, repo: none}
engines:
  - {name: OpenSWMM, version: 6.0.0-alpha.3, branch: develop, commit: 8dd7387c, license: Apache-2.0}
  - {name: legacy wrapper, version: 5.3.0-beta.3, note: shipped in the same tree, unmodified EPA source}
source_read: {tree_date: "07 Oct 2026 02:38 -0400", superseded_commit: df8df28d, note: df8df28d was force-pushed away and no longer exists}
units: US customary (ft, cfs); g = 32.2 ft/s^2, the engine's internal value
ai_use: built with Claude (Anthropic); see AI use
---

# How OpenSWMM Solves Finite Volume: the FLOW_ROUTING FV solver, read off develop and run in the browser

## In one sentence

OpenSWMM now ships a finite-volume link solver beside dynamic wave, and this page runs its actual kernels in your browser: still water holds to 2e-15 ft and the Stoker shock lands 0.41 cells from where theory puts it.

## In one paragraph

The engine cuts every conduit into cells and writes the Saint-Venant equations in conservation form, so volume is exact rather than merely tracked. Its kernels are ported here line for line and run live against closed-form dam-break solutions, scored by the engine's own criteria: Ritter 1.180 percent relative L1 inside the fan against a 3 percent gate, Stoker 0.446 percent, mass conserved to one part in 10^15. The page was first built in August and rebuilt in November, and the rebuild matters: the junction stopped being a storage bucket, which retired a time-step bound this page used to teach and removed most of the reported cost penalty. The manual still teaches the old model.

## What it does

Explains the explicit finite-volume link solver that OpenSWMM 6 ships beside dynamic wave, pinned to one
commit of the `develop` branch. It does not only describe the scheme: the solver's kernels are ported to
JavaScript line for line and run in the browser over a real reach, scored live against closed-form
dam-break solutions. Ten tabs cover the closure, one Riemann face, a running reach, time stepping, the
substep pipeline with fourteen verbatim source blocks, the option set, an About tab and a Doc essay.
Built 2026-08-11 on commit df8df28d and rebuilt 2026-11-18 on 8dd7387c; the rebuild exists because the
junction model changed and made several of the first build's claims false.

## How it computes

Ported kernels, each a line-for-line translation of the named C++:

- Closure: `areaOfDepth`, `widthOfDepth`, `i1OfDepth`, `depthOfArea`, `celerity` from `FvKernels.hpp`.
  Preissmann slot folded into A(h) and T(h); `T_slot = g*A_full/c^2` from FV_SLOT_CELERITY, capped at
  0.05*w_max; taper over [0.985257*y_full, y_full] with ramp phi(s) = s^2(3-2s), C1 at both ends.
- Inversion: Brent on the solver's own forward closure, function values only, off a 129-sample
  area-uniform table; closed form above the crown. SWMM's Y-tables are deliberately not used.
- Flux: hydrostatic reconstruction z* = max(z_L, z_R) (Audusse 2004), Davis signal speeds with dry-bed
  forms v -/+ 2c, HLL (not HLLC) for hydraulics. Audusse correction g*(I1(h_K) - I1(h*_K)) applied to
  momentum only, per face side.
- Sources: semi-implicit Manning `q/(1 + dt*rough*|u|/R^(4/3))`, semi-implicit local losses, positivity
  scale `min(1, V/(dt*sum F_out))` set by the exporting side alone and applied to mass and momentum in place.
- Reach driver: written for this page, not ported. Cell-centred, reflective ends, MUSCL on (eta, v) with
  MINMOD/VANLEER/SUPERBEE at FV_ORDER 2, centred bed source at second order.

The engine's tabulated cross-section evaluator is replaced by analytic geometry (circular, rectangular
open and closed, trapezoidal). Everything else follows the source.

## Inputs and outputs

Reads nothing. Writes CSV exports (closure table, face state, reach profile, LTS schedule, options,
findings, mesh plan) and an `[OPTIONS]` snippet. All computation is in-browser; no network calls.

## Checks

Node harness `verify.js`, 31 checks, all passing on this build:

| Check | Measured | Gate |
|---|---|---|
| Still water, lake over a bump, 30 s, order 1 | 2.220e-15 ft | machine precision |
| Still water, same case at FV_ORDER 2 | 2.220e-15 ft | machine precision |
| Still water, surcharged 3 ft pipe on 0.5% grade | 3.020e-14 ft | machine precision |
| C-property residual over a 1.5 ft bed step | 2.274e-13 | machine precision |
| Ritter rel L1 inside the fan, n=800, t=20 s | 1.180 % | < 3 % (engine's own test) |
| Ritter refinement, n = 400 / 800 / 1600 | 1.884 / 1.180 / 0.717 % | monotone |
| Stoker rel L1, n=800, t=20 s | 0.446 % | < 3 % (engine's own test) |
| Stoker shock vs x0 + S*t | 0.41 cells | < 4 dx (engine's own test) |
| Mass, Ritter, 491 substeps | 6.985e-16 relative | floating-point noise |
| Mass, closed reach, 834 substeps | 6.989e-16 relative | floating-point noise |
| Depth inversion A -> h -> A round trip | 1.954e-14 ft | < 1e-12 ft |
| Riemann invariant u + 2c through the fan | 0.800 % off 2c0 | < 1 % |
| Pressurized celerity at FV_SLOT_CELERITY 100 | 100.1 ft/s vs 6.16 half full | ratio 16.3x |
| FV_ORDER 1 vs 2, Ritter n=400 t=8.4 s | 3.308 vs 2.111 % | order 2 lower |
| LTS macro cycle balance, K = 2..8 | every tier advances the same span | identity |

Scoring follows `tests/unit/engine/test_fv_solver_analytic.cpp`: relative L1 inside the fan with three
cells excluded at each end, and shock position in cells.

Code-block integrity: all 14 blocks (344 lines) are
sliced from the clone by line range at build time and compared byte for byte; the rendered block in the
browser is then stripped of its gutter and compared with its source again as an in-page gate.

That the physics core is unchanged since August is established by git blob hash, not by reading:
`FvKernels.hpp` is `38d5e6d1` in both the August tree (`67897f04`) and this one; `NetworkMeshBuilder.cpp`
and `NetworkMeshData.hpp` likewise. Eleven of fourteen blocks re-sliced at their original line numbers.

Human review: Bob's, on the findings and the framing. Everything numeric above is mechanical.

Complexity: index **54.5** on the SWMM App Complexity Meter scale (HydroCouple = 100);
shipped single file alone 50.6. Sub-indexes Size and effort 48.4, Structure 64.2, Test evidence 9.8, SWMM vocabulary 62.3.
Analyzer 1.7.0 (meter-core.js from the Meter artifact), baseline HC-2026-11-10-h, measured over 20 hand-written source files.

## What this does not show

- The engine has not been compiled or run here. No one has diffed a browser run against a CLI run.
- The cost comparison's right-hand column (about 3 % peak deviation at every resolution, wall clock at
  parity or better, SWASHES bump L1 0.105 -> 0.005, macdonald-long-sub 0.228 -> 0.006, reference
  continuity 0.024 % vs 10.9 %) is the engine authors' reporting in commit `d3fd6d1d`, quoted, not
  measured here.
- One August number did not reproduce: the FV_ORDER 1 vs 2 Ritter pair was 3.295 / 1.765 % and is now
  3.308 / 2.111 %. The August pair came from clicking the Run tab sixty frames;
  this one advances straight to t = 8.4 s. The old pair is retired. Every other number reproduced exactly.
- Scheme limits, from the manual: sub-atmospheric pressure cannot be represented; junction momentum is
  deliberately not conserved; a conduit loop closed entirely by virtual junctions cannot be meshed.
- Doc-vs-source gaps found and not resolved upstream: Chapter 8 (1,355 lines, unchanged) still teaches the
  MIN_SURFAREA junction reservoir, still presents equation (8-32) as a live constraint, and still lists the
  retired `FV_NODE_CELL_COUPLING`. The CHANGELOG still says "Seventeen FV_* keys" while the parser handles
  twenty-two, and carries no entry for the junction change at all.

## How to reproduce

```
git clone --branch develop https://github.com/HydroCouple/openswmm.engine
git -C openswmm.engine checkout 8dd7387c
node verify.js          # 31 physics checks, writes measured.json
node figdata.js         # figure series
python3 reslice.py      # relocate every code block in the tree by exact text match
python3 newblocks.py    # add the three blocks the junction rewrite needed
python3 gendata.py      # data layer
python3 assemble.py     # single file
node headless.js        # in-page gate suite under jsdom
node interact.js        # drive every control in both themes
node contrast.js        # WCAG pairs, both themes
node complexity.js      # SWMM App Complexity Meter index
node mkdocx.js          # the Word file, from the same essay.json
```

Diff base for "what changed": `git diff 67897f04..8dd7387c -- src/engine/hydraulics/fv/`.

## Credits and licenses

The solver is the work of the OpenSWMM team, Caleb Buahin and Corinne Wiesner-Friedman, with the
HydroCouple project. Engine Apache-2.0; EPA SWMM material it builds on is public domain under 17 USC 105.
Chapter 8 of the hydraulics reference manual is theirs and is the best documentation in the repository.
Analytic cases: Ritter (1892), Stoker (1957). Scheme references: Audusse and co-workers (2004),
Davis (1988), Harten, Lax and van Leer (1983), Hou and LeFloch (1994).

### NOTICE (Apache-2.0 section 4)

This product includes software developed by the HydroCouple project
(https://github.com/HydroCouple/openswmm.engine), licensed under the Apache License, Version 2.0.
Portions derive from EPA SWMM, a work of the United States Government in the public domain.

## AI use

This page was built with Claude, Anthropic's AI model, in sessions in August and November 2026, under the direction of Robert Dickinson. He chose the subject, supplied the repository, asked the questions that set the scope, and reviewed the results. Responsibility for the work is his.

What Claude did: cloned the branch and measured it; ported the solver's kernels from C++ to JavaScript line for line; wrote the reach solver that drives them, the page, its figures, its test harnesses and this text; sliced all fourteen code blocks out of the clone by line range; and for the November rebuild diffed the two trees, found the claims the junction rewrite had invalidated, and rewrote them.

How the results were checked: mechanically. Scoring against closed-form Ritter and Stoker solutions by the engine's own criteria, byte comparison of every quoted line against the clone at build time and again in the browser, and git blob hashes rather than reading to establish that the physics core is unchanged.

What no person has checked: the engine has not been compiled or run here, no one has diffed a browser run against a CLI run, and the quoted cost figures are the engine authors' reporting rather than measurements made for this page.

## Changes

`2.0.0 (2026-11-18)`: rebuilt on commit 8dd7387c. Algebraic junctions are now the only junction model, so
the node time-step bound no longer applies and the Time stepping and Setting it up tabs were rewritten; the
cost comparison replaced with both columns; options table now 22 keys with 2 retired; three new code blocks
(`update`, `junction`, `nodedt`), two of which replace blocks whose text no longer exists in the tree; added
About and Doc tabs, this .md, and the .docx; all GitHub links re-pinned after df8df28d was force-pushed away.

`1.1.0 (2026-08-11)`: added the Setting it up tab and its mesh planner.

`1.0.0 (2026-08-11)`: first build, on commit df8df28d.
