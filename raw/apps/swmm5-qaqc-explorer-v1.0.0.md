---
name: SWMM5 QA/QC Explorer
file: swmm5-qaqc-explorer.html
version: 1.0.0
date: 2026-11-20
author: Robert Dickinson
links: {netlify: none yet, artifact: private Claude artifact, repo: https://github.com/SWMMBobSWMM6/swmm5-qaqc}
engines:
  - {name: swmm5-qaqc, base: EPA SWMM 5.2.4, source: tag v5.2.4 commit 7952ca837988b1c32f791812eccc9fd64547e093, license: public domain, wasm_sha256: 9fcbfd0f29e44c99e7afc36f1b197134dba43107bac38e18493daee08940870d}
  - {name: swmm6-qaqc, base: OpenSWMM Engine 6.0.0-alpha.4, branch: swmm6_rel, commit: da2b248937c85b6caf453044c4bc98b3f1de41c1, license: Apache-2.0, wasm_sha256: 3766ad155109d6f3dfdd48d869be68b5ee6b295a870ef3385f59f2a4ae38cdb8}
engine_repo_commit: 0100014
units: the model's FLOW_UNITS; the three sample models are US customary (CFS, ft)
ai_use: built with Claude (Anthropic, Claude Fable 5.2); see AI use
---

# SWMM5 QA/QC Explorer: run SWMM engines that write out what the solver computed

## In one sentence

This page runs EPA SWMM 5.2.4 and OpenSWMM 6 with 130 extra output variables written by the solver itself, and shows that on 113 models the extra output changed none of 160,591,429 standard values.

## In one paragraph

The dynamic wave solver in SWMM works out six momentum terms, three areas and two weighting factors for every conduit at every routing step, then keeps only the flow. This engine stores those working values as the solver computes them and writes them into the standard binary output file after the pollutants: 67 for each link, 20 for each node, 37 for each subcatchment and 6 for the system. The same list is carried into OpenSWMM 6, which fills 87 of the 130. On 113 models the report file and every standard value are identical to the unmodified engine. Four identities hold on about 10 million link-periods. Most of the other variables have no independent check yet.

## What it does

The page embeds two WebAssembly engines from github.com/SWMMBobSWMM6/swmm5-qaqc and runs a SWMM .inp in the browser. Beside the standard results the engines write the dynamic wave solver's own intermediate values to the binary output file: 130 variables in the SWMM5 version (67 link, 20 node, 37 subcatchment, 6 system) and 87 of the same list in the SWMM6 version (64 link, 18 node, 5 system). The page plots any of them, rebuilds a conduit's flow from the reported momentum terms, decodes the output file header, and reruns the null-effect check on the loaded model. It is for modelers who want to see why the solver gave the flow it gave.

## How it computes

- Capture, SWMM5: `dwflow.c` `dwflow_findConduitFlow` copies 34 doubles per link into a slot (`QAQC_LINK(j)`) after the terms are computed; `dynwave.c` `setNodeDepth` copies 12 per node. The solver never reads a slot. Every added or changed engine line is tagged `QAQC:`.
- The flow update captured (`dwflow.c`, EPA 5.2.4):
  `denom = 1.0 + dq1 + dq5;  q = (qOld - dq2 + dq3 + dq4 + dq6) / denom;`
  with `dq1 = dt*roughFactor/pow(rWtd,1.33333)*fabs(v)`, `dq2 = dt*GRAVITY*aWtd*(h2-h1)/length`, `dq3 = 2*v*(aMid-aOld)*sigma`, `dq4 = dt*v*v*(a2-a1)/length*sigma`, `dq5 = findLocalLosses/2/length*dt`, `dq6 = link_getLossRate*2.5*dt*v/length`.
- Output: `output.c` appends the QA/QC values to each object's record after the pollutants. Header code of a QA/QC variable = 1000 + catalog index. Values are those of the last evaluation in the routing step that reached the report time; they are not interpolated.
- Capture, SWMM6: the kernel's existing `traceLinkTerms` hook fills a store in `SimulationContext`; `DefaultOutputPlugin` writes it. Areas are conveyance areas (limited to the full area). `LINK_FULLSTATE` is 0 to 3 in both engines.
- The page's own arithmetic (`src/core.js`): rebuilt flow = (QOLD/b - DQ2 + DQ3 + DQ4 + DQ6) / AKON x b, b = barrels from [XSECTIONS]; residual = rebuilt - LINK_VENANT. Four identities, tolerance relative 5e-4, on link-periods with LINK_TS > 0 and AKON > 0:
  a) AKON = 1 + DQ1 + DQ5; b) DQ5 = UPHLoss + DNHLoss + MIDHLoss; c) AWTD = A1 + (AMID - A1) x RHO; d) VENANT x AKON = QOLD - DQ2 + DQ3 + DQ4 + DQ6.
