---
title: swmm5-kw
type: entity
updated: 2026-12-19
sources: [S195, S227, S229, S431, S450, S457, S458, S479, S480, S481]
tags: [swmm5, engine, kinematic-wave, steady-flow, graph]
reviewed: 12/1/2026
changed_after_review: "2026-12-04 (lint): a citation to S195 added to the 5.73 cfs sentence; 2026-12-08 (S431 ingest): a paragraph headed Added 8 December 2026; 2026-12-19 (S450 ingest): a paragraph headed Added 19 December 2026 (v1.2 in Kleinian SWMM 1.7.0); 2026-12-19 (S457 and S458 ingest): a paragraph headed Added 19 December 2026 (v1.3, swmm5-transport, T-L3); 2026-12-19 (S479 and S480 and S481 ingest): a second paragraph headed Added 19 December 2026 (the repository README, v1.3 and v1.3.1; S479 to S481); the last line of the first changed to point to it"
---
One of Bob's variants of [EPA SWMM 5](swmm-5.md): 5.2.4 whose kinematic wave and steady flow routing split a junction among several outlets instead of stopping at ERROR 133, and run directed loops instead of stopping at ERROR 131. Version 1.1, repository SWMMBobSWMM6/swmm5-kw, no license stated; a page runs it beside stock 5.2.4 in WebAssembly [S195](../sources/S195-swmm5-kw-summary.md).

**A caution about its source.** [S195](../sources/S195-swmm5-kw-summary.md) was written by Claude on 16 November 2026 from the page, with nothing rerun, and Bob has not yet read it (Q99).

**What it changes** [S195](../sources/S195-swmm5-kw-summary.md)
- `kwmod.c` plus changes to `flowrout.c`, `toposort.c`, `node.c` and `swmm5.c`. Dynamic wave is untouched. With both options off it is stock 5.2.4.
- A split junction shares its outflow by one of three rules. HEAD, the default, finds the one water level at which the outlets, each at Manning normal depth and capped at full flow, carry exactly the inflow. CAPACITY shares by full-flow capacity. AREA is the third. Water beyond the outlets' capacity ponds or floods.
- A loop is iterated within each routing step until the returning flow settles.

**On one split** (a 3 ft pipe carrying 20 cfs into a 3.0 ft and a 1.5 ft outlet) [S195](../sources/S195-swmm5-kw-summary.md)

| Method | Share down the big pipe |
|---|---|
| HEAD | 73.8 % |
| Dynamic wave | 71.3 % |
| CAPACITY | 86.4 % |

Dynamic wave drives 5.73 cfs through the 1.5 ft pipe, about 9 % beyond its full flow by gravity [S195](../sources/S195-swmm5-kw-summary.md).

**The corpus gate.** 3,759 models of [the corpus](corpus-1729.md). The page says not one model differed from stock except the one the extension exists for, NCIMM_ROUTING/water.inp, which stock refuses with ERROR 131. Switched to KINWAVE, 925 dynamic-wave models stop stock at ERROR 133 or 131; swmm5-kw ran 234 of them to the end [S195](../sources/S195-swmm5-kw-summary.md). See [Byte-for-byte gate](../concepts/byte-for-byte-gate.md).

**What it does not show.** Kinematic wave still has no backwater, surcharge or reverse flow. A loop pipe that would run backwards is wrong in direction. Five small networks were compared with dynamic wave. No person has reviewed the C line by line [S195](../sources/S195-swmm5-kw-summary.md).

**Added 17 November 2026, second batch.** Two apps run the swmm5-kw build: [Kleinian SWMM (app)](kleinian-swmm.md), where the networks are trees so the results are stock 5.2.4's [S227](../sources/S227-kleinian-swmm-summary.md), and [Rule 110 in SWMM5 (app)](rule110-swmm5.md), which runs stock 5.2.4 from the same repository [S229](../sources/S229-rule110-swmm5-summary.md).

