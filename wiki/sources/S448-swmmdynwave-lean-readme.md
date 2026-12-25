---
title: "S448: SwmmDynwave, a Lean 4 model of SWMM 5.2.4 routing and runoff checked against the engine (README, branch stage1-dynwave-order-independence)"
type: source
raw: raw/notes/swmm5-xsect-lean-dynwave-readme-2026-12-12.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-12
ingested: 2026-12-12
tags: [lean, formal-proofs, swmm5, dynamic-wave, runoff, rdii, groundwater, lid, controls, findings, continuity]
drafted_by: Claude (Anthropic), Fable 5.2 and Opus 5.5
reviewed: 2026-12-25
superseded_by: S471
---
**What it is.** The root README of dickinsonre/swmm5-xsect-lean on the branch `stage1-dynwave-order-independence`, commit f07d95f (12 December 2026, 46 commits; not merged into main). Its first part repeats the SwmmXsect README already ingested as [S425](S425-swmm5-xsect-lean-readme.md). Its second part, SwmmDynwave, is new: a Lean 4 model of EPA SWMM 5.2.4 routing, runoff, RDII, groundwater, quality, LID, snow, regulators, culverts, controls, inlets and climate, each piece run against the compiled engine. Raw file: [raw/notes/swmm5-xsect-lean-dynwave-readme-2026-12-12.md](../../raw/notes/swmm5-xsect-lean-dynwave-readme-2026-12-12.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Fable 5.2) did the first SwmmDynwave work end to end on 2026-12-08, reading `dynwave.c` and `dwflow.c`, writing the Lean model and proofs, the test networks, the instrumented engine build and the scripts, and drafting the section. Claude (Opus 5.5) did the later stages the same way on 2026-12-08 and 2026-12-09. Bob chose the target (a Lean model of the dynamic wave solver, order independence first). "The Lean kernel checked every theorem." Every engine run below was made by Claude and not rerun for this wiki. The theorems were not rebuilt here (Q134).

**Counts.** The README's opening sentence says 154 theorems and eighteen defects in this part of the engine. Its body numbers findings 5 to 22, and its review-test section names findings 23 to 31. The queued findings document from the same branch opens "Updated 9 December 2026. 185 in the routing ... model". The counts do not agree (Q144).

**Claims worth keeping** (copied from the file; metric figures converted by us, source figure in parentheses)
- Engine: tag v5.2.4, commit 7952ca8. Lean 4.24.0, core only; no `sorry`, no `native_decide`; axioms `propext`, `Quot.sound`, and `Classical.choice` where rationals come in.
- The two theorems: the dynamic wave loops that run in parallel give the same answer in any order. Thread count independence holds in doubles; link-numbering independence holds only in exact arithmetic.
- Engine check (looped 20-junction grid, grid with larger pipes, 14-junction chain): THREADS 1 to 8 and junction shuffles are bit-identical; shuffling conduits changes 75% of values on the grid by up to 1.8e-10 relative, and the chain stays bit-identical. Lean `momentum` matches the engine to 5.3e-16 relative over 11,113 calls; `junctionDepth` to 1.9e-16 over 13,863.
- Signs: `dqdh`, node `sumdqdh` and `oldSurfArea` stay at or above 0 through a whole step. Counters on every call over five runs found no negative `dqdh`, no negative surcharged denominator, and a smallest denominator of exactly 1.
- Pumps break order independence: two pumps on a shared wet well, flat type 4 curves, give a flow routing continuity error of -99.95% against -0.013% for one pump. Startup and shutoff depths bring it to -1.60%.
- The Quiet Failure question: on a six-junction trunk with three-triangle RTK, RDII made and routing received the same volume to 0.0035 ft³ (0.0001 m³), and the same flows given as `[INFLOWS]` give the same -0.0095%. "RDII carries no continuity error of its own." Halving R moved the error to -0.0114%, removing RDII to -0.0184%, while the routing residual stayed between 519 and 597 ft³ (14.7 and 16.9 m³).
- No defect: a gage holds each entry for one recording interval, and dry weather flow patterns integrate to their nominal volume (about 2.826 million ft³ either way; 80,026.6 against 80,028.0 m³ over 10 days).

