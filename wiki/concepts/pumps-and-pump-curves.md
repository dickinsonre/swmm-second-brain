---
title: Pumps and pump curves
type: concept
updated: 2026-12-25
sources: [S60, S83, S131, S182, S183, S185, S186, S201, S214, S216, S448, S474, S477, S496]
tags: [hydraulics, swmm5, pumps, primary-document]
reviewed: 12/1/2026
changed_after_review: "2026-12-12 (S448 ingest): Added paragraph: shared wet well finding (S448); 2026-12-19 (S474 and S477 ingest): a paragraph headed Added 19 December 2026 (two pump faults filed with EPA); 2026-12-25 (S496, second batch): a paragraph added at the end, headed Added 25 December 2026 (S496): SWMM 4 type 2 and type 3 pumps and the Seattle hydrobrakes, from 1998 list posts"
---
SWMM 5 treats a pump as a link whose flow comes from a user-supplied pump curve [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Everything on this page is from sections 2.1.6 and 6.1 of the EPA hydraulics manual unless another source is cited.

**The five kinds**

| Kind | What sets the flow |
|---|---|
| Type1 | A series of constant flows over volume intervals at the inlet node [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md) |
| Type2 | The same, over depth intervals at the inlet node [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md) |
| Type3 | A centrifugal pump's characteristic curve, piecewise linear: flow from the head difference between the outlet and inlet nodes [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md) |
| Type4 | A variable speed in-line pump: flow varies continuously with inlet node depth [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md) |
| Ideal | No curve. Flow equals the inflow to its inlet node. It must be the only outflow link from that node, and is meant for preliminary design [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md) |

**Reading the curve.** A Type1 or Type2 curve is searched step-wise for the first point whose volume or depth exceeds that at the inlet node, and the pump's flow is the flow of that point [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). A Type3 flow is interpolated between the two points that bracket the head difference; Type4 does the same with the inlet water level [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). The manual states that a pump's flow "is not allowed to be outside the minimum and maximum values defined by its pump curve and is not allowed to be negative" [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Pumps do not pass reverse flow [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**Setting, startup and shutoff.** The curve flow is multiplied by the pump's speed setting, which control rules can change [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). A pump also has an initial on or off status and startup and shutoff depths at its inlet node [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**Keeping the inlet node from going dry.** The adjusted flow is checked so that it does not take the inlet node's water level below 0 within the time step [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- Inlet is a storage node: the pump cannot take more than the node's latest total inflow plus the volume it held at the start of the step, spread over the step (Equation 6-1) [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- Inlet is not a storage node, dynamic wave: the node head at the end of the step is estimated with the current pumping rate (Equation 3-15a). "If this head is below the node's invert elevation then the pumping rate is set equal to the node's current inflow" [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

The manual does not say which rule holds when that inflow is larger than the highest flow on the curve. That is Q62 in [Open questions](../open-questions.md).

**Other computational details**
- A Type1 pump on a node that is not a storage unit gets a virtual wet well, whose volume varies linearly with depth up to the highest volume on the curve at full node depth [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- Under [dynamic wave routing](dynamic-wave-routing.md) a pump adds no surface area to its end nodes, and no under-relaxation is applied to its flow [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- For a surcharged node, the flow derivative of a Type3 or Type4 pump is the negative of the slope of the curve segment in use. It is zero for the other kinds [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
- Power use is computed each step from head difference, flow and step length, without wire-to-water efficiency. The Pumping Summary reports it, with the percent of time each pump is on line and at the low or high end of its curve [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**Where a pump may sit.** A pump's inlet is typically a storage node standing for the wet well. The exception the manual gives is an in-line booster pump in a force main under dynamic wave analysis [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Under [kinematic wave](kinematic-wave-and-steady-flow.md) analysis, pumping is possible only from storage nodes [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**In Bob's apps.** People as Pollutants models every walkway, stair, escalator, gate, lift and train door of a transit station as a TYPE4 pump [S83](../sources/S83-people-as-pollutants-summary.md); see [People as Pollutants (app)](../entities/people-as-pollutants.md).

**Not in the sources yet.** The pump code itself (`link.c`, `dynwave.c`), and any run that tests the dry-node rule. The other structures are on [Orifices](orifices.md) and [Weirs and outlets](weirs-and-outlets.md).

**Added 15 November 2026: an editor for control rules.** [SWMM5 Control Rule Editor (app)](../entities/swmm5-control-rule-editor.md) reads and writes the `[CONTROLS]` section and checks rules for repeated priorities and missing conditions or actions, without running an engine [S131](../sources/S131-swmm5-control-rule-editor-replit-summary.md). Replit Agent wrote that summary; Bob has not read it (Q74).

**Added 16 November 2026, from the EXTRAN and QA ingest.** Bob's words for the two pumps of the EXTRAN test models: a Type 1 is "an off-line pump with a wet well where flow increases incrementally with available wet well volume" [S182](../sources/S182-li-extran-example-6-type-1-pump.md); a Type 2 is "an in-line pump where flow increases incrementally with inlet node depth" [S183](../sources/S183-li-extran-example-7-type-2-pump.md). EPA's 2006 report says SWMM 4 and SWMM 5 both limit a pump to its inlet's inflow when the curve flow would drain the node in a step, and that the two differ on Type 1 wet wells: SWMM 4 holds back the inflow so the well never floods, SWMM 5 lets it flood [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). Twenty years later the Rosetta Stone measures XROUTE, SWMM 4.4H's solver, pumping 5 cfs from a dry junction on Example 7 (Register 31, Q95), and OpenSWMM 6 pumping above the top of its curve (Register 33). It quotes SWMM 5.2.4's dry-node rule as `if ( y <= 0.0 ) return Node[j].inflow;` in dynwave.c, which returns the inflow without the curve's limits; on its two decks 5.2.4 pumped at the curve [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md). This bears on Q62. Test models: [The EXTRAN manual test models](extran-manual-test-models.md).

**Added 17 November 2026: InfoSewer's pump stations.** [swmm5-infosewer](../entities/swmm5-infosewer.md) copies InfoSewer's rules: a pump curve `H = H0 - a Q^b`; a station runs where pump head equals static lift plus force main loss; in extended period each wet well runs on a 1-minute pump step, pumps on at the maximum level and off at the minimum. On a 2009 network of five stations the steady flows run from 68 gpm at 46.65 ft of head to 10,960 gpm at 283.63 ft [S201](../sources/S201-infosewer-2009-app-md.md).

**Added 17 November 2026.** [Lead Pump Pointer (app)](../entities/lead-pump-pointer.md) runs a three-pump station through 5.2.4: with P3 at 70 % of its curve, rotating the lead by cycle gives 223/223/221 starts but 20.2/19.3/29.3 run hours [S214](../sources/S214-lead-pump-pointer-summary.md). [SWMM Rhythm Detector (app)](../entities/swmm-rhythm-detector.md) shows a pump EPA counted starting 237 times in four hours appearing as 11 starts and a false 25-minute beat in a .out reported every five minutes [S216](../sources/S216-swmm-rhythm-detector-summary.md).

**Added 12 December 2026: two pumps on one wet well.** For type 2, 3 and 4 pumps on a non-storage node, each pump sees the earlier pumps' flow in `Node[j].outflow`, and when the well would run dry each returns the node's whole inflow (`dynwave.c` 487-493) [S448](../sources/S448-swmmdynwave-lean-readme.md). In a 4-hour test with two pumps able to run at an empty well, flow routing continuity was -99.95% against -0.013% with one pump: the model pumped out twice what came in. Startup and shutoff depths brought it to -1.60%. A storage-unit wet well gave -55.7% in a one-off run [S448](../sources/S448-swmmdynwave-lean-readme.md). Engine runs by Claude (AI-written passage, not checked here).

**Added 19 December 2026: two pump faults filed with EPA.** Lean finding 37: `node_getMaxOutflow` limits only nodes with a full volume, so a Type 1 pump on a junction with none is never limited. Two corpus decks pumped 6.463 MG out of a wet well that receives no water [S474](../sources/S474-swmm5-xsect-lean-wider-corpus.md). Finding 6's pump caps ignore water already leaving the wet well, so two pumps on one well pump twice the inflow [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md). Both were filed with EPA on 17 December 2026, as #250 and #251 [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md).

**Added 25 December 2026 (S496): SWMM 4 pump types on the list in 1998.** Bob's answer to a two-node levee model with a continuity error: in SWMM 4 Extran a type 2 pump ignores the downstream boundary condition, and a type 3 pump uses the water surface on both sides; a flap gate is not needed at the outfall, because flow does not reverse through a pump [S496](../sources/S496-openswmm-full-text-export.md). He also wrote that the City of Seattle had modeled hydrobrakes in EPA SWMM 4.05 with dynamic head pumps and a changed pump routine [S496](../sources/S496-openswmm-full-text-export.md). Forum posts; the model is not in `raw/`.
