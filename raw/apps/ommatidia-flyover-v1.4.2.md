---
name: Ommatidia Flyover
file: ommatidia-flyover.html
version: 1.4.2
date: 2026-12-19
built: 2026-11-03
author: Robert Dickinson
links: {netlify: "https://ommatidia-flyover.netlify.app", artifact: "https://claude.ai/artifact/PVchfLBNcohExVSAN43Ubd", repo: none}
engines:
  - {name: EPA SWMM, version: 5.2.4, source: "tag v5.2.4, commit 7952ca8", build: "WebAssembly from Seven SWMM Engines, SHA-256 beginning 4602e507", license: public domain}
module: {file: ommatidia.js, version: 1.4.1, size_kb: 91, add_on: "ommatidia-engine.js, 667 KB"}
units: US customary (ft, in/hr, cfs). SI models converted for display
ai_use: built with Claude (Anthropic) under Robert Dickinson's direction. See AI use
---

# Ommatidia Flyover: a compound-eye creature that reads a SWMM run where flow peaks

## In one sentence
Ommatidia Flyover reads a SWMM run through moving lenses, and its demo town shows 2.7 inches of rain flooding 46 nodes when it walks to the outfall but 147 when it falls at once.

## In one paragraph
Ommatidia Flyover is a creature built from lenses that flies over a SWMM map. Outside the lenses you see the model. Inside each lens you see the run at that moment: parcels shedding water, dashes moving down the pipes and orange where a node floods. The map comes from the .inp and the run from the .out. EPA SWMM 5.2.4 runs in the page, compiled to WebAssembly. The .out reader matched 8,875,800 values against a reference reader with 0 wrong. An outside review graded version 1.3 at 74 of 100. Version 1.4.2 passes 31 of the 31 regression cases built from that review, and 1.3 passes 0. The main limit: between saved reports the app draws straight lines that SWMM never computed.

## What it does
A creature of 5 lenses (1 to 80) flies over a SWMM map. The map outside the lenses is the model from the .inp. The picture inside each lens is the run from the .out at the shown time. Each lens prints the nearest node's invert and the nearest pipe's length. The Inspector holds one node, pipe or subcatchment and reads it at the shown time. The same creature is one file, ommatidia.js, that other browser apps can add.

