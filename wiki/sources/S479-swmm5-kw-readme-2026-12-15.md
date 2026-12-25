---
title: "S479: swmm5-kw README, engine v1.3.1 (15 December 2026)"
type: source
raw: raw/notes/swmm5-kw-readme-2026-12-15.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [swmm5, kinematic-wave, steady-flow, engines, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-kw at main 3af4437 (15 December 2026), engine v1.3.1. The first time the repository README itself is in raw/; earlier pages rest on app summaries ([S195](S195-swmm5-kw-summary.md), [S450](S450-kleinian-swmm-app-md-v1-7-0.md)). Raw file: [raw/notes/swmm5-kw-readme-2026-12-15.md](../../raw/notes/swmm5-kw-readme-2026-12-15.md).

**How it was written.** Its AI-use section gives the history: Claude designed the C changes on 29 September 2026, rebuilt and gated everything on 29 October (Opus 5.5), made v1.1 after an outside review on 31 October, v1.2 and v1.3 on 4 December, and v1.3.1 on 15 December. "No person has yet reviewed the C changes line by line or rerun the gates on another machine." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- WebAssembly against a native musl build: `swmm524kw.wasm` (SHA-256 `7b2ef97a`) 115 of 115 `.out` files byte-identical, `swmm524.wasm` (stock) 23 of 23.
- Every feature is off by default, "and with them off the engine is stock 5.2.4 byte for byte, refusals included".
- Versions: v1.1 (31 October, two allocation defects fixed); v1.2 (4 December, weirs, orifices and outlets may leave a junction; opt-in reversal of adverse conduits); v1.2.1 (Bob's AREA fix, 11 December); v1.3 (4 December, eleven opt-in options and the `;;KW_OPTIONS` comment line); v1.3.1 (15 December, ENVELOPE's inlet area on the rising limb).
- v1.3.1 shows the code as it was: with ENVELOPE on, `xsect_getAofS` returned the full area, or one past the peak, for a section factor between full and maximum. On the chain with 33.5 cfs held, v1.3's ENVELOPE "sent **35.69 cfs** out of the outfall, 6.5% more than ever went in"; v1.3.1 gives 33.56 cfs. The fix came after swmm5-transport-lean's finding F-T1, and "Bob asked for ENVELOPE to be fixed first". ENVELOPE off: 800 runs on 40 networks, 0 `.out` differences.
- The `;;KW_OPTIONS` line "settles decision 1": a real `[OPTIONS]` keyword would make stock 5.2.4 stop with ERROR 205.
- Gates: 18 of 18 pass on 15 December 2026. Corpus (at 9ee63bd): 3,759 models, 3,737 identical to stock, 1 refused by stock and run, 10 with the same stock crash, 0 different, 11 inconclusive.
- OWA user2, KINWAVE, HEAD + loops + reversal: 284.2 ac-ft out (−50.4% against stock dynamic wave), continuity +15.41%; "user2's loss is stock 5.2.4 at its small storage units (finding 4)".
- Corrections to the September 2026 write-up, by Claude, are listed: the relief loop runs backwards under dynamic wave; the worst continuity is −10.2% at 37.5 cfs, not −1.6% at 34; the split table; and "allocations never create water" held only on the shipped networks.
- Open decisions: a version stamp; HEAD or AREA as default; whether apps start with the extension on; how high a regulator junction's level may rise; FLAT's 10 ft and 0.001.

**Feeds:** [swmm5-kw](../entities/swmm5-kw.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [The 1729 corpus](../entities/corpus-1729.md).
