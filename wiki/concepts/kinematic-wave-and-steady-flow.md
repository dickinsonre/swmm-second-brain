---
title: Kinematic wave and steady flow routing
type: concept
updated: 2026-12-23
sources: [S01, S08, S10, S17, S60, S117, S125, S195, S431, S457, S458, S480, S473, S486]
tags: [hydraulics, swmm5, routing]
reviewed: 12/1/2026
changed_after_review: "2026-12-08 (S431 ingest): a paragraph headed Added 8 December 2026; 2026-12-19 (S457 and S458 ingest): a paragraph headed Added 19 December 2026 (Transport put back); 2026-12-19 (S480 and S473 ingest): a second paragraph headed Added 19 December 2026 (stock findings F1 to F4, S480); 2026-12-23 (S486 ingest): Added paragraph: finding 28 changed in OpenSWMM 6"
---
SWMM5 has two routing methods simpler than [dynamic wave](dynamic-wave-routing.md) [S17](../sources/S17-li-routing-options.md).

**Steady flow.** No routing at all: the inflow hydrograph at the upstream end of a conduit appears at the downstream end with no delay and no change of shape. Normal flow relates flow to area. It is insensitive to the time step and suits only preliminary analysis of long continuous simulations [S17](../sources/S17-li-routing-options.md).

**Kinematic wave.** Continuity plus a momentum equation reduced to "water surface slope equals conduit slope". The most a conduit carries is full normal flow; the excess is lost or ponds at the inlet node. Flow and area vary along the conduit, so hydrographs are delayed and attenuated. Stable at time steps of 1 to 5 minutes [S17](../sources/S17-li-routing-options.md).

**What neither can do.** Backwater, entrance and exit losses, flow reversal, pressurized flow. Both are limited to dendritic networks: one outflow link per node, or two at a divider [S17](../sources/S17-li-routing-options.md).

**Who has them.** Only SWMM5 and InfoSWMM have kinematic wave. SWMM5, InfoSWMM and InfoSewer have steady state; Bob rates InfoSewer's best for its flow loading and flow splitting. ICM SWMM and ICM InfoWorks have neither as a solver, only a quasi-steady state made by restarting from a saved state [S17](../sources/S17-li-routing-options.md).

**Lifting the dendritic limit.** Bob's repository SWMMBobSWMM6/swmm5-kw routes kinematic wave and steady flow through junctions that split flow and through loops [S08](../sources/S08-swmm5org-topic-inside-swmm5.md).

**Where it started.** The Transport Block of [SWMM 1 (1971)](../entities/swmm-1.md) (1971) routed by kinematic wave, with Newton iteration on normalized flow-area tables for 12 conduit shapes [S01](../sources/S01-swmm1-engine-app-md.md).

**How often it is asked.** "Kinematic or dynamic wave" tags 131 of Bob's 2,879 OpenSWMM thread titles [S10](../sources/S10-openswmm-top25-problems.md).

