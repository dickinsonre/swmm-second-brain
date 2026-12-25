---
title: "SWMMVis Automation Explorer (app)"
type: entity
updated: 2026-12-08
sources: [S433, S429]
tags: [apps, swmm6, hydrocouple, swmmvis, python, plugins]
reviewed: 2026-12-25
---
Bob's app SWMMVis Automation Explorer explains SWMMVis Automation, Caleb Buahin's Python scripting plugin for SWMMVis, the desktop application of OpenSWMM 6, and generates a starter workspace for it. Version 1.0.0, 6 December 2026; a published artifact, no Netlify address yet [S433](../sources/S433-swmmvis-automation-explorer-app-md-v1-0-0.md).

**The plugin it describes.** HydroCouple/hydrocouple.gui.python at commit 98c1893, plugin version 0.1.0, GPL-3.0-or-later. As the app models it from the source, the plugin starts Python only when first asked, checks that Python and SWMMVis share one engine, and then lends that engine to scripts one block at a time [S433](../sources/S433-swmmvis-automation-explorer-app-md-v1-0-0.md).

**What the app does** [S433](../sources/S433-swmmvis-automation-explorer-app-md-v1-0-0.md)
- Seven labs: the layer stack, the first-use preflight, three run modes, engine leases, workspace trust and environments, tool declaration, and coupling receipts.
- A starter workspace of 11 files, with up to four tools, a coupling dry run and a small SI model, plus ten design habits for other SWMM apps.
- A one-pond model stands in for the engine. It is not SWMM.

**What was checked** [S433](../sources/S433-swmmvis-automation-explorer-app-md-v1-0-0.md)
- The app's tool rules agree with the plugin's own scanner on 46 of 47 cases; the one difference is a duplicate parameter name.
- The 4 starter tools ran under the plugin's tool-calling code with a stand-in engine and host.
- The pond against EPA SWMM 5.2.4: steady depth within 0.00007 ft (0.00002 m), two-hour volume 125,650 against 125,580 ft³ (3,558 against 3,556 m³; conversions ours).

**What it does not show** [S433](../sources/S433-swmmvis-automation-explorer-app-md-v1-0-0.md). SWMMVis was never started, the plugin was not built, and no OpenSWMM 6 engine ran. Whether the plugin can be built from public sources is not settled: `Solver.from_handle` and an engine marker file, which the plugin's README says come with an external-engine wheel, were not found on openswmm.engine swmm6_rel at cf0c1b7. The runtime is pinned for macOS arm64 only. No person has reviewed the generated Python, and Caleb Buahin and HydroCouple have not reviewed the page.

**Two plugins for one application.** SWMMVis now has two plugins in this wiki: this scripting plugin and [Openswmm-mentor (SWMMVis plugin)](openswmm-mentor.md), a guide that never changes the model [S429](../sources/S429-press-openswmm-mentor-post.md).

See [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md), [SWMM6 UX Explorer (app)](swmm6-ux-explorer.md).
