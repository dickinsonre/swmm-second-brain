---
title: "S482: SWMM5 RASPIPE README, app 1.4.1, engine 1.3.1 (15 December 2026)"
type: source
raw: raw/notes/swmm5-raspipe-readme-2026-12-15.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [swmm5, raspipe, hec-ras, engines]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-raspipe at main 8db890e (15 December 2026, the merge of release 1.4.1). Raw file: [raw/notes/swmm5-raspipe-readme-2026-12-15.md](../../raw/notes/swmm5-raspipe-readme-2026-12-15.md).

**How it was written.** Its AI-use section: built with Claude in November 2026 at Bob's request; Bob "installed HEC-RAS 7.0.2 and ran it on his own machine for version 1.4, asked for a Lean proof of the engine's own code and merged its two fixes for version 1.4.1". "He has not yet reviewed this build as a whole." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- "This is not HEC-RAS and contains no HEC code." "Its results have been compared with HEC-RAS 7.0.2 runs of four of HEC's EXTRAN examples, and they differ."
- Ten `RASPIPE_*` options; without `FLOW_ROUTING RASPIPE` the `.out` is byte-identical to stock on 4 of 4 control decks. Deck `MAX_TRIALS` is ignored.
- Browser engine against native: 42 of 48 runs byte for byte; on the others the largest flow difference was 0.01 cfs on an 8 cfs link.
- What was found: pump into a full pipe, pencil, RASPIPE and EXTRAN 4.599 cfs, SLOT 5.141; wave down 8,000 ft of pipe, independent solver 14.97 cfs, RASPIPE 14.64, stock 13.05; HEC-RAS 7.0.2 on EXTRAN 1, mean head difference 0.192 ft for RASPIPE, 0.111 ft with `RASPIPE_PRESSURE_AREA 12.566`, 0.382 ft for EPA 5.2.4.
- 1.4.1: RP-20 and RP-21 fixed (found by the Lean proof); RP-22 added and not changed. 58 of 63 decks byte-identical to 1.4.
- "The wave reference came from the same AI session as the engine."

**Feeds:** [SWMM5 RASPIPE](../entities/swmm5-raspipe.md), [HEC-RAS](../entities/hec-ras.md).
