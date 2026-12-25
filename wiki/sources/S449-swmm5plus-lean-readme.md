---
title: "S449: Swmm5Plus, the SWMM5+ time-step kernels checked in Lean 4 (README, commit c37ac7c)"
type: source
raw: raw/notes/swmm5plus-lean-readme-2026-12-12.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-12
ingested: 2026-12-12
tags: [lean, formal-proofs, swmm5plus, findings, verification]
drafted_by: Claude (Anthropic), Opus 5.5
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5plus-lean, main at commit c37ac7c (12 December 2026, six commits, through stage 10). It checks the kernels of [SWMM5+](../entities/swmm5plus.md) (CIMM-ORG/SWMM5plus-1, commit afd44de, 2024-11-25, the public-domain Beta) in Lean 4, and runs SWMM5+ itself after building it with gfortran. Raw file: [raw/notes/swmm5plus-lean-readme-2026-12-12.md](../../raw/notes/swmm5plus-lean-readme-2026-12-12.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Opus 5.5) did the work at Bob's request from 2026-12-09 to 2026-12-12 in ten stages, including the gfortran build and the probe runs. It read the source, chose the kernels, wrote every definition, theorem and proof, and drafted the README. "The prose and the readings of the Fortran are Claude's and can be wrong in the usual ways. Bob is responsible for what is published." Nothing here was rerun for this wiki.

**Claims worth keeping** (copied from the file; metric figures converted by us, source figure in parentheses)
- 206 theorems. Lean 4.24.0, core only; no `sorry`, no `native_decide`; `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. `lake build` about 10 s.
- Scope: the kernel every conduit element runs on every Runge-Kutta stage, each a few Fortran lines transcribed with file and line. SWMM5+ is about 88,000 lines of coarray Fortran; parsing, partitioning, output and the C interface are not modelled. The theorems hold for every rational input.
- Twenty-two findings are code defects. Fifteen (3, 4, 5, 10 to 19, 21, 22) were seen in full SWMM5+ runs built with gfortran, single image.
- Confirmations: SWMM5+'s own whole-step continuity check (`utility.f90` 502-503) is exactly zero in exact arithmetic. The default `LocalVolumeFactor` 0.49 is just under 1/2, the largest value that can never produce a negative volume; the probe gives 0.020, 0.000 and -0.200 at 0.49, 0.50 and 0.60. Implicit friction never reverses flow at any time step. The CFL controller never sets a step whose CFL exceeds `CFL_hi`. The culvert coefficient table (57 rows) matches EPA SWMM 5.1.13's `culvert.c` exactly.

**The defects it lists**

| # | Defect | Numbers or effect |
|---|---|---|
| 1 | Default dynamic slot width computed as 0/0 = NaN when slot volume does not change | engine state unaffected; the SlotWidth output column shows NaN |
| 2 | Dry-element block writes `w_dQ` twice and never `w_dH` | a question for the authors, "not a claimed bug" |
| 3 | A partly open weir's crest climbs on every call until the weir shuts | crest rises 0.82 ft (0.25 m) per call at setting 0.5; half-open shut within two steps |
| 4 | Bottom orifices read an uninitialised `AoverL` | value 4.685e-310 in the run; `gfortran -Wall` warns |
| 5 | Junction drying fix uses the wrong fraction, the wrong `Qnet` sign and a stale SAVEd flag | 35.3 ft³ stored, 106 cfs out, 1 s step: ends at -35.3 ft³ (1 m³, 3 m³/s, -1 m³) |
| 6 | Side-flow weir with a flap gate drops the 0.83 crest exponent | 26.6% too high for a 13.1 ft (4 m) crest |
| 7 | Contracted weir and submerged side orifice are not monotone, so `dQ/dH` can take the wrong sign | side orifice drops about 23% across the crown at 98% tailwater |
| 8 | Irregular-transect lookup reads one entry past the table when full | `-fcheck=bounds` stops at index 52 of 51 |
| 9 | Pumps stop the run (uncommented `stop`); type 3 derivative mixes depth and lift | pumps known unfinished |
| 10 | The last control rule's action is stored one link too far | start-up stops, or the wrong link gets the setting |
| 11 | Roadway weir reads its tables with the wrong variables and keeps flowing when dry | flow 67% high on a 32.8 ft (10 m) road with tailwater just below the headwater; see note |
| 12 | Rectangular-round top width uses the arc depth as radius | width 0.59 to 0.63 of true in the arc; wave speed about 25% high |
| 13 | Filled circular sediment perimeter uses the wrong hydraulic radius | conduits filled above the midpoint stop at start-up (crash point 698731); one-line fix runs |
| 14 | Filled circular top width above the midpoint scaled by the sediment top width | 0.800 of true for 80% fill |
| 15 | Re-fetching an inflow table with a pattern passes an uninitialised time | run stops at 10800.5 s blaming "EXCESSIVE HEAD"; any patterned inflow needing more than 1000 table entries (about 42 days hourly) |
| 16 | Head boundary interpolation tests the time in the flow table | out of bounds under `-fcheck=bounds` |
| 17 | Inflow-BC time-step limiter mixes per-BC arrays with the element depth column | array bound mismatch (42/1) |
| 18 | Head-BC limiter exits at the first outfall that drains | backflow at a second outfall not limited |
| 19 | First dry-weather pattern in the file ignored; weekends multiply hourly and weekend factors | inflow flat at the base value all day |
| 20 | `CFL_inflow_max` stored into `CFL_lo`; template keys never read | not run; read from the code |
| 21 | Functional storage with coefficient 0 and exponent 1 divides 0 by 0 and reports itself full | 9.84 ft (3.000 m) depth while holding 0.004 to 0.07 in of water (0.1 to 1.8 mm; conversions ours) |
| 22 | Irregular channels take hydraulic radius from the top-width table; overfull top width set to a depth | radius 2.8 times the table's at an eighth of full depth; overfull top width about one-tenth of true |

Note on row 11: the source gives 0.50 m up and 0.49 m down on a 10 m road (1.64 ft and 1.61 ft on 32.8 ft; conversion ours), submergence factor 1.00 instead of 0.60.

Finding 19 is also the "first-pattern defect in SWMM5+" that the [Mirab Test Bench](../entities/mirab-test-bench.md) reported.

**Limits it states.** No floating point (exact rationals; Lean's `x/0 = 0`). Full runs are gfortran with `-fcoarray=single` after portability edits, not Intel `ifx` on several images; findings 1, 2, 6, 7 and 8 rest on Lean plus gfortran runs of the copied lines. Kernels only. Real powers are left abstract.

**Feeds:** [Swmm5Plus Lean](../entities/swmm5plus-lean.md), [SWMM5+ (CIMM finite-volume engine)](../entities/swmm5plus.md), [Mirab Test Bench (app)](../entities/mirab-test-bench.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [The SWMM findings register](../concepts/findings-register.md).
