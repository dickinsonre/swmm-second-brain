---
title: "S433: SWMMVis Automation Explorer, app .md (v1.0.0)"
type: source
raw: raw/apps/swmmvis-automation-explorer-v1.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-06
ingested: 2026-12-08
tags: [apps, swmm6, hydrocouple, swmmvis, python, plugins]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app SWMMVis Automation Explorer, version 1.0.0 of 6 December 2026. The app explains SWMMVis Automation, the Python scripting plugin for SWMMVis, and generates a starter workspace for it. Artifact only; no Netlify address yet. Raw file: [raw/apps/swmmvis-automation-explorer-v1.0.0.md](../../raw/apps/swmmvis-automation-explorer-v1.0.0.md).

**How it was written.** The app ships this file. Its AI-use section says Claude cloned and read the plugin's repository at commit 98c1893, designed the page, wrote all of its code and text and the starter workspace, and wrote and ran the tests; Bob chose the subject and asked for an explanation and a template. "No person has reviewed the generated Python or this page's code line by line." Caleb Buahin and the HydroCouple project "had no part in this page and have not reviewed it."

**Claims worth keeping** (copied from the file)
- The subject: SWMMVis Automation, plugin id org.hydrocouple.swmmvis.python, by Caleb Buahin, in HydroCouple/hydrocouple.gui.python, commit 98c1893 of 6 December 2026, plugin version 0.1.0, GPL-3.0-or-later. SWMMVis is the desktop application for OpenSWMM 6.
- How the plugin works, as the app models it from the source: it starts Python only when first asked, checks that Python and the application share one engine, and lends that engine to scripts for one block at a time.
- The app has seven labs: the layer stack, the first-use preflight, three run modes, engine leases, workspace trust and environments, tool declaration, and coupling receipts. It writes a starter workspace of 11 files and lists ten design habits for other SWMM apps.
- Its tool-acceptance rules agree with the plugin's own scanner on 46 of 47 cases: 22 accepted with equal catalog fields, 24 refused by both. The one difference is a duplicate parameter name, which `ast.parse` accepts and `compile()` refuses.
- The 4 starter tools ran under the plugin's tool-calling code with a stand-in engine and host: 11 Tool.publish and 2 Run.progress calls recorded.
- The engine catalog read at openswmm.engine swmm6_rel cf0c1b7 has 1,426 members: 458 property, 264 read, 478 write, 143 structural, 83 file.
- The page's one-pond stand-in (it is not SWMM) against EPA SWMM 5.2.4: steady depth 0.76429 against 0.76427 m with the crest at 0.5 m; two-hour outfall volume 3,558 against 3,556 m³, and 3,519.5 against 3,523 m³ with the crest at 1.2 m.
- Coupling: a 300 s interval gives 24 windows and passes; 420 s gives 18 windows, the last 60 s, and with the rate bug the driver loses 25.7 m³.
- Not shown: SWMMVis was never started and the plugin was not built or run. `Solver.from_handle` and the `_external_engine.py` marker were not found under python/ at cf0c1b7, so "whether the plugin can be built from public sources today is not settled". No OpenSWMM 6 engine ran. The plugin's runtime is pinned for macOS arm64 only.
- License: the page has none set yet; the starter files import a GPL-3.0-or-later package and an Apache-2.0 package, so their license must be chosen before they are published.

**Feeds:** [SWMMVis Automation Explorer (app)](../entities/swmmvis-automation-explorer.md), [Openswmm-mentor (SWMMVis plugin)](../entities/openswmm-mentor.md).