- Null-effect check in the page: the model is run twice per engine (QA/QC on, off); every standard value is compared as a 32-bit pattern and the report text line for line apart from run-time lines.
- Engines are gzip-packed and base64-embedded; each run uses a fresh Web Worker and a fresh module instance.

## Inputs and outputs

- Reads: a SWMM5 .inp (three embedded samples, or the user's file). Models that read external files will not find them.
- The only change the page can make to a model: the `REPORT_STEP` line of [OPTIONS], when the user picks a report step.
- Writes (Export): the .out and .rpt of each engine, the .inp as run, the plotted series as CSV, the variable catalog as CSV and JSON, this file.
- The .out is the standard SWMM binary layout (magic 516114522). A reader that takes variable counts from the header reads it unchanged.

## Checks

Mechanical checks of the engines, from the repository (commit 0100014), 113 BatchSWMMRunner sample models, 10 of which stop with an input error:

| Check | SWMM5 native | SWMM5 WASM | SWMM6 native | SWMM6 WASM |
|---|---|---|---|---|
| Control | EPA 5.2.4 from tag | stock 5.2.4 compiled to WASM | unmodified OpenSWMM da2b2489 | its own --stock mode |
| Output off: .out byte-identical | 113/113 | 113/113 | 113/113 | n/a |
| Output on: report identical | 113/113 | 113/113 | 113/113 | 113/113 |
| Output on: standard values bit-identical | 103/103, 160,591,429 values | 103/103, 160,591,429 | 103/103, 160,599,317 | 103/103, 160,599,317 |
| Identity failures / link-periods | 0 / 10,085,911 | 0 / 10,086,018 | 0 / 10,151,456 | 0 / 10,162,934 |
| Last SYS_CE = report continuity error | 84/84 | 84/84 | not ported | not ported |

SWMM5 against SWMM6 QA/QC values, on 5,576,520 link-periods in 64 models where the standard link results are bit-identical: 50 of 67 link variables agree on at least 99.9% (relative 1e-4). Lowest: LINK_W1 94.66%, LINK_DQ1 98.26%, LINK_TS 98.28%.

Checks made by this page's build (`tools/gen-data.js`, embedded engines run in Node, 2026-11-20):

| Model | Periods | SWMM5 identity d failures | SWMM5 standard values bit-identical, on vs off | SWMM6 identity d failures | SWMM6 standard values |
|---|---|---|---|---|---|
| Demo_extran1 | 32 | 0 of 287 | 3,840 | 0 of 287 | 3,840 |
| Session7_Siphon | 1800 | 0 of 17,715 | 235,800 | 0 of 17,715 | 235,800 |
| Session14_USGS_Miami | 45 | 0 of 153 | 7,290 | 0 of 153 | 7,290 |

Worked example, Demo_extran1, link 1600, 01:45, SWMM5: QOLD 71.9845, DQ1 0.201133, DQ2 -14.5871, DQ3 -0.000266007, DQ4 -0.1077, AKON 1.20113; rebuilt 71.9851 cfs, LINK_VENANT 71.9851 cfs. Largest residual on that link over 480 one-minute periods, both engines: 0.00004 cfs.

Browser test (`test/smoke.js`, headless Chromium, 2026-11-20): 40 of 40 checks passed. Both engines were run in the browser on the three sample models; identities and the worked example matched the Node runs; the null-effect check passed for both engines; the walkthrough recorded as GIF.

Complexity: the SWMM App Complexity Meter's analyzer was not run in this build; raw counts are 2,683 non-blank lines of hand-written source in 13 files, 475 functions, 9 tabs, 9 figures.

Human review: none.

## What this does not show

1. That the 5.2.4 solver is right. The variables report what it computed.
2. That the 112 variables outside the identities and the continuity check are right (all node and subcatchment variables, 50 link variables, 5 system variables).
3. That each definition is the one the 2017 build used. Four of its files were read (enums.h, dwflow.c, link.c, node.c). LINK_AKON, LINK_UP_N_AREA, LINK_DN_N_AREA and LINK_SWMM3/4/5 are this port's reading and are not confirmed by Robert Dickinson.
4. Not ported: NODE_UH1 to UH3, groundwater internals, snow melt, LID, several infiltration states, SYS_SNOWFALL. SWMM6 does not fill LINK_R2, LINK_W2, LINK_F2, NODE_Infil, NODE_Evap, SYS_CE or any subcatchment variable.
5. The cause of the routing-step difference between the engines at capture (LINK_TS agrees on 98.28% of compared records).
6. SWMM5 under OpenMP; SWMM6 with dynamic slot, semi-implicit continuity, virtual junctions or unsteady friction, or at another commit.
7. The page in Firefox or Safari, on a phone, or inside the published artifact frame beyond what the headless Chromium test covers. The GIF export was run in headless Chromium only.
8. Any review by a person of the engine changes or of this page.

## How to reproduce

- Engines and the 113-model checks: clone the repository, `tests/run_all.sh <EPA v5.2.4 checkout> <folder of .inp> <work dir>`; SWMM6: `scripts/build_swmm6.sh <work dir>`.
- This page: `node tools/gen-data.js` (runs the samples in both engines, writes build/data.json), `node build.js`, `node build-docx.js`, `node test/smoke.js`.
- Worked example: load Demo_extran1, engine SWMM5, report step as in the file, Momentum tab, conduit 1600, period 7 of 32.

## Credits and licenses

- EPA SWMM 5.2.4: U.S. Environmental Protection Agency, public domain. Engine design by Lewis Rossman. The USEPA does not endorse this product.
- OpenSWMM Engine: Copyright 2026 HydroCouple Developers, Apache License 2.0, https://github.com/HydroCouple/openswmm.engine (branch swmm6_rel, commit da2b248937c85b6caf453044c4bc98b3f1de41c1). Lead developer Caleb Buahin. Engine sources were modified to add the QA/QC output; changed files carry modification notices. The upstream NOTICE is reproduced in the page (About, Licenses) and in the repository. This is not a release of OpenSWMM Engine or of HydroCouple.
- The variable list: Robert Dickinson's SWMM5.013_QAQC build (2016-2017, with parts from CDM in 2006).
- html2canvas 1.4.1 (Niklas von Hertzen, MIT), gif.js 0.2.0 (Johan Nordberg, MIT).
- This page's own code: MIT, Copyright 2026 Robert Dickinson.

## AI use

This page and the engines it runs were built with Claude, Anthropic's AI model (Claude Fable 5.2), on 19 and 20 November 2026, under the direction of Robert (Bob) Dickinson. He asked for his SWMM5 QA/QC version to be extracted, built for WebAssembly, put on GitHub and given a SWMM6 version. He said the solver, not the app, must compute the variables, pointed to his 2017 source, and asked for this app. Responsibility for the work is his.

What Claude did. It read four files of the 2017 source, designed and wrote the capture and output code for both engines, built them natively and to WebAssembly, wrote the readers, the tests and the repository documents, wrote this page, its figures and this text, and ran every check reported here.

How the results were checked. The checks are mechanical. The engines were compared byte for byte and bit for bit with the unmodified engines on 113 models, and four identities were tested on about 10 million link-periods. This page's build runs its three sample models through both embedded engines and repeats the checks. The page was loaded in a headless Chromium browser and both engines were run there.

What no person has checked. No one has reviewed the C or C++ changes or this page's code, rerun the checks on another machine, or confirmed the definitions that were written from the 5.2.4 source instead of read from the 2017 build. 112 of the 130 variables have no independent check.

## Changes

`1.0.0 (2026-11-20)`: first version. Both QA/QC engines embedded; Run, Momentum, Variables, File, Evidence, Findings, About and Doc tabs.
