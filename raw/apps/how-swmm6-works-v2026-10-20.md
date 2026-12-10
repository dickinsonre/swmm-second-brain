---
name: How SWMM6 Works
file: how-swmm6-works.html
version: 2026-10-20
date: 2026-10-20
written: 2026-12-10
author: Robert Dickinson
links: {netlify: none found, artifact: "https://claude.ai/artifact/YY7tW6aLMwA7fRqdDGfYbz", repo: none}
engines: none run (the page reads the source of OpenSWMM Engine 6.0.0-alpha.4, HydroCouple/openswmm.engine, branch swmm6_rel, commit 93421ef; the engine was not compiled or run)
units: US customary (ft, cfs, s)
ai_use: "This summary was written by Claude (Anthropic) from the published page. The page says Claude read the source, wrote the eleven scenes, the narration, the Doc essay and its figures on 20 October 2026 at Robert Dickinson's request. See AI use."
written_from: "the published Claude artifact https://claude.ai/artifact/YY7tW6aLMwA7fRqdDGfYbz, version 1792548763-c36f (index.html, 187,292 bytes, SHA-256 2350f6d5d9f179a3782ca6b80f2f9df82175ed5a7dcce1122605389e44f2eb50), its text read in headless Chromium on 2026-12-10. Nothing was run to write this file."
---

# How SWMM6 Works: an eleven-scene film of the OpenSWMM Engine, read from its source

## In three points
- **What:** An animated film in eleven scenes, with narration, an About tab and a Doc essay, showing how the OpenSWMM Engine (SWMM6) runs a model: from input text to columns, the time step, runoff, the routing step, dynamic wave iteration, finite-volume cells inside pipes, the 2D surface, the aquifer, and writing results.
- **So what:** Every default, keyword and line number on the page was read from the swmm6_rel branch at commit 93421ef, and the build script re-opens each cited line and checks its text: 89 of 89 passed. Counted line by line, the new engine is 3.8 times the size of the old one (231,919 lines of C++ in src/engine against 60,304 lines of C in src/legacy).
- **Now what:** Use it as a map before reading the source, or as one picture per idea for teaching. The engine was not compiled or run for the page; behavioural figures come from the authors' comments in the source and say so.

This summary was written after the fact from the published page. The page shows no version number of its own; the version above is the date the page names. Every number below is copied from the page. Nothing was run to write this file.

## What it does

The film's scenes: 1 Two engines in one repository; 2 A run is a state machine; 3 Input becomes columns; 4 Picking the time step; 5 Runoff keeps its own clock; 6 One routing step, in order; 7 Dynamic wave: iterate until heads settle; 8 Finite volume: many cells per pipe; 9 Water on the ground: the 2D surface; 10 Water under the ground: the aquifer; 11 Closing the books, writing the results. Each scene has an "In the source" panel naming the files and lines behind it. The page has Play, scene-by-scene stepping, speed control (0.5x, 1x, 2x), a GIF maker and dark, light and auto themes.

The repository carries two engines: src/legacy, the EPA SWMM 5 lineage in C, wrapped as 5.3.0-beta.3, and src/engine, the new OpenSWMM Engine 6.0.0-alpha.4 in C++20. The page says about a quarter of the new engine is machinery the old one never had: the 2D surface with its aquifer, and the finite-volume pipe solver. Numbers read from the source are real; values tagged "example" or "illustrative" on the stage only make the diagram move.

## Checks (as stated on the page)

- 89 cited lines re-read against the source at commit 93421ef by the build script: 89 of 89 passed.
- Option keywords confirmed in the parsers; line counts made by script.
- The GIF encoder decoded by Pillow with no pixel mismatches over 345,600 pixels.

## What this does not show

The engine was not compiled or run. No person has yet reviewed the narration against the source line by line, and nobody from the OpenSWMM team has reviewed it. The source has moved since commit 93421ef (20 October 2026); later commits are not reflected.

## Credits and licenses

Sources named on the page: HydroCouple/openswmm.engine at 93421ef; pull request #135, the 25-commit push of 19 to 20 October 2026; commit 0b4bf7a, the implicit finite-volume prototype; commit cae1762, the flap-gate tailwater fix; hydrocouple.org/projects/openswmm. OpenSWMM Engine is by HydroCouple (lead developer Caleb Buahin). No license is stated for the page.

## AI use

The page says: it was built with Claude, Anthropic's AI model, in a Claude session on 20 October 2026, at the request of Robert (Bob) Dickinson, who asked for an animation of how SWMM6 works based on Caleb Buahin's GitHub repository, chose the subject, and is responsible for publishing it. Claude read the source at commit 93421ef, chose what to show, and wrote the drawing code for all eleven scenes, the narration, the Doc essay and its figures, the GIF encoder, the build script that re-checks every cited line, and the Word version of the essay. This summary was written by Claude on 10 December 2026 from the published page.

## Changes

- 2026-10-20: the version read.
