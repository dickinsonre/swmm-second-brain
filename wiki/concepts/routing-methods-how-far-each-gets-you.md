---
title: How far each routing method gets you
type: concept
updated: 2026-12-19
sources: [S431, S17, S195, S434, S457, S459]
tags: [hydraulics, routing, kinematic-wave, dynamic-wave, swmm6, extran, model-comparison]
reviewed: 2026-12-25
---
Five routing methods ran the same files in [Quiet Failure (app)](../entities/quiet-failure.md): steady flow and kinematic wave on [swmm5-kw](../entities/swmm5-kw.md), EPA diffusion wave, and OpenSWMM 6 dynamic wave and finite volume. Each was scored against EPA SWMM 5.2.4 dynamic wave on five decisions: conveyance, peak flow, peak timing, surcharge and flooding [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Two numbers.** X is the share of steady flow's error that kinematic wave removes. Y is the share of kinematic wave's remaining error that the next method removes; a negative Y means the error grew [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**On the six networks (the bench and OWA user1 to user5)** [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md)
- Conveyance (links at flow NSE 0.9 or better): X is 4 to 52 % on the OWA networks and 100 % on the bench. EPA diffusion wave then removes 81 to 100 % of what is left, OpenSWMM 6 dynamic wave 96 to 100 %, finite volume 49 to 92 %.
- Flooding: on four of the six networks kinematic wave removes none of steady flow's flooding error; it floods the same wrong manholes. On user3, EPA floods 36 nodes, steady flow 88, kinematic wave 81, OpenSWMM 6 dynamic wave 34, finite volume 48.
- Run time: on the networks that need split junctions, loops and reversed conduits, kinematic wave ran slower than EPA dynamic wave, 3.56 s against 1.25 s on user2 and 21.25 s against 8.69 s on user5. Finite volume took 5 to 159 times as long as EPA dynamic wave.
- Surcharge: finite volume does worse than kinematic wave on three networks (Y of -354, -441 and -49 %). It lets heads rise above the rim instead of flooding, so part of that gap is a difference of definition.

**A second reference.** OpenSWMM 6 descends from EPA SWMM 5, so agreement there stays within one lineage. Scored against EXTRAN 4.4H, which shares no code with SWMM 5, the ranking holds: steady flow lowest, diffusion wave and OpenSWMM 6 dynamic wave on top. On both pump examples finite volume agrees with EXTRAN better than EPA dynamic wave does, "a lead to follow, not a finding" with six to eleven links [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Against an exact answer.** A rectangular channel 3.73 mi long and 16.4 ft wide (6 km by 5 m) carries 353.1 cfs (10 m³/s), with 9.84 ft (3.0 m) of water held at the downstream end, so the water backs up (conversions ours). EPA and OpenSWMM 6 dynamic wave land within 0.02 in (0.4 mm) of the analytical profile, diffusion wave within 0.58 in (14.7 mm) and finite volume within 0.83 in (21 mm). Kinematic wave and steady flow are 3.60 ft (1.097 m) low at the downstream end and miss at 30 of 60 stations, "because neither can see a downstream boundary at all" [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**On real networks** [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md)
- Greenville SI: diffusion wave matches 95.9 % of links, kinematic wave 43.3 %, steady flow 22.7 %, against a reference that itself loses 5.71 %. OpenSWMM 6 refuses the file (Q139).
- Bellinge, 31 August 2015: kinematic wave and steady flow are refused, because two pumps leave one wet well; see [Bellinge (app)](../entities/bellinge-app.md) for the gauges.

**The Greenville SI deck.** The source does not name the file it scored. The corpus deck of that name, with the same 235 links [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md), has [JUNCTIONS], [CONDUITS], [XSECTIONS] and [STORAGE] lines identical to the CFS deck's under FLOW_UNITS LPS, so it is the US network with feet read as meters [S434](../sources/S434-note-corpus-1729-census-epa524.md). Its link 1307 is the Geom2 = 0 ellipse EPA reads as a standard size code and OpenSWMM 6 refuses [S434](../sources/S434-note-corpus-1729-census-epa524.md). See Q139 and Q140.

**The source's limit.** "All of this is agreement with EPA dynamic wave, not accuracy." Only the analytical channels and the Bellinge gauges are references outside the engines [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Earlier, without numbers.** The routing options article says steady flow suits only preliminary analysis, and that neither steady flow nor kinematic wave can represent backwater [S17](../sources/S17-li-routing-options.md). The swmm5-kw summary says the same of its own kinematic wave [S195](../sources/S195-swmm5-kw-summary.md). The measurements above put numbers on both.

See [Kinematic wave and steady flow routing](kinematic-wave-and-steady-flow.md), [OpenSWMM 6 solvers, measured](openswmm6-solvers-measured.md), [Flow is the forgiving variable](flow-is-the-forgiving-variable.md), [The EXTRAN manual test models](extran-manual-test-models.md).

**Added 19 December 2026: two more methods.** On the 1,009 corpus models where dynamic wave, kinematic wave and [swmm5-transport](../entities/swmm5-transport.md)'s TRANSPORT all finished with flow to an outfall, TRANSPORT kept routing continuity within 1 % in 770, against 699 for kinematic wave and 618 for dynamic wave. It flooded in 75 models against kinematic wave's 394. It came nearer dynamic wave on outfall volume but not on peaks [S457](../sources/S457-swmm5-transport-readme.md). Like the numbers above, that is agreement, not accuracy. [swmm5-diffwave](../entities/swmm5-diffwave.md) adds a DIFFWAVE keyword to 5.2.4, but its README reports no run, and it is not the `INERTIAL_DAMPING FULL` diffusion wave scored above [S459](../sources/S459-swmm5-diffwave-readme.md), [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md) (Q151).
