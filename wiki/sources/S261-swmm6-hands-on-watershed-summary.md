---
title: "S261: SWMM6 Hands-On Watershed, summary written from the page (v1.1.0)"
type: source
raw: raw/apps/swmm6-hands-on-watershed-v1.1.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-08
ingested: 2026-11-17
superseded_by: S385
tags: [apps, swmm6, snow, groundwater, emulator, wasm]
drafted_by: Claude (Anthropic), from the published page
reviewed: 12/1/2026
---
**What it is.** A technical summary of the app SWMM6 Hands-On Watershed, version 1.1.0: one page that carries the OpenSWMM 6 engine compiled to WebAssembly (swmm6_rel at 137e65e of 10 September 2026, reporting 6.0.0-alpha.4), a 179.06 ac synthetic catchment with snow and groundwater, eight knobs moved by hand gestures through the webcam, and a neural-network emulator that answers while the hand moves. The idea follows Alireza Razeghi Haghighi's Riverlight post; none of Riverlight's code is used. Raw file: [raw/apps/swmm6-hands-on-watershed-v1.1.0.md](../../raw/apps/swmm6-hands-on-watershed-v1.1.0.md).

**How it was written. A summary written from the page.** The page ships no technical summary. Claude (Anthropic) wrote this file on 17 November 2026, at Bob's request, from the published Claude artifact, version 1794321174-e662, reading its About and Doc tabs in a headless browser; nothing was run to write it. Bob has not read it (Q108). The page says the app was built with Claude in a session on 8 November 2026 under Bob's direction; Bob asked for the app and for the swap to a swmm6_rel engine in 1.1. Claude looked for Riverlight's code and license, checked both engine builds and wrote the page, the emulator, the gesture logic and the readers.

**Claims worth keeping** (all copied from the file)
- Every term of P - ET - Q - Flood - DeepPerc = Delta S is read from the engine's continuity tables; the balance closed within 0.049 in on all 3,500 test runs, with 0 ERROR lines and a worst runoff continuity error of 0.50 %.
- Default storm, 2.50 in in six hours: 1.442 in infiltrated, 1.018 in ran off and left at the outfall within 72 hours, 0.104 in returned to the air; 2.500 - 0.104 - 1.018 = 1.379 in against Delta S 1.380 in.
- Emulator: two hidden layers of 32 units, trained on 3,300 SWMM6 runs, scored on 200 held out: peak R2 0.952; for peaks above 5 cfs a median error of 9.4 %, 90th percentile 37.4 %; worst time-to-peak miss 19.8 hours. Without snow (1.0) the median peak error was 3.4 %.
- Version 1.0 ran LocalSWMM's 6.0.0-alpha.2 build, which never melts snow. On 125 test models with peaks above 5 cfs the two builds' peaks match within a median 0.04 % (largest 0.75 %).
- Snow against EPA SWMM 5.2.4: six scenarios agree within 0.3 % except near freezing; rain on a 2 in pack at 38 F gives a peak 4.5 % off, and at 34 F outflow volume is 9.4 % off.
- Known defect in this build: a conduit that goes dry keeps its last evaporation rate (DynamicWave.cpp at 137e65e, recomputeConduitLossOne returns early for DRY conduits). On a storm that fell entirely as snow the report shows 0.022 ac-ft evaporated and a routing continuity error of -34,178 %; EPA SWMM 5.2.4 reports zero. Fixed upstream on 12 September 2026 (commit b051d270).
- 30 of 30 synthetic hand poses were classified correctly.

**Limits it states.** No real place: the catchment is synthetic and uncalibrated. The snow comes from a September build; OpenSWMM reworked snowmelt after 10 September 2026. The emulator knows one catchment. Live hand tracking was not tested, for want of a camera where it was built. The Doc's limits list still says six knobs and alpha.2.

**Checked at ingest.** 2.500 - 0.104 - 1.018 = 1.378 in, against the 1.379 printed; the difference is rounding in the three terms. The page says the camera is blocked in sandboxed previews; Netlify reported a finished deploy on 17 November 2026 [S205](S205-note-netlify-addresses.md), which is where the page says the camera works. The `links:` line gives Netlify as "not yet deployed"; Netlify reported a finished deploy at https://swmm6-hands-on-watershed.netlify.app on 17 November 2026 [S205](S205-note-netlify-addresses.md).

**Feeds:** [SWMM6 Hands-On Watershed (app)](../entities/swmm6-hands-on-watershed.md), [Apps summarized on 17 November 2026: SWMM6, HydroCouple and AI](../concepts/apps-from-pages-swmm6-hydrocouple-ai.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [OpenSWMM 6 solvers, measured](../concepts/openswmm6-solvers-measured.md), [A surrogate distilled from SWMM](../concepts/surrogate-distilled-from-swmm.md), [The SWMM findings register](../concepts/findings-register.md).