**Added 8 December 2026: v1.2 in Quiet Failure.** [Quiet Failure (app)](quiet-failure.md) used swmm5-kw main at 074276c (engine v1.2) as its kinematic wave and steady flow engine on six networks, with conduits reversed on OWA user2 and user5, which otherwise stop at ERROR 115 [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). With reversal, user2 has 6 split junctions and a 15.415 % continuity error; user5 has 63 split junctions, 1 loop-closing link and 7 of 28,798 loop steps unconverged, largest residual 0.0205 cfs [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). On user2 and user5 it ran slower than EPA dynamic wave, 3.56 s against 1.25 s and 21.25 s against 8.69 s [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). It refuses Bellinge, where two pumps leave one wet well: it splits conduits and regulators, not pumps [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Related.** [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [Cycles and trees](../concepts/graph-cycles-and-trees.md), [Wrap, translate or extend](../concepts/wrap-translate-or-extend.md).

**Added 19 December 2026: v1.2 in Kleinian SWMM 1.7.0.** [Kleinian SWMM (app)](kleinian-swmm.md) now carries engine v1.2 (commit 074276c) with a reversal switch for conduits drawn uphill [S450](../sources/S450-kleinian-swmm-app-md-v1-7-0.md). Forced to kinematic wave, OWA user2 at Head with loops and reversal loses 15.372 % (routing continuity +15.372 %) with a peak system outflow of 1,670.5 cfs; user5 gives -0.51 % and 2,653.2 cfs; at Capacity, user5 gives -0.396 % and 2,901.8 cfs [S450](../sources/S450-kleinian-swmm-app-md-v1-7-0.md). These are musl/wasm numbers. Quiet Failure reported 15.415 % for user2 on the same engine version [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md); the two sources do not say why they differ (Q148). The user2 loss is stock 5.2.4 behaviour at small storage units, finding F4 [S450](../sources/S450-kleinian-swmm-app-md-v1-7-0.md).

**Added 19 December 2026: v1.3, and two engines built on it.** [swmm5-transport](swmm5-transport.md) is built on swmm5-kw v1.3 (main 8bdb3c0); with Transport off it matches v1.3 byte for byte in 160 of 160 runs [S457](../sources/S457-swmm5-transport-readme.md). [swmm5-transport-lean](swmm5-transport-lean.md) says two things about this engine [S458](../sources/S458-swmm5-transport-lean-readme.md):
- v1.3 has an ENVELOPE option that calls `circ_getAofS` above full, where it returns the full area.
- Storage units lose water under kinematic wave because the volume uses one outflow and the outlet books another. In Exercise8_SurchargedWeirs that is the run's whole 7.81 %, and stock 5.2.4 loses 9.179 %. The README calls this "swmm5-kw's finding F4, now measured exactly".

The repository's own README, ingested later the same day, describes v1.3 and v1.3.1; see below (Q152, now settled).

**Added 19 December 2026: the repository's own README, v1.3 and v1.3.1.** These are the first sources here from the repository itself; earlier ones are app summaries [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md).
- v1.3 (4 December 2026) adds eleven opt-in options and a `;;KW_OPTIONS` comment line in `[OPTIONS]`, which stock EPA reads as a comment. Bob chose a comment line over a keyword because a real keyword stops stock 5.2.4 with ERROR 205 [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md).
- STRICT_KW with KW_STORAGE closes kinematic wave's own mass balance: 0.000 % on 18 of 20 test networks, largest |error| 0.003 % [S481](../sources/S481-swmm5-kw-app-md-v1-3-0.md).
- v1.3.1 (15 December 2026) puts ENVELOPE's inlet area on the rising limb, after swmm5-transport-lean's F-T1. On the chain at 33.5 cfs, v1.3 sent 35.69 cfs out, "6.5% more than ever went in"; v1.3.1 sends 33.56 cfs [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md).
- With every option off it is still stock 5.2.4 byte for byte. On the corpus at 9ee63bd, 3,737 of 3,759 models are identical, and none is different [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md).

The four stock findings, F1 to F4, now have causes for F1 and F3 and a trace for F4. They are on [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md) [S480](../sources/S480-swmm5-kw-findings.md). The README gives OWA user2 under HEAD, loops and reversal as +15.41 %; see Q148 [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md).

Decisions still open for Bob, as the README lists them [S479](../sources/S479-swmm5-kw-readme-2026-12-15.md):
- a version stamp;
- HEAD or AREA as the default rule;
- whether apps start with the extension on;
- how high a regulator junction's level may rise;
- FLAT's defaults of 10 ft and 0.001.
