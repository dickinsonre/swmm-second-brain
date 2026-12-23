# OpenSWMM 6 has changed its code for 22 of the numbered SWMM5 Lean findings and seven of the S6 findings

**Status:** read from the repository; nothing was built or run
**Date:** 2026-12-23
**Drafted by:** Claude (Anthropic), at Bob's request "Refresh the brain from the repos that changed, and list what needs me."

## What this file is
Part 1 is Claude's reading of HydroCouple/openswmm.engine, branch `swmm6_rel`, at commit fd15b3a5 (23 December 2026). Part 2 is the project's own words: the full messages of 32 commits, copied unchanged with `git log`. The commits are by Caleb Buahin and the OpenSWMM contributors; the repository is Apache-2.0, Copyright 2026 HydroCouple Developers (its `LICENSE` at fd15b3a5). Source: https://github.com/HydroCouple/openswmm.engine/tree/swmm6_rel

## Part 1. What was read

- Commits were found by searching the messages on `swmm6_rel` since 20 November 2026 for "Lean finding", "Dickinson", "swmm6-lean" and "swmm5-xsect-lean" (28 commits, counting 039359b2, found through its issue #271), plus four follow-ups that change the same code (6c2f29c2, b8da071d, 47925b98, 598b907f).
- The work sits under `[Unreleased]` in CHANGELOG.md, above 6.0.0-alpha.4 (2026-09-08). No engine release tag holds it. The Python tag py-v6.0.0a4.dev5 (20 December 2026) does: efc60660 and c049e515 are both in its history. PyPI has openswmm 6.0.0a4.dev5, uploaded 20 December 2026.
- Numbered SWMM5 Lean findings the messages name as the reason for a change: 2, 3, 6, 8, 10, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 27, 28, 29, 30, 31. Commit 44e67e80 (groundwater fluxes booked at the end of the step) also says "finding 30", but that defect is number 11 in the brain's list, where 30 is concentration treatment. With it the count is 22.
- Commit c049e515 names finding 9 and says it was "read there as a dropped suction term"; what it corrects is the bottom area of a metric storage unit. It does not say the Newton test order of finding 9 was changed.
- S6 findings named: S6-7, S6-9, S6-10, S6-11, S6-12, S6-13, S6-17.
- No commit message found by this search names findings 1, 4, 5, 7, 13, 21, 25, 26 or 32 to 40. That is a search result, not proof that nothing changed. S6-17 describes the same defect as finding 40 (conduit water at an outfall that follows the stage); the message does not make that link, Claude does.
- 21 of the 28 messages say "departs from EPA SWMM 5.2.4", so OpenSWMM 6 and EPA 5.2.4 now part on decks that meet these conditions.

Three open questions of the brain, looked up in the same repository:

- **When FLOW_ROUTING FV arrived.** At tag v6.0.0-alpha.3 (86c28a88, 11 August 2026) `src/engine/input/handlers/OptionsHandler.cpp` line 146 accepts `FV` and `FINITE_VOLUME`, lines 328 and after read the `FV_` keys, and `src/engine/hydraulics/fv/` holds the solver. CHANGELOG.md lists "`FLOW_ROUTING FV` — an explicit conservative finite-volume solver" under 6.0.0-alpha.4.
- **The license at develop 8dd7387c.** `LICENSE` there begins "MIT License / Copyright 2026 Caleb Buahin"; `python/pyproject.toml` says `license = { file = "LICENSE" }`; there is no `NOTICE`. At swmm6_rel fd15b3a5 `LICENSE` is the Apache License 2.0 and there is a `NOTICE`.
- **Finding 1 and the egg table.** At fd15b3a5 `src/engine/hydraulics/XSectLookup.hpp`, `lookup_exact`, still holds the quadratic refinement for the first two table intervals (`if (i < 2)`), the code finding 1 is about. Commit a924d30c says the section-factor tables "were rebuilt on 27 November".

## Part 2. The commit messages, unchanged

### 47925b937 (Caleb Buahin, committed 2026-12-21)

```text
Solve adjoining slot-sealed junctions' Newton step together (#387)

Since efc60660 (#264) a SLOT junction above its crown takes a Newton step on
As*(y - y_old) = dV(y) instead of the MIN_SURFAREA floor. Each junction took
it alone, holding its neighbours' heads fixed, so along a run of sealed
junctions the trials converged at about 0.71 per trial or slower: extran3-rtc
ran out of its 8 trials in 47.6 % of steps (0.8 % before efc60660), and
many-isolated-nodes-special went from 2.7 to 4.8 trials per step.

Sealed junctions that share a conduit now take the step together, with the
conduits' coupling kept:

  (As_i + dt/2 sum_k dq_k/dh) dy_i - dt/2 sum_(sealed j) dq_ij/dh dy_j = R_i

solved by Jacobi-preconditioned conjugate gradients before the node update,
in v6 (DWSolver::solveSlotSealedHeads, EXPLICIT node continuity) and in
legacy (solveSlotSealedHeads in dynwave.c) with the same arithmetic order. Its
fixed point is the one-at-a-time step's. A sealed junction with no sealed
neighbour keeps its own step bit for bit, and so does a flooded one: it sits
at its cap and spills its excess, so its head is fixed, and counting it free
left its neighbours' mass balances unmet (extran3-rtc continuity -0.56 % to
-1.71 % before that exclusion). setNodeDepth and the joint solve now share
one sealed-junction test, DWSolver::slotSealed.

All 33 SLOT decks of the benchmarks corpus, v6 (legacy identical on every
deck); trials per step / % of steps not converging / continuity %:

  extran3-rtc               5.26 / 47.57 / -0.569  ->  5.23 / 0.69 / -0.558
  kevin-test-model (+v12)   2.53 /  1.70 / -0.000  ->  2.47 / 0.11 / -0.017
  many-isolated (1st day)   4.83 /  2.89 /  1.108  ->  3.39 / 3.74 /  1.495
  exam1-sw5, extran1/2/5/7, extran4-zero-width, session78, backinflow:
  within 0.07 trials and 0.07 points; the other 20 decks unchanged.

many-isolated stays above the issue's 2-2.7 target: most of its sealed
junctions have no sealed neighbour. Leaving the flows of conduits between
Newton-step nodes unrelaxed brought it to 2.8, but the #245 rough-pipe deck at
60 s then failed to converge in 97.9 % of steps, so that is not included.

A new test runs an eight-pipe sealed chain on both engines (3.68 trials,
1.11 % unconverged and -0.060 % continuity before; 2.60, none and 0.000 now)
and requires the two engines to agree. test_engine_slot_variable_step_surcharged
(20 tests), the mass balance, hotstart, routing, semi-implicit continuity,
junction storage, slot area, rapid fill and variable-step parity tests of
both engines pass.
```

### b8da07112 (Caleb Buahin, committed 2026-12-18)

```text
Take RDII rain chunks by elapsed seconds, never a step early

Both engines took a tick's rain chunks while the chunk's date, advanced
by datetime_addSeconds, was before the tick's, StartDateTime + elapsed
/ 86400: the same instant rounded two ways. Once a run's elapsed days
are large against its start date (8192 days from 1948, 2^17 from 2548,
one from 12/31/1899), every third 900 s tick also took the chunk that
starts at its own instant, and the next tick took none. #220 made 6.0
copy that. Since #279, legacy reads that early chunk's rain from the
gage, while 6.0 had recorded rates only up to the tick and held the
last one, so 6.0 lost or gained a chunk of rain wherever a record
started or ended there. On benchmarks 1000yearsimulation-case5 the
parity pair left legacy from 2907-03-13 18:00, the 359th year (RDII
inflow 0.005328 cfs against 0.008631).

Both engines now compare the chunk's start with the tick in exact
elapsed seconds (legacy UHGroup.gageTime, 6.0 gage_elapsed), so every
tick takes the one chunk that ends at it. The chunk's date still sets
its month, and the tick's date still dates the saved RDII record.
6.0's chunkRainDepth no longer extends the last recorded rate past the
tick. After the point where ticks used to tip, every third RDII row no
longer carries the next row's value; this departs from EPA SWMM 5.2.4.

Tests, in RdiiChunks (6.0) and SolverRdiiChunks (legacy):
StormFromAStartOn18991231KeepsTheVolume and
StormFromAStartOn20260101KeepsTheVolume. An hour of rain on a run's
second day books 10.000 acre-ft by hand. Before the fix, the run from
12/31/1899 gave 7.500 in 6.0 and 10.312 in legacy; the run from
01/01/2026 gave 10.000 in both. The #220 test's pins and legacy RDII
records move to the recession (32 of 208 records, every third tick
from 1970-10-05 00:30); both engines write the same RDII file.

Refs #344.
```

### c049e5158 (Caleb Buahin, committed 2026-12-17)

```text
Convert a storage unit's bottom area to square feet for its seepage

Storage seepage splits a unit into a bottom, which seeps under the full
ponded depth, and banks, which seep under half of it. The bank area is
the surface area less the bottom area. For FUNCTIONAL, CYLINDRICAL,
CONICAL and PYRAMIDAL shapes the bottom area came straight from the
shape coefficients, which stay in the deck's units, while the surface
area is in ft2. In an SI deck the floor was therefore 10.76 times too
small, and the rest of it seeped as bank at half the depth. A
vertical-walled 1000 m2 pond 0.5 m deep (Psi 320 mm, Ksat 1.0 mm/h,
IMD 0.3) seeped 0.106 m in 24 h where Green-Ampt gives 0.120 m; the
same pond in US units already seeped 0.120 m (SWMM 5 Lean finding 9 by
Robert Dickinson, read there as a dropped suction term).

Divide the bottom area by UCF(LENGTH)^2 in both engines, as the TABULAR
case already does. US decks (a factor of exactly 1), tabular curves and
constant-rate seepage are unchanged: both parity corpora are
byte-identical. Of the benchmark decks only gw-mod-horton-seepage-swmm5
moves (exfiltration 0.029 to 0.032 x10^6 L, both engines alike). This
departs from EPA SWMM 5.2.4.

Refs #280
```

### dd2ece674 (Caleb Buahin, committed 2026-12-17)

```text
Treat a concentration function without DT on the inflow, once

A C = treatment function was applied to the whole contents of its node
on every routing step, with its pollutant names read as the node's
concentration. At a storage unit that compounds: SWMM5 Lean finding
30's C = 0.25 * TSS on 0.2 m3/s at 100 mg/L into a 2,000 m2 unit left
0.073 mg/L at a 5 s step and 0.431 mg/L at 30 s, where the function
asks for 25, in both engines.

A C function that does not use DT now treats the inflow stream once,
as an R function does: its pollutant names read the inflow
concentration, the removal it implies, R = 1 - MIN(Cin, C) / Cin, caps
the node at (1 - R) Cin, and no treatment happens while no water
enters. A C function that uses DT is per-step kinetics by construction
(the product of exp(-k dt) over the steps is exp(-k t)), so it keeps
treating the node's contents every step. treatsInflow() in treatmnt.c
and the treatsInflow lambda in applyNodeTreatment carry the same rule:
an R function, or an expression without a DT token. Both engines carry
the change for report parity. This departs from EPA SWMM 5.2.4.

Finding 30's decks now leave 25.000 mg/L at 5 s and 30 s in both
engines; their R = 0.6, HRT and DT-decay variants are byte-identical.
Of 764 distinct decks with a [TREATMENT] section in the engine tests
and the benchmark corpus, four change, alike in both engines: two
copies of 193-h-h-si-units-elements, whose
C = TSS * (1 - EXP(-11*Temperature)) at a storage unit now reads the
inflow's Temperature (TSS reacted 32.68 -> 3.54 kg), and two simon-epa
decks with a C function at a junction, in the last digit. Three decks
with C functions at storage units never treat in the corpus (kembla's
rain file is missing; master-gw and 132-nodes-96-subs set
IGNORE_QUALITY). Run with kembla's own design storm or with quality
on, their TSS reacted goes from 2,286 to 1,927 kg, 1,421 to 1,134 kg
and 3.23 to 0.11 lb; master-gw and 132-nodes agree between the engines
to every printed digit. On kembla 6.0 and legacy already part upstream
of the treated units (the inflow's TSS and ZINC differ from the fourth
hour on in the base build); a C function applied once follows that
inflow directly, so their TSS reacted now differs by 0.7 %.

As with an R function, the treated inflow concentration caps the
node's, so a burst of cleaner inflow lowers what a storage unit holds:
kembla's FF1 drops from 676 to 49 mg/L when reverse flow from its
biofilter over weir OF1A outweighs a 0.8 L/s inflow.

test_treatment_concen_step checks 25 (C) and 40 (R) at 5 s and 30 s in
both engines. In test_treatment_expression_type, S1 and S2 (C = B, no
DT) now expect A capped by B's inflow concentration (100) rather than
B's node concentration; new S5 and S6 keep the node reading for a C
function with DT. The [TREATMENT] reference (engine manual Chapter 2)
and Reference Manual Vol. III 5.4.2 state the rule.

Found by Robert Dickinson as SWMM5 Lean finding 30.

Refs #275.
```

### 2cc971875 (Caleb Buahin, committed 2026-12-17)

```text
Use the rectangle's submergence exponent for a partly open V-notch weir's center

A V-notch weir with setting < 1 is routed as a trapezoid: a rectangular
center of width W(y) at the gate's bottom, q1 = Cd W h^1.5, and the
triangular sides, q2 = Cd2 s h^2.5. Villemonte's submergence factor
(1 - (h2/h1)^n)^0.385 takes n from the free-flow law of each part, and
both engines looked n up by the weir's input type, so the center kept
the triangle's 2.5 (SWMM 5 Lean finding 18 by Robert Dickinson). At a
submergence ratio of 0.5 that factor is 0.928 where the rectangle's
1.5 gives 0.846, 10 % more flow through the center.

Pick the exponent by the effective type (trapezoidal while the gate is
partly open) in both engines. Fully open V-notch weirs, every other
weir type and unsubmerged flow are unchanged (both corpora
byte-identical). This departs from EPA SWMM 5.2.4.

Refs #288
```

### aba4b904e (Caleb Buahin, committed 2026-12-17)

```text
Floor a grate inlet's frontal capture efficiency at zero

HEC-22 Eq. 4-18 fits the share of the frontal flow a grate keeps once
the street velocity V passes the splash-over velocity Vo as
Rf = 1 - 0.09 (V - Vo). The fit turns negative 11.1 ft/s past Vo and
EPA SWMM 5.2.4 never floors it, so a grate on a steep street captured
a negative flow: on a 10 % street carrying 60 cfs at 12.6 ft/s a
GENERIC grate with a 0.5 ft/s splash-over velocity drew 1.0 cfs out of
its sewer node (SWMM 5 Lean finding 16 by Robert Dickinson).

Floor Rf at 0 in both engines; the grate then keeps its side-flow
share, 1.15 cfs in the sentinel deck. Grates below splash-over and
every other inlet are unchanged (both corpora byte-identical). This
departs from EPA SWMM 5.2.4.

Refs #287
```

### a924d30c8 (Caleb Buahin, committed 2026-12-17)

```text
Raise the circular section-factor cap to the table's peak

sMax caps the section factor that the normal-depth and kinematic-wave
inversions can reach. The section-factor tables were rebuilt on
27 November and the circle's now peaks at 1.08208 sFull, but CIRCULAR,
FORCE_MAIN and FILLED_CIRCULAR kept EPA SWMM 5.2.4's 1.08 sFull, so
section factors between the two were unreachable (SWMM 5 Lean finding
3 by Robert Dickinson). The legacy table peaks at the same value.

Use 1.08208 in both engines. The other closed shapes' constants already
sit at or above their tables' peaks and are unchanged; a unit test now
holds every cap to its table. Only a circular conduit whose
normal-depth lookup is capped, or one routed by kinematic wave, can
move, by at most 0.19 % in the cap (see the issue for the corpus
count). This departs from EPA SWMM 5.2.4.

Refs #289
```

### 3b800b355 (Caleb Buahin, committed 2026-12-17)

```text
Use HDS-5's slope correction for a culvert mitered to its slope

The FHWA inlet-control equations (HDS-5, Appendix A) carry a slope
term Ks * S with Ks = -0.5 for every inlet and +0.7 for the mitered
ones (codes 5, 37 and 46). EPA SWMM 5.2.4 codes the mitered term as
7.0 S, ten times HDS-5, so a mitered inlet on a 2 % slope demanded
0.38 ft more headwater for 60 cfs through a 3 ft pipe: 6.01 ft where
HDS-5 gives 5.63 (SWMM 5 Lean finding 14 by Robert Dickinson).

Change the constant to 0.7 in both engines. The factor feeds the
submerged limit, the submerged equation and the Form 1 unsubmerged
root, so the one constant corrects all three. Culverts with any other
inlet code and decks without culverts are unchanged (both corpora
byte-identical). This departs from EPA SWMM 5.2.4.

Refs #281
```

### 6c2f29c7c (Caleb Buahin, committed 2026-12-17)

```text
Keep RDII rain chunks long and let unit hydrographs share a gage

The #279 chunk length, the greatest common divisor of the shortest unit
hydrograph limb and the wet step, falls to 1-4 s for limbs that are not
round numbers: a 233 s limb at a 900 s wet step gave 1 s. The ring of past
chunks and the convolution grew by the same factor, and the 6.0 engine ran
past ten minutes on a 115,468-node deck. When the common divisor is under a
quarter of the limb, the chunk is now the largest divisor of the wet step
not above the limb (225 s there). Both engines.

In legacy, each chunk read the gage by walking it over its own span. A gage
only marches forward and keeps its rate between records, so a second unit
hydrograph on the same gage, walking the step after the first had passed a
record boundary, zeroed the rate the first then read until the next record:
RDII fell to zero on decks with an unused unit hydrograph on the RDII gage.
Each gage's rate runs are now recorded once, forward, and every chunk
integrates over them. The 6.0 engine records rates per group and was not
affected.

Refs #279
```

### a09682040 (Caleb Buahin, committed 2026-12-17)

```text
Book the rain that fell over each RDII chunk, in its own month

RDII convolves rain in chunks of the shortest unit hydrograph limb, capped
at the wet step. Three faults lost or misplaced rain, in both engines:

- Every chunk of an RDII step took the gage rate at the step's first chunk
  (the Gage.isCurrent memo), so a chunk that straddles the end of a gage
  record booked the earlier rate for its whole length. Each chunk now
  integrates the gage's rate over itself (legacy getChunkRainfall walks the
  gage record; 6.0 records each runoff substep's rate as a segment and
  integrates the segments). The memo and TGage.isCurrent are removed.
- A chunk length that does not divide the wet step drifted against the RDII
  steps, which the convolution samples unevenly. The chunk length is now the
  greatest common divisor of the old length and the wet step; one that
  already divides the wet step is unchanged.
- A chunk was tagged with the month of the RDII step that processed it, so
  the chunk that ends at midnight on the 1st took the new month's R, T and K.
  It now takes its own month, as the initial abstraction already did.

On the issue's cases (SWMM5 Lean findings 10 and 23) RDII inflow goes from
250 to 500 m3 (hand 500), 513 to 428 (427.5) and 550 to 600 (600); the
5-minute control stays at 500. This departs from EPA SWMM 5.2.4.

Refs #279
```

### 49258e7a9 (Caleb Buahin, committed 2026-12-17)

```text
Refuse an RDII unit hydrograph whose base time falls before its peak

An RTK unit hydrograph with K < 0 has a base time T (1 + K) shorter
than its time to peak T, so the triangle is cut off on its rising limb
and the response carries only 1 + K of its unit volume, with no
message: the EPA example simple-two-pump-model's CHES_47_SEP Short
(K -0.4177) delivers 58 % of its RDII (SWMM 5 Lean finding 27 by
Robert Dickinson). Only tPeak < 0, R < 0 and sum R > 1.01 were checked.

Report ERROR 151 (a Unit Hydrograph in set %s has invalid time base)
for a response with R > 0 and tBase < tPeak, in both engines' unit
hydrograph validation. K = 0, a vertical fall at the peak, still
carries the whole unit volume and stays accepted, as do rows with
R = 0. Valid decks are unchanged (parity corpus byte-identical). This
departs from EPA SWMM 5.2.4.

Refs #293
```

### 670e8fca9 (Caleb Buahin, committed 2026-12-17)

```text
Evaluate control rules over the rule step when RULE_STEP is set

With RULE_STEP > 0 the rules run once per rule step, but two parts of
the evaluation still assumed only a routing step had passed since the
previous one. An equality time premise (TIME, CLOCKTIME, TIMEOPEN,
TIMECLOSED) matched only within half a routing step of its target, so
a target between two rule evaluations never fired: TIME = 0:06:00
under a 5 min rule step took no action (SWMM 5 Lean finding 15 by
Robert Dickinson). A PID action integrated and differentiated over the
routing step, so a pond held at a 6 ft target by a PID orifice stood
at 4.69 ft / 2.29 ft after 12 h under 5 / 15 min rule steps where
RULE_STEP 0 held 6.03 ft (finding 17).

Pass the time since the previous evaluation, the rule step when
RULE_STEP > 0 and the routing step otherwise, in both engines: 6.0
evaluate() forms half_step and the PID dt from that interval, legacy
routing.c hands it to controls_evaluate as tStep. The premise fires at
the nearer rule evaluation, as it already fired at the nearer routing
step, and the controller integrates the time that passed: the 5 min
rule step now holds 6.000 ft, and a 15 min step with an integral time
of 30 min holds 5.999 ft (with a 10 min integral time, shorter than
the interval, the same gains swing, as they would at any 15 min sample
interval).
RULE_STEP 0 decks are untouched (both corpora byte-identical). This
departs from EPA SWMM 5.2.4.

Refs #276, #277
```

### 540971a08 (Caleb Buahin, committed 2026-12-17)

```text
Cap a kinematic wave conduit's inflow at full flow before the solve

A kinematic wave conduit whose inflow exceeded full flow booked only
full flow, and its upstream node flooded the excess, but the continuity
equation was solved with the uncapped inflow (C2 - qin with qin > 1)
and the inflow was capped only afterward. The conduit then passed the
excess on as well, so that water was counted twice: at the outfalls or
again as flooding downstream. Routing continuity was -2.0 % on SWMM5
Lean finding 28's deck at peaks of 0.8 and 1.8 m3/s, in both engines,
against 0.3 % at 0.5 m3/s, where no conduit is full.

kinwave_execute (legacy) and solveConduit (6.0) now set the normalized
inflow to 1 together with the inlet area when it reaches full flow,
before the solve; the post-solve cap is gone. A step at or below full
flow is unchanged. Both engines carry the change for report parity.
This departs from EPA SWMM 5.2.4, which solves with the uncapped inflow.

Finding 28's 24 decks (four dividers, 30 s and 60 s steps) close to
within 0.16 % at peaks 0.8 and 1.8 and are byte-identical at 0.5. Of
1,327 distinct kinematic wave decks in the engine tests and the
benchmark corpus, 252 change, 219 of them parser mutants of one deck;
the error moves up on every one as outflow or flooding falls by the
water no longer counted twice. KWAmaxBounds.OverflowReturnsFullPipe
expected the full-flow fallback that the uncapped inflow forced on a
cold pipe; it now expects a solved step, with its bounds unchanged.

Refs #273.
```

### 8434aeab7 (Caleb Buahin, committed 2026-12-16)

```text
Match a CLOCKTIME equality premise on both sides of midnight

The time of day lives on a circle, but the half-step equality window
of a CLOCKTIME premise, [target - h/2, target + h/2), was never wrapped
round the day. For CLOCKTIME = 00:00:00 the half before midnight was
never seen: with a 7 s routing step the evaluations either side of
midnight fall at 23:59:59 and 00:00:06, both miss, and the rule does
not fire that day (SWMM 5 Lean finding 24 by Robert Dickinson).

Move the clock time by whole days to within half a day of the target
before the window test, in both engines: 6.0 compareTimes gets a
circular flag that only the CLOCK_TIME premise passes (batch and
scalar paths), legacy splits the r_TIME / r_CLOCKTIME case. The shift
is exactly zero whenever the two times are within half a day, so every
other comparison is bit for bit what it was; <> is the complement and
the ordering operators are untouched. Both corpora are byte-identical.
This departs from EPA SWMM 5.2.4.

Refs #278
```

### c05e6e73c (Caleb Buahin, committed 2026-12-16)

```text
Refuse a rooftop disconnection LID whose surface roughness is zero

A rooftop disconnection drains only through its surface flow, alpha =
PHI / roughness * sqrt(slope), and it is the one LID type that can
never overflow. With a roughness of 0 both engines set alpha to 0 and
the roof held every drop with no message: runoff and drain 0 where the
same roof with roughness 0.1 drains 1.98 in (SWMM 5 Lean finding 12 by
Robert Dickinson).

Report ERROR 185 (invalid parameter value for LID) naming the LID when
a rooftop disconnection's surface roughness is <= 0: 6.0 in the LID
parameter validation, legacy in validateLidProc with a " - check
rooftop surface roughness" suffix like the swale check. The other LID
types keep roughness 0 as immediate overflow. Valid decks are unchanged
(both corpora byte-identical). This departs from EPA SWMM 5.2.4.

The legacy report_writeErrorMsg copied the message format into the
shared Msg buffer, the same buffer lid.c passes as "ID - check ...", so
every LID validation error printed an empty name (the swale, pavement,
drain and Green-Ampt checks too). It now keeps a copy of the text first.

Refs #291
```

### 2fd885108 (Caleb Buahin, committed 2026-12-16)

```text
Refuse a RECT_TRIANGULAR section whose triangle is taller than the section

Both engines checked only that the top width and the triangle height
were positive, so RECT_TRIANGULAR 1.0 2.0 1.5 (a 1.0 m section over a
1.5 m triangle) was accepted and ran with a full area of 0.50 m2, the
triangle cut off at the full depth, and a negative rectangular depth in
every formula above it (SWMM 5 Lean finding 2 by Robert Dickinson).

Reject Geom3 > Geom1 in both setParams; the existing error path reports
"ERROR 119: invalid cross section for Link ..." naming the link in both
engines. A triangle that exactly fills the section stays accepted. Valid
decks are unchanged (both corpora byte-identical). This departs from
EPA SWMM 5.2.4, which accepts the deck.

Refs #290
```

### 44e67e80a (Caleb Buahin, committed 2026-12-16)

```text
Book the groundwater fluxes the step integrated, not the end-of-step rates

The groundwater ledger charged each step with the upper and lower zone
evaporation and the deep loss at the END of the step, times the step,
and the lateral flow as the trapezoid of the old and new rates, while
the stored water moved by the adaptive Runge-Kutta integration of those
same rates over the step. The longer the dry step the wider the gap: a
1 h dry step on a thin aquifer closed at 0.107 % (0.008 % at 1 min),
6.46 % on the reporting deck of SWMM 5 Lean finding 30 by Robert
Dickinson.

Integrate the four fluxes as passive components of the groundwater
system: the integrator gets an n_err argument so the error norm and the
step control look only at the first n_err components, which keeps theta
and the lower zone depth bit-identical to the two-equation solution
(every .out is unchanged, both corpora). The ledger books the integrals
instead of the rates. Legacy mirror: odesolve_integrate_partial, MAXODES
6, gwater.c carries x[2..5] and updateMassBal books them. This departs
from EPA SWMM 5.2.4 in the report and the mass-balance API only.

Refs #274
```

### ee08bd948 (Caleb Buahin, committed 2026-12-16)

```text
Carry the donor/receiver area ratio when plowing snow to a subcatchment

Plowed snow sent to another subcatchment (the SUBCATCH share of a
[SNOWPACKS] REMOVAL row) moved as a depth scaled only by the plowable
and pervious area fractions. The ratio of the two subcatchments' areas
was missing, so a 1 ha donor plowing onto a 20 ha receiver created
water and an equal-area pair closed (SWMM 5 Lean finding 29 by Robert
Dickinson). 6.0 already had the ratio, but applied it only for completed
snow sources and external receivers.

Apply the donor/receiver non-LID area ratio to every transfer in the
degree-day solver and add the same factor to the legacy mirror's
snow_plowSnow. The conservative_plowing flag now gates nothing; it stays
because it is part of the snow checkpoint layout. Decks that do not plow
to a subcatchment of a different size are byte-identical (both corpora
unchanged). This departs from EPA SWMM 5.2.4.

Refs #286
```

### 4262369d2 (Caleb Buahin, committed 2026-12-16)

```text
Infiltrate from the depth left after surface evaporation

On a pervious subarea the surface evaporation is limited to the ponded
depth, and infiltration was then computed from the full ponded depth.
Every infiltration model caps itself at the rainfall plus the ponded
depth over the step, so as a pond drained the same last water was
charged twice and runoff continuity went negative under every model
(-0.15 % Horton and Green-Ampt, -0.125 % curve number on the reporting
decks; SWMM 5 Lean finding 8 by Robert Dickinson). The 6.0
spatial-fractions path already passed the evaporation-reduced depth.

Pass max(0, depth - surfEvap * dt) to the infiltration model on every
path in 6.0, and give the legacy mirror's getSubareaInfil the surface
evaporation rate so it passes the same depth. On a 1 ha pervious deck
with 5 mm/day of evaporation the runoff continuity error moves from
-0.069 % (Horton) and -0.521 % (Green-Ampt) to 0.000 %, both engines
printing the same runoff block. Results change for every deck where
evaporation and infiltration act on the same draining pond; decks
without evaporation are byte-identical (both corpora unchanged). This
departs from EPA SWMM 5.2.4.

Refs #285
```

### b32b51732 (Caleb Buahin, committed 2026-12-16)

```text
Floor an adjusted evaporation rate at zero

The [ADJUSTMENTS] EVAPORATION value is added to the month's evaporation
rate with no floor, so a -3 mm/day adjustment on a 1 mm/day rate gave
-2 mm/day and "evaporation" added water: -60 mm of evaporation loss on
a 1 ha subcatchment over 30 dry days, most of it then infiltrated
(SWMM 5 Lean finding 20 by Robert Dickinson). A negative adjustment is
valid input used to lower a rate, so this is not an input error.

Floor the adjusted rate at zero wherever the adjustment is added: the
daily climate step, the time-series and pan paths of the engine step,
the source-clock groups, and the evaporation preview (effective_rate;
the reported adjustment stays as authored), and the legacy mirror's
setEvap. The system-wide forcing and the API-prescribed rate still
apply after the floor. A deck whose adjusted rate never crosses zero is
unchanged: the control deck and both corpora are byte-identical. This
departs from EPA SWMM 5.2.4.

Refs #292
```

### 750437da7 (Caleb Buahin, committed 2026-12-16)

```text
Print a continuity imbalance under one cubic foot

The runoff, groundwater and flow routing continuity errors were printed as
zero whenever the inflow and outflow totals differed by less than 1 ft3,
whatever the totals. On a lab flume (5.3 ft3 in) a 7 % imbalance read
0.000 %, and the Rubinato steady decks of #301/#328 read 0.000 % while
carrying 0.66-0.76 % (about 2 m3 through the flume) (SWMM 5 Lean finding 22 by Robert Dickinson). At the printed
precision of 0.001 % the cut-off only ever changed the line for decks with
less than 200,000 ft3 of inflow, exactly the small decks where the number is
informative.

Drop the absolute cut-off in the 6.0 report and API
(routing_report_error, the groundwater block) and in the legacy mirror
(massbal.c runoff, groundwater and routing errors); the totalInflow > 0
guard stays and the quality ledgers keep their 0.001 mass cut-off. Reports
change only where the cut-off was hiding an error; every .out is
byte-identical; a negative imbalance below the printed precision
now prints as -0.000, as it always did on large decks. This departs from EPA SWMM 5.2.4.

Refs #284
```

### 66b88ba2b (Caleb Buahin, committed 2026-12-16)

```text
Correct a submerged bottom orifice for its tailwater once in both engines

In its weir regime a bottom orifice whose tailwater stands above its crest
already takes the head difference h1 - h2 as its head. EPA SWMM 5.2.4 then
multiplies the flow by Villemonte's submergence factor as well, so the
tailwater counts twice and the flow jumps by 1/F where the orifice regime
takes over; an inflow inside that jump has no steady state (SWMM 5 Lean
finding 19 by Robert Dickinson). A storage unit draining 2.2 cfs through a
1 ft bottom orifice to a 1 ft stage reversed its flow 2840 times in
six hours under the default EXPLICIT node continuity; SEMI_IMPLICIT had
skipped the second factor since it was introduced and shows none.

Drop the factor on the EXPLICIT path as well, in the 6.0 engine and in the
legacy mirror so the two keep report parity: the deck now settles
(0 reversals), the structure-law tests expect the same steady
state from both continuity options and both engines, and every deck without
a submerged bottom orifice in the parity corpus is byte-identical. This
departs from EPA SWMM 5.2.4, which keeps the second factor.

Refs #282
```

### 0f5183dd7 (Caleb Buahin, committed 2026-12-16)

```text
Store the water above an open channel's crown at a deeper junction

Under dynamic wave, a plain junction whose maximum depth rises above
the crown of an open conduit joining it was treated as surcharged once
its depth passed that crown: its head moved by the flow imbalance over
the links' small dq/dh and no water was booked. At an on-sag street
inlet the inlet then captured at a head the street never held, so
routing continuity was -37 % for a grate inlet on sag and -41 % for a
grate and curb inlet, in both engines (SWMM5 Lean finding 31).

Such a junction (no storage area, full volume, surcharge depth, capture
or virtual role; joined by an open, non-dummy conduit; full depth more
than FUDGE above that crown) no longer surcharges. It keeps the
surface-area depth update above the crown and books the water standing
there as its volume, which enters the routing mass balance and drains
back out; the stored increase comes off its overflow. If it cannot
pond, its overflow is a flooding loss, and the flooding statistics list
it only while it overflows or ponds above its maximum depth. A junction
whose full depth sits at its highest crown, rounding included, keeps
its surcharge test. Both engines carry the change for report parity.
This departs from EPA SWMM 5.2.4, which surcharges these junctions.

The #272 sag decks now close to within 0.2 % (EXTRAN, SLOT,
SEMI_IMPLICIT and TPA). Of 2,652 distinct dynamic wave decks in the
engine tests and the benchmark corpus, 1,388 run to the end in both
builds: 1,314 give byte-identical output and 74 change, 6.0 matching
legacy on every changed deck that runs in 6.0.

Refs #272.
```

### dcdfc820a (Caleb Buahin, committed 2026-12-15)

```text
Book a stage boundary's conduit water at the outfall

A conduit's volume is (A(y1) + A(y2)) L / 2 from its end depths, and
each end node books its storage through its share of the conduit's
surface area times its depth change. A FIXED, TIDAL or TIMESERIES
outfall sets the depth at its end but never runs that update, so the
half of the conduit that follows the stage changed storage with no flow
to carry it: a 4500 ft channel to a stage falling from 8 ft to rest
reported 50.664 % continuity error and one rising from rest to 8 ft
reported -76.993 %, identical on the bundled legacy solver (Bob
Dickinson, S6-17).

After each routing step the dynamic wave now gives the mass balance the
update the outfall would have made, its surface-area share for the
step times the change of its end depth, per outfall. The ledger folds
it into that outfall's system discharge at the step, so the water the
stage pushed in counts as backflow and the water it drew out counts as
outflow. The share rather than half the end area keeps a stage-boundary
conduit on the accounting an interior conduit gets from its two nodes.
On that channel the fall now reads 0.038 % and the rise 0.069 % at a
10 s step, -0.024 % and 0.014 % at 2 s: the step-size term that is left.
Half the end area instead left 0.688 % and 1.342 % at every step size,
the (w1 - w_mid) L / 4 per foot a sloped surface leaves at the junction
unless the outfall's share pairs with it. The #258 opening deck, whose
ends start 6 ft apart and move oppositely for one second, reads 4.845 %
instead of -1.176 %: the second-order term an interior conduit's two
nodes leave, which the omitted share masked there; its bar moves to 6 %.
FREE and NORMAL outfalls, whose end depth follows the conduit's own
flow, are left alone, as are 2D coupled surface outfalls. Node and link
results are unchanged; the system outflow and external inflow series
carry the term; the per-step snapshot carries it once, and a checkpoint
restart books only the stage changes after the restart because both end
depths it needs are checkpointed.

Refs #304.
```

### c113efe5e (Caleb Buahin, committed 2026-12-15)

```text
Reference the swmm6-lean issues in the changelog
```

### 1fcd4026c (Caleb Buahin, committed 2026-12-15)

```text
Credit Bob Dickinson's Lean 4 assessment in AUTHORS

Robert (Bob) Dickinson's machine-checked assessment of 6.0.0-alpha.4
(https://github.com/SWMMBobSWMM6/Swmm6-lean) led to the three preceding
commits and to e686a129, and his 1729-model corpus is what the slot
changes were measured on.
```

### efc60660a (Caleb Buahin, committed 2026-12-15)

```text
Take a Newton step for slot-sealed junctions instead of the MIN_SURFAREA floor

Under SURCHARGE_METHOD SLOT (and DYNAMIC_SLOT) a junction above its
crown never takes EXTRAN's surcharge branch: its depth moved by
dV / max(As, MIN_SURFAREA) while only the conduits' slots book volume,
so where As is small beside the floor the junction filled like a
standpipe whose water was reported nowhere. Under SEMI_IMPLICIT the
held-volume ledger booked it at the junction and counted the slot's
share twice. EPA 5.2.4 has the same lines (dynwave.c 669-698).

A plain junction that stays above its crown for the whole step now takes
a Newton step on As*(y - y_old) = dV(y), Jacobian As + dt*sumdqdh/2, in
both node updates; its fixed point books exactly what moved the node.
Storage, chamber, virtual, inlet, capture and ponded nodes keep their
rules, and so does any node with an orifice, weir or outlet attached
(an orifice-fed junction otherwise oscillated on the slot's area alone:
One_Sub_Pump_Model 1.477 % -> -11.691 %). Under SEMI_IMPLICIT a slot
junction no longer holds the slot water. The legacy engine takes the
same step under SLOT, so the legacy/6.0 parity tests keep matching.

Unlike the proposed patch, the explicit step is not under-relaxed, as
EXTRAN's surcharge branch is not: relaxing a Newton step halves each
correction, and with it the #245 decks failed their limits (three-pipe
1.11 % of steps not converging against 0.16 %; surcharged orifice
1.670 % continuity error against 0.066 %). Without it they are back at
0.16 % and 0.057 %, and the force mains close further.

Routing continuity error (%), 02a43285 -> this commit:

  SLOT EXPLICIT        Small_Pump_FM 45.854 -> 0.000, pump_exam 59.292 ->
                       0.429, Hazen-Williams 49.135 -> 0.000
  SLOT SEMI_IMPLICIT   -7.571 -> 0.306, -11.852 -> 0.511, -8.459 -> 0.000
  DYNAMIC_SLOT EXPL.   49.742 -> 0.836, 63.127 -> 0.030, 51.408 -> 0.534
  DYNAMIC_SLOT SEMI    -3.206 -> 0.924, -7.644 -> 0.193, -1.281 -> 0.580
  3-pipe chain, SLOT EXPLICIT, fixed 20 s: 9.099 -> -0.076
  EXTRAN runs: byte-identical .out

On 21 corpus decks under SLOT and DYNAMIC_SLOT EXPLICIT (60 s limit),
the unrelaxed step beats the relaxed one on 10000FootSurchargeDepth
(10.129 -> 3.309 %, DYNAMIC_SLOT 1.843 -> 0.293 %), Engine_Change_3 SLOT
(-4.212 -> -1.512 %) and Exercise4_usgs_miami (1.203 -> 0.411 %), and
loses on air_release_valve SLOT (-5.244 -> 6.206 %; stock -0.499 %,
EXTRAN -84 %) and extran1_control_rules DYNAMIC_SLOT (-0.844 -> -4.228 %;
stock -1,241,160 %).

Unit tests: slot_variable_step_surcharged (13), massbalance (23),
hotstart (50), hotstart_save_failures (6), routing (84),
semi_implicit_continuity (3), junction_storage (20),
dw_slot_area_monotonic (1), dw_slot_rapid_fill (1) pass.

Found and proposed by Robert (Bob) Dickinson in his Lean 4 assessment of
OpenSWMM 6.0.0-alpha.4, finding S6-10 (with S6-11, the SLOT hot start
that follows it). Proved in SlotFloor.lean: slot_floor_unbooked,
semi_double_count, slotNewton_fixed_iff, slotNewton_eq_semiNew. Adapted
from his s6_open_v2_on_94c5bb9e.patch and slot_newton_524.patch.
Reference: https://github.com/SWMMBobSWMM6/Swmm6-lean
```

### 1b8ff7c88 (Caleb Buahin, committed 2026-12-15)

```text
Credit DYNAMIC_SLOT end nodes with half the slot over the input length

applyDPSGeometry grows a surcharged conduit's slot area by Ts*dhs with
the surcharge head taken at mid-depth, so over a step the conduit books
Ts*L*(dy1 + dy2)/2. It then gave each crowned end node 0.25*Ts*L of
surface for the node depth update; the comment's "(w+w)*L/4" is w*L/2,
so the nodes accounted for half the slot's growth. The credit also used
cached_length_ (after LENGTHENING_STEP) while the conduit books its
volume over tile_links_length_, the input length, as legacy dwflow.c:288
does.

Each crowned end now carries 0.5*Ts*L with the input length. Measured
against 02a43285 (routing continuity error, %):

  outletdividers DYNAMIC_SLOT EXPLICIT        0.967 -> 0.441 (EXTRAN 0.053)
  outletdividers DYNAMIC_SLOT SEMI_IMPLICIT   0.451 -> 1.735
  3-pipe chain started full, DYNAMIC_SLOT    -0.013 -> -0.002

The force mains barely move on their own because the MIN_SURFAREA floor
is larger than either credit there (the next commit). The SEMI_IMPLICIT
outletdividers run gets worse: the lengthened node surface areas (S6-14,
both engines) are still unmatched, and the half credit had offset part
of that. EXTRAN and SLOT runs are byte-identical; legacy has no
DYNAMIC_SLOT.

Found by Robert (Bob) Dickinson in his Lean 4 assessment of OpenSWMM
6.0.0-alpha.4, findings S6-12 and S6-13, and proved in Dps.lean
(dps_half_exact, dps_quarter_half, subcritical_end_area, dps_length_gap);
the change is his dps_halfwidth_truelength patch.
Reference: https://github.com/SWMMBobSWMM6/Swmm6-lean
```

### d1041bd73 (Caleb Buahin, committed 2026-12-15)

```text
Stop at start when a SAVE HOTSTART file cannot be written

Legacy opens every SAVE HOTSTART file in swmm_start (hotstart_open) and
stops with ERROR 331 when it cannot. The 6.0 engine writes the file at its
save time or at the end of the run, so a destination that could not be
written ran every step and then lost the report: on a deck that names
D:\Projects\...\end_state.hsf the run completed, end() returned
CFFI_ERR_HOTSTART, report() refused, and the .rpt held only the options,
the save error and "[Report interrupted]"; the CLI exited 12.

start() now tests each SAVE HOTSTART row before routing: the existing
may_write_hotstart() check (an existing file that is not a hot start file
is refused), then an append-mode open that creates nothing it does not
remove. A failure is ERROR 331 with "(SAVE HOTSTART)", the same form USE
HOTSTART already reports, and close() writes it to the report.

Tests: HotstartSaveFailures.UnwritableSaveStopsTheRunAtStart (end-of-run
and dated rows stop in swmm_engine_start with ERROR 331 in the message
and the .rpt) and StartTestLeavesNoFileBehind (a dated row the run never
reaches is still not written). The four existing tests and the 50 in
test_engine_hotstart pass unchanged.

Found by Robert (Bob) Dickinson in his Lean 4 assessment of OpenSWMM
6.0.0-alpha.4, finding S6-9: eleven decks in his 1729-model corpus name
interface files on another computer.
Reference: https://github.com/SWMMBobSWMM6/Swmm6-lean
```

### 039359b2a (Caleb Buahin, committed 2026-12-15)

```text
Cap each outlet at what its node still holds, after the outlets before it

The node outflow limiter capped each link on its own. At a storage unit,
or under a Type 1 pump curve, every outlet could take the node's inflow
plus its stored volume; at a dynamic wave junction, the pump that would
run the well dry took the node's whole inflow. Two pumps on a dry wet
well pumped out twice what came in (-100 % routing continuity), three
pumps three times, and the split depended on pump order (SWMM5 Lean
finding 6). Kinematic wave and steady flow did the same at a storage
unit with several outlets.

node_getMaxOutflow (and node::getMaxOutflow) now take the flow already
leaving the node and cap at inflow - drawn + oldVolume/dt. Under dynamic
wave the node's outflow already holds its losses, its conduits and the
links processed before the pump. Under kinematic wave and steady flow it
holds the losses and the links routed before this one, and a storage
unit's trial outflow sum adds the outlets it has already counted. A
dynamic wave junction pump that would run the well dry gets what is
left. Both engines carry the change for report parity. This departs
from EPA SWMM 5.2.4, which keeps the per-link cap.

Refs #271.
```

### 598b907fc (Caleb Buahin, committed 2026-12-15)

```text
Open the continuity ledger with the volume the first dynamic-wave step books

Both engines booked a conduit's initial volume at the area of its mean
end depth (legacy flowrout.c initLinks, Conduit.a1 = A(newDepth); the
6.0 cold start), or at the normal depth of a user-assigned initial flow,
while the dynamic wave books (A(y1) + A(y2)) / 2 from the node heads from
its first step on (dwflow.c, DynamicWave.cpp). A channel whose ends start
at different depths in a section whose area is not linear in depth, or a
full pipe given an InitFlow, then opened the ledger with a volume no step
ever held, and the difference was printed as a continuity error.

extran3-noinflow (#258): channel 1030 is a 4500 ft triangle from 6 ft to
the outfall's 0 ft; the opening booked A(3 ft) = 27 ft2 against the
step's (108 + 0) / 2 = 54 ft2. Initial Stored Volume 13.476 -> 16.254
acre-feet, continuity error -23.194 -> -2.140 % (both engines; the rest
is the NORMAL outfall's boundary depth rising from 0.77 to 1.50 ft over
the first 5 s). The ten-pipe InitFlow deck (#256): -50.854 -> 0.000 %
under EXTRAN, and the printed Initial Stored Volume no longer depends on
whether the pipes carry a q0.

Legacy: initConduitVolume() in flowrout.c, called from initLinks for the
dynamic wave only, books per conduit y_k = max(depth_k - offset_k,
FUDGE), capped at yFull unless SLOT, a_k = dwflow_getStoredArea
(slot-inclusive above the crown), the chamber rule of
chamberVolumeArea() at a storage end below FUDGE, and
0.5 (a1 + a2) * link_getLength * barrels. 6.0: DWSolver::seedOpeningVolumes
replaces seedSurchargedStart and books the same quantity through a free
function, dynwave::openingVolume, keeping the SLOT and DYNAMIC_SLOT
mid-point seeds of #249 and #250 and using the dynamic slot's accumulated
area at a surcharged end. The seed reads a stage outfall's depth as the
first step does (setAllOutfallDepths, restored afterwards), a hot start
that edits a conduit's depth and leaves its volume to initialization
derives it by the same rule (HotStartManager), and nothing is seeded
under IGNORE_ROUTING, where legacy never opens routing and its conduits
keep a volume of 0.

The hydraulic state is untouched: the 31-deck bit-identity corpus and
the 97 2D decks are byte-identical on the 6.0 engine against the #294
commit, the legacy corpus is byte-identical against 35ec8992, and the 12
issue decks (extran3-noinflow, circular-outfall, the InitFlow decks under
EXTRAN and SLOT) produce byte-identical .out files on both engines. Only
the printed Initial Stored Volume and Continuity Error rows move. EPA
SWMM 5.2.4 keeps its numbers; this is a documented non-parity of the
ledger, like e686a129.

Tests (test_slot_variable_step_surcharged.cpp, both engines side by
side): InitFlowLeavesTheOpeningVolumeAlone (EXTRAN and SLOT, q0 0 vs
0.02, same Initial Stored Volume row, |continuity| < 0.01 %) and
UnequalEndDepthsOpenTheLedgerAtTheMeanOfTheEndAreas (the triangle:
5.579 acre-feet = (108 + 0) / 2 ft2 * 4500 ft, 2.789 before; |continuity|
< 2 %, measured 1.176 % on both engines).
HotStartInspection.ConsistentEditsDeriveHeadAndVolumeAtRestart checks
the restarted conduit against the rule with its own node state (J2 keeps
the dry file's depth, the reference's initialization seeded it from C1's
initial flow). The backwatered-pipe variant of
LidNodes.RichardsRoutedBackwaterSupplySeepageAndQualityConserve is held
at a 0.05 ft3 tolerance: its 0.1 ft pipe opens half full (port end dry)
and is full after the first step, and the Richards node drops the 0.039
ft3 fill it cannot pay from an empty port (issue #295); the stock seed
hid that by opening the pipe full from the node's stack depth.

Refs #256, #258.
```

### bd3be254a (Caleb Buahin, committed 2026-12-14)

```text
Fade a surcharged virtual junction's capacitance under SEMI_IMPLICIT, as a real junction's

Under NODE_CONTINUITY SEMI_IMPLICIT with SURCHARGE_METHOD EXTRAN or TPA, a
real junction above its crown fades its surface area by
phi = exp(-15 (y - yCrown) / yCrown) and blends to the instantaneous
balance (ab848c45). The virtual-junction branch kept phi = 1, so a
surcharged virtual junction kept its whole surface area. A virtual
junction books no volume, so no ledger held the water that area moved.
On a surcharged 3-pipe chain under a high outfall, making J2 and J3
virtual moved routing continuity from -0.113 % to +0.637 %.

The virtual-junction branch now takes the same fade. Virtual junctions
are 6.0 only, so the legacy engine is unchanged.

Routing continuity error (%), 35ec8992 -> this commit:

  VJ chain, outfall 101.0, BASIC or FULL momentum   0.637 -> -0.011
    (the same chain with real junctions: -0.113)
  VJ chain, outfall 101.0, TPA                     -0.008 ->  0.003
  VJ chain, free outfall                           -0.059 -> -0.083
    (real junctions: -0.078)

Byte-identical .out: the real-junction decks (EXTRAN, TPA, free
outfall), and the VJ chain under EXPLICIT, under SLOT and without
surcharge. Peaks move by at most 0.03 m.

Unit tests: routing, semi_implicit_continuity, tpa_continuity,
massbalance, junction_storage, fv_closure and si_structure_laws pass.
inlets passes 47 of 48: VirtualJunction.ValidationRuleCodes (vj_err_2d
expects ERROR 617) fails identically on 35ec8992 in a build with
OPENSWMM_BUILD_2D=OFF.

Found by Robert (Bob) Dickinson in his Lean 4 assessment of OpenSWMM
6.0.0-alpha.4, finding S6-7, which shows the virtual-junction branch is
the real-node update with phi = 1.
Reference: https://github.com/SWMMBobSWMM6/Swmm6-lean

Refs #268.
```

