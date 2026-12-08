---
name: SWMMVis Automation Explorer
file: swmmvis-automation-explorer.html
version: 1.0.0
date: 2026-12-06
author: Robert Dickinson
links: {netlify: none yet, artifact: https://claude.ai/artifact/U1P1BU6tszkDSgCgvqWN64, repo: none}
subject: {repo: HydroCouple/hydrocouple.gui.python, commit: 98c1893, commit_date: 2026-12-06, plugin_version: 0.1.0, license: GPL-3.0-or-later}
engines:
  - {name: none in the page, note: "a one-pond model stands in for the engine; it is not SWMM"}
  - {name: EPA SWMM, version: 5.2.4, source: swmm-toolkit 0.17.0, use: reference runs at build time only, license: public domain}
units: SI (m, m3/s, m3)
ai_use: built with Claude (Anthropic); see AI use
---

# SWMMVis Automation Explorer: how HydroCouple's Python plugin for SWMMVis works, and a template to reuse

In one sentence: SWMMVis Automation lets Python work on a live SWMM model by lending the engine briefly, never handing it over; this app lets you operate those rules, and its tool rules match the plugin's own scanner on 46 of 47 cases.

In one paragraph: SWMMVis Automation is a Python scripting plugin for SWMMVis, the desktop application for OpenSWMM 6, written by Caleb Buahin and published in HydroCouple/hydrocouple.gui.python. It starts Python only when first asked, checks that Python and the application share one engine, and then lends that engine to scripts for one block at a time. This app models those rules from the source at commit 98c1893, lets you operate them, and generates a starter workspace. Its tool rules agree with the plugin's own scanner on 46 of 47 cases, and its 4 starter tools run under the plugin's tool-calling code with a stand-in engine. Nothing here has run inside SWMMVis, and no OpenSWMM 6 engine ran.

## What it does

It explains SWMMVis Automation (HydroCouple/hydrocouple.gui.python, plugin id org.hydrocouple.swmmvis.python, by Caleb Buahin) by modelling its rules in a browser page. Seven labs cover the layer stack, the first-use preflight, the three run modes, engine leases, workspace trust and environments, tool declaration, and coupling receipts. It generates a starter workspace of 11 files for use inside SWMMVis and lists ten design habits for other SWMM apps. It is for engineers who script SWMM models and for anyone building tools around a SWMM engine. It contains no part of the plugin and runs no engine.

## How it computes

- First use (`SAE.firstUse`): the order of checks follows `evaluatePreflight()` in src/Preflight.cpp. Fail when the manifest has no engine ABI tag; when the marker tag differs; when `openswmm.engine.abi_tag()` differs; when images cannot be listed; when engine images != 1; when OpenMP runtimes > 1. The bindings are imported only when the marker tag equals the host tag.
- Run modes (`SAE.CALLS`): a table of 8 calls by 3 modes, from README.md, src/RunController.hpp, src/HostApi.hpp and python/swmmvis/_model.py. Leases (`Instance.solver`, `Instance.native_edit`, `Scope.end`) and `Run.wait` are GUI-thread only; a job edits with `inst.apply`.
- Read guard (`SAE.guard`): rules of python/swmmvis/_guard.py. Catalog effects for the 10 members shown were copied from python/openswmm/engine/catalog.json at HydroCouple/openswmm.engine swmm6_rel cf0c1b7 (1,426 members: 458 property, 264 read, 478 write, 143 structural, 83 file).
- Tool rules (`SAE.scanTool`): the acceptance rules of python/swmmvis/_toolscan.py applied to a tool spec: id `^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$`, tags `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` (1 to 64), toolset at most 7 folders, 16 parameter types with their option checks. `SAE.pyToolFile` writes the Python file.
- Pond model (`SAE.runToy`): A dh/dt = Q_in - C_w L (h - z_c)^1.5, zero flow while h <= z_c. A = 55 m2, Q_in = 0.5 m3/s, C_w = 1.84, L = 2 m, T = 7200 s, midpoint rule, dt = 1 s. Steady depth = z_c + (Q_in / (C_w L))^(2/3).
- Coupling (`SAE.couple`): windows as in `swmmvis.coupling.windows` (equal windows, the last may be shorter). Per window: volume = export difference; rate = volume / (end - start); requested = rate (end - start); applied = min(requested, room left); rejected = requested - applied. Pass when |requested - exported| <= 1e-9 max(1, |exported|) and |requested - applied - rejected| <= the same limit. The downstream cell and its limit are invented for the page.
- Run record (`SAE.runRecord`): field names from `runRecord()` in src/RunController.cpp.

## Inputs and outputs

- Reads: nothing from disk. Part C of the Template tab takes pasted .inp text and hashes it with SHA-256 (SubtleCrypto).
- Writes: a workspace .zip (stored, CRC-32) with swmmvis-workspace.json, requirements.txt, README.md, first_look.py, snapshot_run.py, tools/*.py (up to 4), coupling/dry_run.py, models/weir_si.inp; single .py files; CSV tables (host methods, run-mode table, pond series, coupling receipts, ten habits); receipts.json; run.json; a GIF or WebM walkthrough.
- weir_si.inp: FLOW_UNITS CMS, DYNWAVE, 2 h. J1 (0.5 m3/s baseline inflow), C1 (100 m, 1 m circular, n 0.013), J2, W1 (TRANSVERSE, crest 0.5 m, coefficient 1.84, RECT_OPEN 1 m by 2 m), O1 (FREE).

## Checks

| Check | Against | Result |
|---|---|---|
| Tool acceptance rules | the plugin's scanner, `_toolscan.py` at 98c1893, on 47 cases | 46 agree: 22 accepted with equal catalog fields, 24 refused by both. 1 known difference, 0 unexpected. |
| Starter tool files | the same scanner | 4 files, 4 tools read, 0 errors |
| Starter tool bodies | the plugin's `call_tool` and `ToolContext`, with a stand-in engine and host | 4 of 4 ran; 11 Tool.publish and 2 Run.progress calls recorded |
| Starter Python files | Python's compiler; ruff 0.16.9, rules E, F, I and W, and its formatter | 7 files compile; 0 findings; nothing to reformat |
| The pond model | EPA SWMM 5.2.4 from swmm-toolkit 0.17.0, crest at 0.5 m and 1.2 m | steady depth within 0.00002 m; two-hour volume 3,558 against 3,556 m³, and 3,520 against 3,523 m³ |
| The workspace zip | Python's zipfile module | 11 entries, no bad entry |
| The page itself | headless Chromium, both themes | 85 of 85 checks pass; no console errors |

- Scanner parity detail: the known difference is a duplicate parameter name. `ast.parse` accepts `def f(ctx, x, x)`; `compile()` raises SyntaxError. The plugin's scanner therefore catalogs the tool; the app refuses it.
- Pond against EPA SWMM 5.2.4 (report header "VERSION 5.2 (Build 5.2.4)"): steady depth at J2 0.76429 vs 0.76427 m (crest 0.5 m) and 1.46429 vs 1.46427 m (crest 1.2 m). Two-hour outfall volume 3558 vs 3556 m3 and 3519.5 vs 3523 m3. SWMM flow routing continuity error 0.029% and 0.513%. A = 55 m2 was fitted to the stored volume; depths are not fitted.
- Coupling: interval 300 s gives 24 windows and passes; interval 420 s gives 18 windows, the last 60 s, and with the rate bug the driver loses 25.7 m3 and the run fails.
- Raw size counts (not the SWMM App Complexity Meter's): 18 source files, 3,466 lines, 563 routines, 904 decision points. No index against HydroCouple = 100 is given, because the Meter's analyzer could not be run in the build session.
- Human review: none yet.

## What this does not show

1. SWMMVis was never started; the plugin was not built or run.
2. `Solver.from_handle` and the `_external_engine.py` marker were not found under python/ on HydroCouple/openswmm.engine swmm6_rel at cf0c1b7; the README says they come with an external-engine wheel. Whether the plugin can be built from public sources today is not settled.
3. No OpenSWMM 6 engine ran. The pond was checked only against EPA SWMM 5.2.4, at steady state and total volume, on one network.
4. The starter tools ran against a stand-in engine and host: the glue is proven, the engine calls are not.
5. The downstream cell's rejection rule is invented.
6. The editor, language server and console are described only.
7. The plugin's runtime is pinned for macOS arm64 only (README, "Base runtime").
8. No person has reviewed the generated Python or the page's code line by line.

## How to reproduce

```sh
git clone https://github.com/HydroCouple/hydrocouple.gui.python.git plugin && git -C plugin checkout 98c1893682a822df25221d4d4631b39a322e7ae6
node tests/parity.js plugin/python/swmmvis/_toolscan.py scratch/parity      # 46 of 47
node tests/starter.js scratch/starter starter/models/weir_si.inp            # writes the 11 files
python3 -I -B tests/harness.py plugin/python scratch/starter scratch/harness # 4 of 4
python3 tests/ref_swmm5.py starter/models/weir_si.inp scratch/ref           # needs swmm-toolkit
node tests/core.test.js && node tests/browser.js                            # logic and page checks
node tools/facts.js plugin scratch > build/facts.json && node build.js
```

## Credits and licenses

- SWMMVis Automation (openswmm.gui.python): Caleb Buahin and HydroCouple contributors, GPL-3.0-or-later. Described here; none of its files are reproduced.
- OpenSWMM engine and Python bindings: Caleb Buahin and the HydroCouple developers; branch swmm6_rel is Apache-2.0.
- EPA SWMM 5.2.4: U.S. EPA, public domain; swmm-toolkit 0.17.0 for the reference runs.
- html2canvas 1.4.1 and gif.js 0.2.0, MIT, from cdnjs, for Make a GIF.
- This page: Robert Dickinson. No license set yet. The generated starter files import a GPL-3.0-or-later package (swmmvis) and an Apache-2.0 package (openswmm); choose their license before publishing them.

## AI use

This app, its Doc, its .md and its .docx were built with Claude, Anthropic's AI model, in one session in December 2026, at the request of Robert (Bob) Dickinson. He chose the subject and asked for two things: an explanation of how the plugin works, and a template for his own SWMM work. Responsibility for the work is his.

What Claude did. It cloned and read HydroCouple/hydrocouple.gui.python at commit 98c1893, and read parts of openswmm.engine on branch swmm6_rel and openswmm.gui on branch swmm6_gui. It designed the page, wrote all of its code and text, wrote the starter workspace, drew the figures, and wrote and ran the tests.

How the results were checked. The checks are mechanical, not the AI's judgment: the comparison with the plugin's scanner on 47 cases, the run of the 4 tools under the plugin's tool-calling code, the reference runs of EPA SWMM 5.2.4, the Python compiler and ruff, and the page's own checks in a headless browser.

What no person has checked. No person has reviewed the generated Python or this page's code line by line. Nothing here has run inside SWMMVis. Caleb Buahin and the HydroCouple project had no part in this page and have not reviewed it. Bob is responsible for what is published.

## Changes

`1.0.0 (2026-12-06)`: first version.
