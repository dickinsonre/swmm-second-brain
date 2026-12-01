---
title: "Dynamic wave stability: devices, defaults and planned fixes"
type: concept
updated: 2026-12-01
sources: [S60, S62, S22, S10, S55, S185, S186, S192]
tags: [hydraulics, swmm5, routing]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split): made from Dynamic wave routing, text moved word for word. New: the opening sentence. The 17 November paragraph lost its opening, Two more sources on the solver, and its second bullet (RASPIPE, now on Other schemes inside SWMM 5's dynamic wave). Everything else is as Bob read it."
---
How SWMM 5's dynamic wave is kept stable: the devices, their defaults, how they came about, and the fixes Bob has planned. Part of [Dynamic wave routing](dynamic-wave-routing.md).

**Devices that keep it stable** [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md)
- Minimum nodal surface area, default 12.56 sq ft (a 4 ft manhole). It adds no volume. One app's tutorial input writes `MIN_SURFAREA 12.557`, with `MAX_TRIALS 8` and `HEAD_TOLERANCE 0.005`, the manual's defaults for the other two [S62](../sources/S62-rules-for-responsible-modeling-app-md.md).
- Inertial damping by Froude number: full inertia up to 0.5, none at 1 or above.
- A normal-flow limit when the water surface slope is less than the conduit slope, or the Froude number exceeds 1.
- Upstream weighting of area and hydraulic radius as flow nears supercritical.

**The stability options carry history.** Conduit lengthening, minimum surface area, inertial damping and the surcharge iteration each fixed an instability; the manual listed them as options and said little about when to use them. "Add a dummy node, cut the time step" spread as folklore. Bob's comment: "True, very true." [S22](../sources/S22-li-ten-problems.md) See [Conduit lengthening](conduit-lengthening.md) and [Preissmann slot and surcharge](preissmann-slot-and-surcharge.md).

**How often it hurts.** Dynamic-wave stability, continuity and surcharge is the largest problem group in Bob's OpenSWMM threads: 224 of 2,879 thread titles [S10](../sources/S10-openswmm-top25-problems.md).

**Fixes Bob has planned** (status in the source: planned; each "informed by how InfoWorks ICM handles the same problem") [S55](../sources/S55-swmm-brain-readme.md)

| Problem | SWMM 5 now, per the source | Proposed |
|---|---|---|
| Preissmann slot | Fixed width, about 1 % of pipe diameter | Narrow it as pressure stabilizes |
| Crown transition | Oscillation at the boundary between surcharge and free surface | Damped transition with a hysteresis band |
| Supercritical flow | Abrupt cutoff by the Froude limiter | Smooth blending across flow regimes |
| Junction losses | Continuity only, no head loss at junctions | Optional momentum-based head loss |
| Pond and pipe coupling | Instability when storage surface area is small | A relaxation factor for stiff coupling |

**Added 16 November 2026, from the EXTRAN and QA ingest.** In SWMM 5.0.006 the iteration stopped after four trials [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md); SWMM 5.2.4 allows eight [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md). SWMM 4 and SWMM 5 both cap the mean conduit velocity at 50 ft/s and give a free-fall end the smaller of the critical and normal depths [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). The 2006 comparison of the two programs is on [SWMM 4 against SWMM 5: the 2006 quality assurance tests](swmm4-versus-swmm5-qa-2006.md).

**Added 17 November 2026.** The 2006 report's option set, as the [SWMM QA Report Bench](../entities/swmm-qa-report-bench.md) writes it into 5.2.4: `INERTIAL_DAMPING NONE`, `NORMAL_FLOW_LIMITED SLOPE`, `LENGTHENING_STEP 0`, `MIN_SURFAREA 0` (engine default 12.566 ft2, `dynwave.c:62`), `MAX_TRIALS 4`, `VARIABLE_STEP 0.00`, `THREADS 1`, head tolerance left at 0.005 ft (`dynwave.c:63`). Options as distributed move no conduit peak by more than 3.12 % [S192](../sources/S192-swmm-qa-report-bench-app-md.md).