**Added 15 November 2026: what the EPA hydraulics manual says.** From Chapters 2 and 4 of the primary document [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md):
- The limits, in the manual's words: directed acyclic networks only; a junction has at most one outlet link, which must be a conduit; a divider has two outlet conduits; a storage node may have any number of outlet links of any type; upstream conduit offsets are ignored except at storage nodes [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Pumps, weirs and orifices work only from storage nodes [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md); see [Pumps and pump curves](pumps-and-pump-curves.md), [Orifices](orifices.md) and [Weirs and outlets](weirs-and-outlets.md).
- Conduits are routed in topologically sorted order, found once by Kahn's algorithm. A loop stops the program with an error [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Flow dividers are active only under kinematic wave; under dynamic wave a divider is an ordinary junction [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- The head reported at a non-storage node is set to the highest water elevation in the connected links, for reporting only [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- It is unconditionally stable, so it does not use the variable time step [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). On the manual's 2,000 ft example it is stable at 120 s where dynamic wave needed 25 s [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- Attenuation: the paragraph above, from Bob's article, says hydrographs are delayed and attenuated [S17](../sources/S17-li-routing-options.md). The manual's section 2.2 says kinematic wave solutions "show no attenuation, no dispersion, and some distortion", and its Table 2-1 answers "no" for hydrograph attenuation; its section 4.4 then reports "a very modest attenuation" on the example and names numerical diffusion as the cause [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Q61 in [Open questions](../open-questions.md).
- History: kinematic wave was in the 1971 release, with an enhancement to approximate backwater in subcritical flow. SWMM 5 dropped the enhancement for the classical formulation [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- The network objects themselves are on [SWMM 5 network objects, boundary and initial conditions](swmm5-network-objects.md).

**Added 15 November 2026: two apps past the dendritic limit.** [Kinematic Wave Router (app)](../entities/kinematic-wave-router.md), Bob's Ruby kinematic wave, divides flow equally at a split and iterates on loops; its loop fixture did not fully converge after 20 iterations [S125](../sources/S125-kinematic-wave-router-replit-summary.md). [BatchSWMM56 (app)](../entities/batchswmm56.md) carries the 5.2.4 KW/SF extension as its "SWMM5 Extended" engine [S117](../sources/S117-batchswmm56-replit-summary.md). Replit Agent wrote both summaries; Bob has read neither (Q74).

**Added 16 November 2026, later.** The kinematic wave solution for a closed conduit needs the area at which the section factor, and so the Manning flow, is greatest. Chapter 5 of the manual tabulates it as a fraction of the full area for every closed shape, from 0.92 for the arch to 0.9756 for the circle [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md); the table is on [Conduit cross-sections: the built-in shapes](conduit-cross-sections.md).

**Added 17 November 2026: swmm5-kw, measured.** The page for [swmm5-kw](../entities/swmm5-kw.md) 1.1 says how it lifts the dendritic limit [S195](../sources/S195-swmm5-kw-summary.md).
- A junction with several outlets shares its outflow by one of three rules. HEAD, the default, finds the one water level at which the outlets, each at Manning normal depth and capped at full flow, carry exactly the inflow; CAPACITY shares by full-flow capacity; AREA is the third. A loop is iterated within each routing step until the returning flow settles.
- On one split of 20 cfs into a 3.0 ft and a 1.5 ft outlet, HEAD sends 73.8 % down the big pipe, dynamic wave 71.3 % and CAPACITY 86.4 %. On two other small networks every peak is within 1.8 % of dynamic wave.
- Switched to KINWAVE, 925 of 3,218 dynamic-wave corpus models stop stock 5.2.4 at ERROR 133 or 131; swmm5-kw ran 234 of them to the end, with a median continuity error of 0.17 % and 60 past 1 %.
- It still cannot represent backwater, surcharge or reverse flow, and a loop pipe that would run backwards is wrong in direction [S195](../sources/S195-swmm5-kw-summary.md).

**Added 8 December 2026: measured against dynamic wave.** On a channel with water held at the downstream end, kinematic wave and steady flow are 3.60 ft (1.097 m; conversion ours) low at the downstream end and miss the analytical profile at 30 of 60 stations, while reporting -0.591 % and 0.000 % continuity with no warnings [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). On four of six networks kinematic wave floods the same wrong manholes as steady flow, and where it needs split junctions and loops it ran slower than EPA dynamic wave [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). Details on [How far each routing method gets you](routing-methods-how-far-each-gets-you.md).

**Added 19 December 2026: Transport put back.** [swmm5-transport](../entities/swmm5-transport.md) adds `FLOW_ROUTING TRANSPORT` to 5.2.4 [S457](../sources/S457-swmm5-transport-readme.md). It restores the three things SWMM5's kinematic wave dropped from SWMM4's Transport block: the head-slope correction of full flow, surcharge at maximum normal flow, and water held at the upstream manhole. Against SWMM 4.4H on eleven networks it gives NSE 1.0000 where stock KINWAVE gives 0.9087 [S457](../sources/S457-swmm5-transport-readme.md). [swmm5-transport-lean](../entities/swmm5-transport-lean.md) shows that storage units lose water under stock kinematic wave too: 9.179 % on Exercise8_SurchargedWeirs [S458](../sources/S458-swmm5-transport-lean-readme.md).

**Added 19 December 2026: four ways stock kinematic wave misreports its water.** swmm5-kw's findings record four behaviours of unmodified EPA 5.2.4 kinematic wave, each shown on a network with nothing to split [S480](../sources/S480-swmm5-kw-findings.md). A negative continuity error means water made.
- F1: a pipe at or just above capacity makes water. Three 3 ft pipes with capacity 33.35 cfs give −10.180 % at 37.5 cfs. The cause: the continuity equation is solved with the whole inflow offered, and the conduit is credited with full flow only afterwards (`if ( qin > 1.0 ) qin = 1.0;`).
- F2: results depend on the maths library. glibc and musl builds part after 241 of 360 report periods, by up to 1.9 %.
- F3: flat conduits make water. A flat 1,000 ft channel at 0.03 cfs gives −11.01 % in a day. On its first wet step the inlet area holds more water than one step brings, the solver finds no root, and the 285.4 ft³ difference is made.
- F4: a storage unit with a small plan area loses water, +25.04 % for one 43.56 ft² unit at 50 cfs. [swmm5-transport-lean](../entities/swmm5-transport-lean.md) traced it to the cubic foot [S458](../sources/S458-swmm5-transport-lean-readme.md).

An opt-in option, STRICT_KW, closes F1 and F3 to 0.000 %. The cost is timing: on a 20,000 ft pipe the outflow reaches half the inflow at 230 minutes, against 145 under stock kinematic wave and 160 under dynamic wave [S480](../sources/S480-swmm5-kw-findings.md). The Lean list's finding 28, "kinematic wave capacity counted twice", is also in `kinwave.c` [S473](../sources/S473-swmm5-xsect-lean-patch-series.md). Whether it is F1 under another name, no source says (Q158).

**Added 23 December 2026: OpenSWMM 6 caps the inflow first.** For Lean finding 28 the project now limits a kinematic wave conduit's inflow to full flow before the solve, in its 6.0 and legacy engines [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). Its account of the cause is that the equation "was solved with the uncapped inflow" and the inflow "was capped only afterward" [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). That is how swmm5-kw describes F1 [S480](../sources/S480-swmm5-kw-findings.md) (Q158, still open). Of 1,327 distinct decks, 252 change [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