**The defects it lists** (finding number, the README's words shortened, the key numbers)

| # | Defect | Numbers |
|---|---|---|
| 5 | SLOT: area above the crown is width at current depth times height, so it falls from 1.29 to 1.78 full depths | stored volume falls about 2% of a full pipe as surcharge rises 0.3 to 0.8 depths; effect on results not measured |
| 6 | Pumps sharing a wet well depend on order and can take twice the inflow | -99.95% continuity; swapping two `[PUMPS]` lines changes 117 of 2,881 steps by up to 3.7e-3 relative |
| 7 | First variable step can fall below `MINIMUM_STEP` | `MINIMUM_STEP 0.0015` gives a 0.001 s first step; small |
| 8 | Evaporation and infiltration both booked for the same ponded water | about 15% of the runoff continuity error in these runs (Horton -0.153%, -0.130% corrected) |
| 9 | Green-Ampt drops the suction term when a step's increment is under 0.00001 ft | clay pond 6.56 ft (2 m), Ksat 0.020 in/hr (0.5 mm/hr), 30 days, 10 s step: about 326,800 gal seeped against 429,500 gal (1.237 against 1.626 million L), 24% less, continuity 0.002% |
| 10 | RDII resamples rain on a grid set by the shortest RTK limb; the RDII Ratio hides it | 1.5 times the RDII for a 1-h storm on an hourly gage with T 0.75 h, K 1; ratio still prints 0.100 |
| 11 | Groundwater books end-of-step fluxes, not what the ODE solver moved | continuity 6.463% at a 1 h step with a1 = 1, 0.218% at 1 min; shows in the report |
| 12 | Rooftop disconnection with roughness 0 never drains or overflows | 64.9 in (1,649 mm) in, 63.4 in (1,610.5 mm) left in storage against 1.57 in (39.9 mm) fixed; LID continuity 0.00% |
| 13 | Side orifices and surcharging weirs drop the submergence factor at the crown | 635 crown crossings, 37.5 min near the crown, with tailwater 0.52 ft (0.16 m) above the crest |
| 14 | Mitered culverts (codes 5, 37, 46) use ten times HDS-5's slope term | 2.95 ft (0.9 m) culvert at 5% slope: headwater 6.02 ft against 5.09 ft (1.835 against 1.551 m) |
| 15 | A `TIME =` premise between rule evaluations never fires | 5 min rule step, 5 s routing, `TIME = 0.1 h`: 0 actions, 0 warnings |
| 16 | A grate inlet can capture negative flow on steep streets | 1,865 negative-capture steps on a 20% street with splash velocity 0.98 ft/s (0.3 m/s) |
| 17 | PID control uses the routing step when RULE_STEP is set | 5 min rule step: depth 2.75 ft at 3 h against 6.66 ft with the rule-step time (0.839 against 2.031 m); setpoint 6.56 ft (2 m) |
| 18 | A partly open V-notch uses the triangle's submergence exponent | 9.8% too much at setting 0.75, 11.8% at 0.6 |
| 19 | A submerged bottom orifice counts the tailwater twice | 305 crossings of `hCrit`, 22 min near it |
| 20 | A monthly evaporation adjustment can make evaporation negative | runoff 1.461 to 1.680 in (37.099 to 42.681 mm), +15% |
| 21 | Hargreaves evaporation is NaN above the Arctic Circle near the solstices | latitude 70°, 18 to 21 June: nan evaporation, nan continuity, no message |
| 22 | Any continuity imbalance under 1 ft³ prints as 0.000% | lab flume: 5.30 ft³ in, 4.92 ft³ accounted (0.1500, 0.1392 m³), a 7.2% imbalance reported as 0.000% |

Each row carries the offending C lines in the README. The fixes it names are one line each for 9 (move `f2 -= df2` above the test) and 12 (assign the overflow rate).

**Limits it states.** Not a verified engine: nothing proves the C compiles to what the Lean says. Not convergence. "Any order" means any sequential order. `linkFlow` and `initNode` are not checked against the engine. Stages 5, 6 and 7 are first passes. RDII is one triangle with fixed monthly parameters.

**Feeds:** [SwmmDynwave](../entities/swmmdynwave-lean.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Green-Ampt Newton test order](../concepts/green-ampt-newton-test-order.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [Pumps and pump curves](../concepts/pumps-and-pump-curves.md), [RDII unit hydrographs (RTK)](../concepts/rdii-unit-hydrographs.md), [Quiet Failure (app)](../entities/quiet-failure.md), [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