## How it computes
- Lens: a screen point P maps to C + m(P - C), with C the lens center and m the lens power (1.9 by default).
- Lens size: radius = max(1.4 percent of the model's long side x scale, 23 px while labels are on).
- Steering: each pipe votes for its own midpoint. Its weight is its peak over the largest peak, times a Gaussian in time centered on its own time of peak.
- The Gaussian's sigma is max(6 min, 2.5 report steps). The creature flies toward the weighted average of the votes.
- Sampling: the time of every saved report is read from the .out. The two reports around the clock are found by binary search and interpolated linearly. The clock counts from START_DATE in the .inp.
- Link width: SWMM's link capacity. For a conduit it is area over full area. For pumps and regulators SWMM stores a setting in that slot.
- Result checks: a .out is refused when fewer than half of its objects exist in the .inp. Objects the .out does not report read no data, never zero.
- Peaks come from every saved frame up to about 600 million object-frames.

## Inputs and outputs
- Reads: .inp (any SWMM5 model with [COORDINATES], with [MAP] UNITS read for the CSV), .out (SWMM5 or OpenSWMM 6 binary layout).
- Writes: the .inp as loaded, run series CSV (eye_x_map, eye_y_map, map_units), lens readings CSV (capacity_fraction, pipe_type), tendril log CSV, a 64-frame GIF of the whole app.

## Checks
- .out reader: 8,875,800 values from four models, Bellinge among them, against the SWMM Results Kit reader. 0 wrong.
- Lens depths at a report chosen by its own timestamp: 5 of 5 match the .out, 0 ft difference.
- Regression suite: 31 cases from an outside review of 1.3 (74 of 100). Version 1.3 passes 0. Version 1.4.2 passes 31.
- Printed lens numbers: 400 at the default size on four models matched a separate .inp parser.
- Ommatidia Town, EPA SWMM 5.2.4: walking storm 766 cfs peak, 46 nodes flooded, 1.2 ac-ft flood volume. Uniform storm 876 cfs, 147 nodes, 14.5 ac-ft. Same 2.7 in of rain.
- Steering: the track reaches 10 of 13 trunk pipes within 4 minutes of their peaks.
- Continuity on the town: -0.04 percent runoff, 0.21 percent routing.
- Complexity: index 60.6 on the SWMM App Complexity Meter (HydroCouple = 100), analyzer 1.7.0, baseline HC-2026-11-10-h, 35 source files. Size 56.1, Structure 70.3, Test evidence 0.0, SWMM vocabulary 76.1. Shipped page alone 57.8.
- All checks are mechanical: value-by-value comparison, engine runs and scripted browser tests in headless Chromium.

## What this does not show
- A bright lens means a parcel shedding water near the town's high end, the 92nd percentile of peak runoff per acre. It gives no depth on the ground.
- The track is an average of votes. On a branching network it can sit over a block with no pipe. It can back up when pipes behind it peak late. Read it as a pointer.
- Lens numbers belong to the node and pipe nearest the +, which can sit just outside the small patch a lens shows. ID tags fade in under three seconds. The app skips any tag that would overlap, so one pass does not show every ID. Hover a lens for its full reading, or hold the object in the Inspector.
- Between saved reports the app draws a straight line. SWMM computed the saved reports and nothing between them. The Inspector tells you which case you are reading.
- The .out check compares IDs. A .out from a different storm on the same network passes it, and you get no warning.
- The canvas itself takes no keyboard input. The lens table, the Inspector and the Model time slider carry its numbers. Scripted tests checked focus and arrow keys. Nobody has tried this page with a screen reader.
- Peaks use every saved frame up to about 600 million object-frames. A larger run steps through them, and the summary flags it with peaksSampled.
- The dots inside a lens come from a random scatter, in numbers set by imperviousness and runoff. One dot is not a measurement.
- The hatch has three spacings: under 25 percent impervious, 25 to 60 and over 60. It shows a band and not a value.
- Ommatidia Town is synthetic and uncalibrated, with no dry-weather flow. No real place is modeled.
- The one-line install flies over its own copy of the map, laid on top of yours. For a true lock on your map, pass worldToScreen.
- The one-line install sees a .out only when an engine hands it across a worker message, as Seven SWMM Engines and Cymatic Synapse do. Kleinian SWMM runs its engine out of reach. The creature flew map-only there until the add-on ran the model again.
- Nobody compared this wasm build with a native build in this work. Its SHA-256 matches the build recorded in Seven SWMM Engines.

## How to reproduce
Ommatidia-evidence.zip holds the source, tests, fixtures and both result files. With Node 18 and Playwright:
```
node test/t_regress.js dist/standalone mine   # regression suite on this build
node test/t_regress.js test/v13 old           # the same cases on version 1.3
node tools/complexity.js                      # the complexity measure
```

## Credits and licenses
- Look: a screenshot of the post "ommatidia" by Kat the Poet Engineer (@poetengineer__). Independent build from that one image. None of her code was seen or used.
- EPA SWMM 5.2.4 (public domain), compiled to WebAssembly, from Seven SWMM Engines.
- SWMM Results Kit 1.0.0, reference reader for the .out test.
- SWMM App Complexity Meter analyzer 1.7.0, copied unchanged.
- Bellinge test network: Nedergaard Pedersen et al. 2021, CC BY 4.0, used for testing only.
- No license is stated for the page.

## AI use
Claude, Anthropic's AI model, built this app and wrote this essay in a Claude session that began on 3 November 2026. Robert (Bob) Dickinson directed the work. He chose the project, supplied the screenshot and set the standing rules the app follows. He steered each version:

- 1.1: a smaller fly with IDs, node inverts and pipe lengths in the lenses.
- 1.2: a fly smaller against the model and nodes and links that stand out. Also a GIF of the whole app and light green subcatchments.
- 1.3: a hatch for the subcatchments, lenses sized to hold the numbers and a map that slides to keep the fly in view.
- 1.4 and 1.4.1: the fixes from an outside review of 1.3. The review file names no tool. Its links point to chatgpt.com, so this text takes it to be ChatGPT, from OpenAI.
- 1.4.2: this Doc rebuilt on 19 December 2026 to his newer Doc rules, after he pointed out they were not fully applied. ommatidia.js and the engine did not change.

Claude wrote ommatidia.js, the app and the town generator. It also wrote the tests, the figures, the app's .md and this text. For 1.4 it reproduced the review's findings, wrote the regression suite and made the repairs. ChatGPT, on that reading, wrote the review and nothing in this build.

Claude reused three things from Seven SWMM Engines: the SWMM 5.2.4 wasm build, the worker pattern and the color tokens. The SWMM Results Kit served as the reference reader. The complexity box uses the SWMM App Complexity Meter's own analyzer, copied unchanged. The look follows one screenshot of Kat the Poet Engineer's post. Claude saw none of her code.

The checks listed above are mechanical: value-by-value comparison, engine runs and scripted browser tests. A machine wrote the review, so it does not count as a person's check. Nobody has run the app on a physical phone, on a GPU or with a screen reader. Bob is responsible for what is published.

## Changes
- 1.4.2 (2026-12-19): the Doc tab and .docx rebuilt to Bob's Doc rules (what is unique, three summary sizes, questions and answers, section lines, related apps, complexity box, run link). This .md added and embedded. ommatidia.js and the engine unchanged.
- 1.4.1 (2026-11-03): second pass on the outside review: pipe depth in the Inspector, a table of lens readings, pipe_type in the lens CSV.
- 1.4 (2026-11-03): fixes from the outside review of 1.3. 31 regression cases.
- 1.3: hatched subcatchments, lenses sized to their numbers, map follows the fly.
- 1.2: smaller fly, light green subcatchments, a GIF of the whole app.
- 1.1: IDs, inverts and pipe lengths in the lenses.
- 1.0 (2026-11-03): first version.
