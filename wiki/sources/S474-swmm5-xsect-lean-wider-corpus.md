---
title: "S474: The fixed engine on more of the corpus, six passes (14 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-wider-corpus-2026-12-14.md
kind: run-record
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [swmm5, findings, corpus, verification]
drafted_by: Claude (Anthropic), per its AI-use line
reviewed: 2026-12-25
---
**What it is.** `engine/corpus/WIDER.md` in dickinsonre/swmm5-xsect-lean (14 December 2026): the patched EPA SWMM 5.2.4 run against stock on every corpus `.inp` under 200 KB not in the first 288-model run, and every regression traced, in six passes. Raw file: [raw/notes/swmm5-xsect-lean-wider-corpus-2026-12-14.md](../../raw/notes/swmm5-xsect-lean-wider-corpus-2026-12-14.md).

**How it was written.** "AI use: Claude (Anthropic) ran the corpus, traced the regressions and wrote this summary. Bob Dickinson is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 3,246 models, 1,788 of them XPSWMM imports; limits of 60 s per stock run and 120 s per fixed run; 41 very large models dropped. Stock ran 3,104; 3,052 were compared.
- First run, 20 fixes: 458 changed, 98 better by half a point or more ("XPSWMM pump models: −149,327% → 0.000%"), 21 worse, each traced to one fix: swale (11), pumps sharing a wet well (6), Green-Ampt (3, one deck in three folders), the swale fix with another (1).
- Pump-sharing regressions explained: TRANSALL is noise (99.79% of stock's steps do not converge; stock gives −29.393% with the step changed by 1%); SWANWET2_v2.2 and WINDSOR1 had stock pumping 6.463 MG from a wet well that receives no water, which became finding 37.
- Finding 37: `node_getMaxOutflow` limits only nodes with `fullVolume > 0`. On the 190 corpus models with a Type 1 pump on a junction, the one-line fix changes 68: 65 better, 2 worse, 1 within half a point.
- Slot (finding 5): on 52 SLOT models it changes 42, 11 better, 2 worse; the 2 are extran3_noInflow decks that start every node 6 ft deep above 4 ft pipes, where `initLinkDepths` clamps the start at the crown (`y1 = MIN(y1, Link[i].xsect.yFull);`).
- Finding 38: start-up books a conduit as the area at the mean of its end depths, later steps as the mean of the end areas. −2.629% (EXTRAN) and −2.971% (SLOT) on its SI deck, 0.000% fixed. Of 434 models run, 288 change: 75 better, 6 worse, each a loss stock's created water had hidden (EXAM2_WITH_TIDE: 8 ft of tide spread along a steep 4,500 ft channel). "OpenSWMM 6 alpha.4 carries the fault under EXTRAN."
- Patch 24 subtracts water already leaving a wet well from the pump caps: on 393 storage-well pump models it changes 25 (8 better, 2 worse).
- Final: "Wider run totals with 23 patches: 169 better, 12 worse, each explained."

**Inside the file.** The second run says 16 better, "this page first said 19; a recount ... gives 16".

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [The 1729 corpus](../entities/corpus-1729.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [Pumps and pump curves](../concepts/pumps-and-pump-curves.md).
