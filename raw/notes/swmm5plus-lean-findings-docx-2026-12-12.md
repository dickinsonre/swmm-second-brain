*CIMM-ORG/SWMM5plus-1, commit afd44de (2024-11-25). Lean 4.24.0, core library only.*

Last updated 2026-12-12. This file is rebuilt after every stage, and new findings are added at the end.

# Where things stand

206 machine-checked theorems after 10 stages. No sorry, no native_decide. Only the standard axioms (propext, Classical.choice, Quot.sound). 22 code findings, 20 of them reproduced with gfortran (copied lines or full runs), and 9 observations.

| **Stage** | **Date**   | **Theorems** | **Scope and result**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1         | 2026-12-09 | 61           | Face interpolation and its weight limiter, RK2 continuity, the semi-implicit friction solve, the Preissmann slot. Findings 1 and 2.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 2         | 2026-12-09 | 85           | Face flowrate limiter (no negative volume), junction head step and conservation fix, zero-volume clamp, whole-step budget (globalDiff = 0). Observation O1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 3         | 2026-12-09 | 118          | Weir and orifice dQ/dH signs (discharging the junction head-step assumption for monotone laws), junction drying fix, V-shape filters. Findings 3 to 7.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 4         | 2026-12-09 | 128          | Pumps and outlets (closing the junction-sign question), hydraulic jumps, small/zero-depth face routines, cross-section table lookup. Findings 8 and 9; observations O3 and O4.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5         | 2026-12-10 | 136          | SWMM5+ built with gfortran (single-image coarrays) and run on its own test models with a probe build that logs the quantities each finding concerns; culverts, roadway weirs, control-rule set-up. Findings 3, 4 and 5 confirmed in full runs. New findings 10 and 11.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 6         | 2026-12-11 | 162          | Cross-section geometry: geometry_lowlevel.f90 and the shape files. Open channels (rectangular, trapezoidal, triangular, parabolic, above-full extension) and the composite closed shapes (rectangular-triangular, modified basket, rectangular-round, filled circular). Table-based shapes reuse the stage 4 lookup results. Open-channel formulas and the rectangular-triangular and modified-basket joins are consistent. New findings 12 (rect-round top width), 13 (filled-circular sediment perimeter, start-up crash above the midpoint) and 14 (filled-circular top width). All three seen in gfortran runs.                                                                                                                                                        |
| 7         | 2026-12-11 | 184          | Boundary conditions (boundary_conditions.f90 and the api.c flow-BC routine) and the time-step control in timeloop.f90 (tl_DT_standard, the dt limiters, tl_roundoff_DT). Runs: two stage-series outfalls with backflow, an hourly dry-weather pattern, a re-fetched inflow table, and builds with -fcheck=bounds and -finit-real=snan. The CFL controller never sets a step whose CFL (at fixed velocities) exceeds CFL_hi, and rounding only shortens the step. New findings 15 to 20, all but 20 seen in gfortran runs: a re-fetched inflow table with a pattern crashes the run (15), head BCs read the flow table (16), the BC-inflow dt limiter mixes array shapes (17), the head-inflow limiter exits early (18), dry-weather patterns (19), and settings keys (20). |
| 8         | 2026-12-12 | 193          | Storage units (storage_geometry.f90: functional, tabular and implied storage) and irregular channels (irregular_channel.f90, the transect lookups used every step). Functional storage inverts its volume correctly for exponents 0 and 1 when the coefficient is positive; tabular storage uses EPA's trapezoid integral for volume but a linear inverse (a table-resolution difference, at most (A2 - A1)\*dDepth/8). Two new findings, both seen in runs: a constant-area functional storage written with exponent 1 reports itself full (21), and irregular channels take the hydraulic radius from the top-width table and set the overfull top width to a depth (22).                                                                                                |
| 9         | 2026-12-12 | 200          | Air entrapment (air_entrapment.f90: pocket pressure, vent flow, air density) and the initial conditions (initial head interpolation along links, the depth-volume consistency pass, irregular-section start-up, implied-storage plan area). No new code findings. The air-pocket pressure step moves the head the right way and is first-order consistent with the polytropic law; the vent flow switches to choked flow at the kappa = 1.4 ratio although the default exponent is 1.2 (an observation, under 0.4%). Initial heads stay between the end-node heads, and the depth-volume correction is exact in one step for constant width.                                                                                                                               |
| 10        | 2026-12-12 | 206          | Culvert inlet control (culvert_elements.f90) and pump switching (pump_elements.f90): the parts that are written, since neither element can run to the end in this commit (finding 9). No new findings. The submerged and form-2 inlet-control formulas invert the FHWA relations, the submergence head 16c + Y + s\*S is the FHWA Ku\*Q/(A\*sqrt(D)) = 4 boundary, the transition blend meets both ends and stays between them, and the 57-row coefficient table matches EPA SWMM 5.1.13's culvert.c exactly. The pump ramp-up never raises flow above the curve value.                                                                                                                                                                                                    |

# Findings at a glance

| **\#** | **Severity**                   | **Finding**                                                                                                                                           | **Where**                                                                                                                                                                    |
|--------|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | Low                            | Default dynamic slot computes its width as 0/0 = NaN when the slot volume does not change                                                             | preissmann_slot.f90 605-607                                                                                                                                                  |
| 2      | Low                            | Dry-element weight block writes w_dQ twice, never w_dH; its geometry and head lines are dead                                                          | update.f90 607-626                                                                                                                                                           |
| 3      | High                           | A partly open weir's crest climbs on every call until the weir shuts \[confirmed in a full run\]                                                      | weir_elements.f90 345, 356                                                                                                                                                   |
| 4      | High                           | Bottom orifices read an uninitialised variable for their critical depth \[confirmed in a full run\]                                                   | orifice_elements.f90 643, 668                                                                                                                                                |
| 5      | High                           | Junction drying fix: wrong scaling fraction, wrong-sign Qnet bookkeeping, stale SAVEd flag \[confirmed in a full run\]                                | junction_lowlevel.f90 1897, 1910, 1924-1941, 1949-1953                                                                                                                       |
| 6      | Medium                         | Side-flow weir with a flap gate drops the crest-length exponent                                                                                       | weir_elements.f90 608-615                                                                                                                                                    |
| 7      | Low to Medium                  | Two flow laws are not monotone, so finite-difference dQ/dH can have the wrong sign                                                                    | weir_elements.f90 (contracted crest length); orifice_elements.f90 orifice_flow / orifice_submergence_correction                                                              |
| 8      | Medium                         | Irregular-transect lookup reads one entry past the table when the section is full                                                                     | xsect_tables.f90 252-332 (xsect_table_lookup_array)                                                                                                                          |
| 9      | Low (behind the authors' stop) | Pumps and culverts stop the run; the type 3 pump derivative mixes depth and lift                                                                      | pump_elements.f90 264, 392, 486, 538; 438-475                                                                                                                                |
| 10     | High                           | The last control rule's action is stored one link too far \[confirmed in a full run\]                                                                 | special_elements/control_hydraulics.f90 699-715; interface/interface.f90 789-793                                                                                             |
| 11     | Medium                         | Roadway weir reads its coefficient tables with the wrong variables, and keeps its last flow when the road is dry                                      | special_elements/roadway_weir_elements.f90 83-180                                                                                                                            |
| 12     | Medium                         | Rectangular-round conduit: the top width in the rounded bottom uses the arc's depth as its radius                                                     | geometry/rectangular_round_conduit.f90 116-144 (rect_round_topwidth_from_depth) and geometry/geometry_lowlevel.f90 1363-1390 (llgeo_rect_round_topwidth_from_depth_singular) |
| 13     | High                           | Filled circular conduit: the sediment perimeter is scaled by the flow section's hydraulic radius, and conduits filled above the midpoint cannot start | initialization/ic_lowlevel.f90 5175-5205 (filled circular block); fullHydRadius =\> er_FullHydRadius, set at 4993 from the link                                              |
| 14     | Medium                         | Filled circular conduit: above the midpoint the top width is scaled by the sediment's top width instead of the diameter                               | initialization/ic_lowlevel.f90 5225-5231; geometry/filled_circular_conduit.f90 107-143; geometry/geometry_lowlevel.f90 llgeo_filled_circular_topwidth_from_depth_singular    |
| 15     | High                           | Re-fetching an inflow table passes an uninitialised time to the pattern clock, and the run stops                                                      | timeloop/boundary_conditions.f90 338-411 (bc_fetch_flow); interface.f90 2790-2878 (interface_get_next_inflow_time)                                                           |
| 16     | Medium                         | Head boundary interpolation tests the time in the flow table                                                                                          | timeloop/boundary_conditions.f90 690-697 (bc_interpolate_timeseries)                                                                                                         |
| 17     | Medium                         | The inflow-BC time-step limiter mixes per-BC arrays with the whole element depth column                                                               | timeloop/timeloop.f90 1474-1603 (tl_limit_BCinflow_dt)                                                                                                                       |
| 18     | Low                            | The head-BC inflow limiter stops at the first outfall that drains                                                                                     | timeloop/timeloop.f90 1625-1640 (tl_limit_BChead_inflow_dt)                                                                                                                  |
| 19     | Medium                         | Dry-weather patterns: the first pattern in the file is ignored, and weekends multiply the hourly and weekend factors                                  | interface/api.c 398-438 (api_get_flowBC); interface/interface.f90 2708-2745 (interface_get_BC_resolution)                                                                    |
| 20     | Low                            | Settings file: CFL_inflow_max is stored into CFL_lo, and the template's CFL keys are never read                                                       | definitions/define_settings.f90 2550-2553; definitions/settings_full_template.json 252-262                                                                                   |
| 21     | Medium                         | Functional storage with a zero coefficient and exponent 1 reports itself full                                                                         | geometry/storage_geometry.f90 67-80 (storage_functional_depth_from_volume)                                                                                                   |
| 22     | High                           | Irregular channels take the hydraulic radius from the top-width table, and above full set the top width to a depth                                    | geometry/irregular_channel.f90 151-226 (irregular_perimeter_and_hydradius_from_depth) and 90-146 (irregular_topwidth_from_depth)                                             |

# What is proved sound

- A face value always lies between its two element values. The weight limiter keeps every face denominator at least 2 x Minimum, for any element state.

- Subcritical weights are the characteristic crossing times (L/2)/(c-v) and (L/2)/(c+v). Supercritical flow is upwinded.

- Interior faces cancel for any network, junctions included. A closed network has zero net flow. crk2 = \[0.5, 1.0\] is the second-order midpoint rule.

- Every friction coefficient is \>= 0, so implicit friction never reverses flow, at any time step. The explicit form reverses once crk\*dt\*gamma \> 1.

- A minor loss K split as K/N per element gives exactly K v\|v\|/(2g) over the link.

- A static slot width g\*Afull/c^2 carries waves at exactly c, and the slot volume round-trips.

- LocalVolumeFactor \<= 1/2 guarantees no negative volume when both faces are limited, and any value above 1/2 can fail. The default 0.49 passes.

- The junction head step solves its linear balance exactly. With damping derivatives it moves the way Qnet says, by at most Qnet\*dt/A.

- The junction conservation fix makes the residual exactly zero.

- The whole-step budget closes exactly: SWMM5+'s own globalDiff = 0. crk(2) = 1 is what lets conduit and junction elements share a face flux.

- Weir flow is monotone in both heads for any monotone crest law and any Villemonte-type factor, so the weir branch derivatives have the damping sign.

- The flowrate V-filter multiplies the spike by (1 - Coef), so the default Coef = 1 removes it.

- Outlets give the junction dQ/dH = 0. So conduits, overflow, monotone weirs and outlets all satisfy the head-step sign condition. Pumps cannot run in this commit (finding 9).

- The hydraulic-jump tests are exact mirrors of each other, no face is marked both ways, and jump_enforce never touches the face flowrate.

- The small/zero-depth face flux routines run only at initialisation, never in the time loop. Their zero-depth clamp gives a dry element no outflow.

- Table lookup is monotone within a cell wherever the table is non-decreasing (linear part).

- Junction derivative signs (stage 5): culverts never reach the junction solver (they stop the run). The roadway weir's coded law has increasing coefficient tables, so it rises with upstream head when wet. At the dry/wet switch, though, the stale flow of finding 11 makes its finite difference meaningless. That check is by reading the tables, not proved in Lean.

- Geometry (stage 6): for the rectangular, trapezoidal, triangular and parabolic channels, depth-from-volume undoes area-from-depth for every depth \>= 0 (trapezoid and parabola through their square and 2/3-power roots), and the top width is the rate at which area grows: exactly for the straight-sided shapes, A(y2) - A(y1) = 1/2(T1 + T2)(y2 - y1), and between T(y1) and T(y2) for the parabola. Side lengths are y\*sqrt(1+s^2). Above full the channel continues as vertical walls of width Bmax, with matching volume and perimeter. The rectangular-triangular shape's area and top width meet at the join, and the modified basket's arch chord equals its width at the join.

- Time step (stage 7): with CFL proportional to dt, tl_DT_standard never returns a step whose CFL exceeds CFL_hi, in any branch. With the default settings the decrease factor never binds (the step goes straight to the target CFL) and every increase is exactly x1.2. tl_roundoff_DT only rounds down and keeps more than 4/5 of any step above 0.1 s. Visiting every head BC in the head-inflow limiter can only shorten the step compared with the early exit.

- Storage (stage 8): the functional-storage depth formulas for exponent 0 and for exponent 1 with a positive coefficient are exact inverses of the volume integral. For tabular storage the linear depth-volume chord lies above the trapezoid-integral volume by s\*t\*(dDepth - t)/2, at most (A2 - A1)\*dDepth/8 per table interval.

- Air and initial conditions (stage 9): the air-pocket theta step raises the pocket head when it is compressed or gains air and lowers it (staying positive) when it expands, and differs from 1 + (dt/2)(beta - alpha) only at second order. Linearly interpolated initial heads lie between the two end-node heads. The initial depth-volume correction V \<- V - (d(V) - d0)\*T\*L reaches d0 in one step for a constant-width section.

- Culverts and pumps (stage 10): the submerged and unsubmerged-form-2 inlet-control flows invert the FHWA relations; the submergence head H1s = D\*(16c + Y + s\*S) is where the submerged form gives Ku\*Q/(A\*sqrt(D)) = 4; the transition blend equals the unsubmerged flow at H1u and the submerged flow at H1s and lies between them. The pump ramp-up factor keeps flow between 0 and the curve value. A script (engine-run/checks/check_culvert_table.py) confirms the 57-row culvert coefficient table matches EPA SWMM 5.1.13.

# Findings in detail

## 1. Default dynamic slot computes its width as 0/0 = NaN when the slot volume does not change

**Severity:** Low (found in stage 1)

**Where:** preissmann_slot.f90 605-607

**The code as written:**

> dSlotDepth(thisP) = (dSlotArea(thisP) \* (PCelerity(thisP) \*\* twoI)) / (grav \* (fullArea(thisP)))
>
> SlotWidth(thisP) = dSlotArea(thisP) / dSlotDepth(thisP)

**Lean:** dynamic_width_eq_static: whenever dSlotArea is nonzero this equals g\*Afull/c^2. dynamic_width_zero_denominator: the denominator is zero exactly when dSlotArea = 0.

**Engine check:** gfortran on the copied lines: dSlotArea = 1e-6 gives 0.03424 (= g\*Af/c^2); dSlotArea = 0 gives NaN.

**Impact:** In this commit only the output writer reads this width, so a SlotWidth output column shows NaN for steadily surcharged pipes. The V-shaped head routine that reuses the quotient is off by default.

**Fix:** SlotWidth = (grav \* fullArea) / (PCelerity \*\* twoI).

## 2. Dry-element weight block writes w_dQ twice, never w_dH; its geometry and head lines are dead

**Severity:** Low (found in stage 1)

**Where:** update.f90 607-626

**The code as written:**

> w_uH(thisP) = setting%Limiter%InterpWeight%Maximum
>
> w_dQ(thisP) = setting%Limiter%InterpWeight%Maximum
>
> ...
>
> w_uH(thisP) = onehalfR \* length(thisP)
>
> w_dH(thisP) = onehalfR \* length(thisP)

**Lean:** dry_block_only_Q_matters, dry_block_skips_dH, dry_head_weights: a dry conduit element always ends with head weights L/2.

**Engine check:** Probe: after the block w_uH, w_dH = 1e8, -1 (untouched sentinel); at the end 5, 5.

**Impact:** Dry junction branches keep head weight Maximum (update.f90 303-311); dry conduit elements do not. The intent cannot be read from the code: a question for the authors.

**Fix:** Decide the intent; at minimum change the second w_dQ to w_dH or delete the dead lines.

## 3. A partly open weir's crest climbs on every call until the weir shuts \[confirmed in a full run\]

**Severity:** High (found in stage 3)

**Where:** weir_elements.f90 345, 356

**The code as written:**

> Zcrest =\> elemSR(eIdx,esr_Weir_Zcrest)
>
> ...
>
> Zcrest = Zcrest + (oneR - CurrentSetting) \* EffectiveFullDepth

**Lean:** crestAfter_closed: after n calls the crest is zc0 + n(1-s)sD. crest_reaches_crown: it passes the crown once n\*s\*(1-s) \>= 1, i.e. two time steps at s = 0.5. crest_first_call_differs: even one call is wrong versus EPA SWMM's (1-s)D.

**Engine check:** Probe, crest 10.0 m, depth 1 m, setting 0.5, head 10.9 m: the crest goes 10.25, 10.50, 10.75, 11.00 and the effective head goes 0.65, 0.40, 0.15, 0. EPA SWMM 5.2.4 (link.c 2255, local hcrest): 10.50 every call. FULL RUN (stage 5): extran4 test model with one control rule, THEN WEIR 90010 SETTING = 0.5, probe build. The stored crest goes 114.90 m (setting 1) then 115.65, 116.40, 117.15, 117.90, 118.65 ... m, rising 0.75 m (= (1-0.5) x 1.5 m) on every call. It passes the 117.90 m crown on the fourth call and is near 156 m by the 60th. Trace: engine-run/traces/f3_weir_half_open_trace.txt.

**Impact:** Any model with control rules that set a weir below 1. The weir closes itself within a few steps.

**Fix:** Use a local effective crest: Zcrest + (1 - s)\*FullDepth.

## 4. Bottom orifices read an uninitialised variable for their critical depth \[confirmed in a full run\]

**Severity:** High (found in stage 3)

**Where:** orifice_elements.f90 643, 668

**The code as written:**

> real(8) :: AoverL
>
> ...
>
> CriticalDepth = DischargeCoeff / SharpCrestedWeirCoeff \* AoverL

**Lean:** None: a fact about the code, not the numbers.

**Engine check:** gfortran -Wall -O2: 'aoverl' is used uninitialized. AoverL is only assigned in a different subroutine (orifice_effective_full_area, 591-616), as a local there. FULL RUN (stage 5): extran3_bottom_orifice.inp from the SWMM5+ test set, probe build. Every call reports AoverL = 4.685e-310 (a leftover subnormal from the stack), so CriticalDepth = 9.6e-310 m and the orifice never enters its weir regime. A plain build of the same source ran the same model with a 0.86 s step against the probe build's 0.065 s in the first minutes, consistent with the result depending on what happens to be in that stack slot. Trace: engine-run/traces/f4_f5_extran3_bottom_orifice_trace.txt.

**Impact:** Every bottom orifice takes its weir-to-orifice switch point from an undefined value. If it happens to be 0 the weir regime never occurs. The result depends on compiler and optimisation.

**Fix:** Store AoverL (or the critical height, as EPA SWMM stores hCrit) when the geometry is set, and read it here.

## 5. Junction drying fix: wrong scaling fraction, wrong-sign Qnet bookkeeping, stale SAVEd flag \[confirmed in a full run\]

**Severity:** High (found in stage 3)

**Where:** junction_lowlevel.f90 1897, 1910, 1924-1941, 1949-1953

**The code as written:**

> logical :: isLateraOutflow = .false.
>
> Vdelta = elemR(JMidx,er_Volume_N0) + Qnet\*dt - tenR\*Vzero
>
> Qproportion = Vdelta / (Qout \* dt)
>
> Qnet = Qnet - elemR(JMidx+kk,er_Flowrate)
>
> elemR(JMidx+kk,er_Flowrate) = elemR(JMidx+kk,er_Flowrate) \* Qproportion
>
> Qnet = Qnet + elemR(JMidx+kk,er_Flowrate)

**Lean:** drying_code_result: the coded fraction leaves A - 2B, where A is the outflow volume and B the shortfall. drying_correct_fraction: 1 - Vdelta/(Qout\*dt) hits the target exactly. drying_negative_example: the junction ends at -1 m3. drying_qnet_bookkeeping: Qnet is low by 2(1-p)Q per downstream branch. drying_flag_sticks: once set, the flag stays set.

**Engine check:** Probe, 1 m3 stored, 3 m3/s out: Qproportion 0.667, junction ends at -1.0 m3, Qnet returned -4 against a true -2. FULL RUN (stage 5): the same extran3 bottom-orifice model triggers the drying fix at junction 130, 60+ times. First call: V0 = 1.155e-4 m3, Vdelta = -4.941e-4, Qout = -6.096e-4 m3/s, coded Qproportion = 0.811 (correct value 0.189). The returned Qnet (-7.25e-4) is lower than the true net flow, and every logged call projects a negative volume (-6.1e-4 to -5.9e-2 m3).

**Impact:** Negative junction volumes, later booked as artificial inflow (water invented). The head step gets a wrong Qnet. After the first lateral outflow anywhere, later drying fixes also scale lateral inflows.

**Fix:** Qproportion = 1 - Vdelta/(Qout\*dt). Update Qnet with branchsign\*Q. Reset isLateraOutflow at entry (or drop the initialiser).

## 6. Side-flow weir with a flap gate drops the crest-length exponent

**Severity:** Medium (found in stage 3)

**Where:** weir_elements.f90 608-615

**The code as written:**

> Flowrate = real(FlowDirection,8) \* (CrestLength \*\* &
>
> WeirCrestExponent) \* CoeffRectangular \* (EffectiveHeadDelta \*\* WeirExponent)
>
> ...
>
> Flowrate = real(FlowDirection,8) \* CrestLength \* CoeffRectangular \* (EffectiveHeadDelta \*\* WeirExponent)

**Lean:** None needed: a single-line transcription difference.

**Engine check:** Probe, 4 m crest: the flap-gate branch gives 1.266 times the no-gate flow (= 4^0.17) before the head loss is applied.

**Impact:** Every side-flow weir with a flap gate, forward flow.

**Fix:** Keep CrestLength \*\* WeirCrestExponent in the flap-gate recompute.

## 7. Two flow laws are not monotone, so finite-difference dQ/dH can have the wrong sign

**Severity:** Low to Medium (found in stage 3)

**Where:** weir_elements.f90 (contracted crest length); orifice_elements.f90 orifice_flow / orifice_submergence_correction

**The code as written:**

> CrestLength = max(zeroR, RectangularBreadth - WeirContractionFactor \* real(EndContractions,8) \* EffectiveHeadDelta)
>
> ...
>
> Flowrate = Flowrate \* ((oneR - (ratio \*\* WeirExponent)) \*\* VillemonteExponent)

**Lean:** contracted_weir_not_monotone: L = 1 m, two contractions, 4 m head, kernel-checked. side_orifice_jump_down: with tailwater at 98% of the opening the flow drops crossing the crown, kernel-checked as an exact rational inequality.

**Engine check:** Probe: contracted weir dQ/dH is +1.84 at 1 m and -1.85 at 4 m. Side orifice: 0.809 just below the crown, 0.625 just above (-23%). Side orifice threshold (probe6): the flow drops across the crown once tailwater is above about 84% of the opening (-2% at 0.86, -14% at 0.95, -23% at 0.98).

**Impact:** Both formulas are inherited from EPA SWMM. SWMM5 uses an analytic derivative per piece; SWMM5+'s 0.01 m finite difference crosses the defect and hands the junction solver a wrong-signed derivative. The contracted case needs a weir opening taller than about 3x its crest. The orifice case is plausible in surcharged systems.

**Fix:** Clamp the finite-difference branch derivatives to the damping sign. Longer term, make the orifice transition continuous.

## 8. Irregular-transect lookup reads one entry past the table when the section is full

**Severity:** Medium (found in stage 4)

**Where:** xsect_tables.f90 252-332 (xsect_table_lookup_array)

**The code as written:**

> position(thisP) = int(normalizedInput(thisP) / delta) +oneI
>
> where (position(thisP) .LT. oneI)
>
> position(thisP) = oneI
>
> normalizedInput(thisP) = zeroR
>
> elsewhere (position(thisP) .GT. nItems)
>
> position(thisP) = nItems-1
>
> normalizedInput(thisP) = oneR
>
> endwhere
>
> ...table(tidx(kk),position(kk) + oneI)...

**Lean:** position_at_full and position_window: for every normalised input from exactly 1 up to 1 + delta, the position is nItems. That passes the .GT. clamp, so the interpolation indexes nItems + 1. ge_clamp_safe: the .GE. clamp used by the other two lookup versions keeps every index in range.

**Engine check:** Probe5 with gfortran -fcheck=bounds: x = 0.999 reads entry 51; x = 1.0 stops with 'Index 52 of dimension 2 of array table above upper bound of 51'. Without bounds checking it silently reads neighbouring memory.

**Impact:** Irregular (transect) channels at or slightly above full: volume = full volume for the depth lookup, or depth = full depth for the width and hydraulic-radius lookups. At exactly full the stray value is multiplied by about zero; inside the window it is not.

**Fix:** Use elsewhere (position(thisP) .GE. nItems), as xsect_table_lookup and xsect_table_lookup_singular do.

## 9. Pumps and culverts stop the run; the type 3 pump derivative mixes depth and lift

**Severity:** Low (behind the authors' stop) (found in stage 4)

**Where:** pump_elements.f90 264, 392, 486, 538; 438-475

**The code as written:**

> Head = max((dnHead - upHead), zeroR)
>
> ...
>
> call util_curve_lookup_singular( &
>
> CurveID, er_Head, er_Flowrate, curve_pump_Xvar, curve_pump_flowrate,1)
>
> ...
>
> tempDepth = Depth + dH
>
> call util_curve_lookup_singular( &
>
> CurveID, er_Temp02, er_Temp01, curve_pump_Xvar, curve_pump_flowrate,1)
>
> dQdH_upstream = (tempFlowrate - Flowrate) / dH
>
> ...
>
> stop 9873444

**Lean:** None: a reading of the code.

**Engine check:** Not run. Every pump type ends in an uncommented stop after a message such as 'NEED DqDh downstream' or 'DQDH appears wrong here'. The authors know pumps are unfinished.

**Impact:** Any model with a pump that switches on halts. When the stops are removed, the type 3 derivative compares the curve at lift (er_Head) with the curve at upstream depth + 0.001 (er_Temp02 = tempDepth), which are different variables. It is also the wrong sign convention: more upstream head means less lift. Culverts are in the same state: culvert_toplevel ends every inlet with print 'Need computation of downstream energy head out of culvert' and util_crashpoint(2209873).

**Fix:** Before removing the stops: perturb the lift, Head - dH, and look up the same column.

## 10. The last control rule's action is stored one link too far \[confirmed in a full run\]

**Severity:** High (found in stage 5)

**Where:** special_elements/control_hydraulics.f90 699-715; interface/interface.f90 789-793

**The code as written:**

> do while (success == 1)
>
> isThen = 1
>
> call interface_controls_get_action_data (location (kIdx), attribute(kIdx), &
>
> thisActionLevel, rr, success,isThen)
>
> if ((success) .and. (rr \< nRules-1)) kIdx = kIdx +1
>
> end do
>
> ...
>
> ! interface.f90
>
> if (location .ne. nullvalueI) location = location + 1

**Lean:** ControlRules.lean models the loop. last_rule_off_by_one: one rule acting on EPA link a is stored as a + 2. weir_case: the 10-link engine-check model stores 11. two_rules: only the last rule is off. last_rule_two_actions: the last rule's first action is lost and its second is off by one. fixed_interface: shifting only on success stores a + 1.

**Engine check:** FULL RUN: one rule on the weir (EPA link 9, SWMM5+ link 10) stops at start-up with 'action point 11' and 'CODE ERROR action point does not match link indexes' (engine-run/traces/f10_controls_startup_unfixed.log). With the shift applied only on success, the same model reports 'action point 10' and runs.

**Impact:** Any model with \[CONTROLS\]. If the shifted index is past the last link, start-up crashes. If it is a real link, the setting goes to the wrong link with no error. Several actions in the last rule overwrite each other.

**Fix:** In interface_controls_get_action_data shift only when success == 1, and in control_init_action_points store each action in its own slot (advance kIdx after every success; size the array for the final failed call).

## 11. Roadway weir reads its coefficient tables with the wrong variables, and keeps its last flow when the road is dry

**Severity:** Medium (found in stage 5)

**Where:** special_elements/roadway_weir_elements.f90 83-180

**The code as written:**

> if (HeadUp \> zeroR) then
>
> if (useVariableCoeff) cD = get_roadway_discharge_coeff &
>
> (HeadUp, HeadDn, RoadWidth, RoadSurf)
>
> Flowrate = real(FlowDirection,8) \* cD \* RectangularBreadth \* (HeadUp \*\* 1.5)
>
> end if
>
> ...
>
> hOverL = HeadUp / RoadWidth
>
> disCoeff = get_table_val(hOverL, Cd_LowPaved, N_Cd_LowPaved)
>
> ...
>
> dnHoverL = HeadDn / RoadWidth
>
> subFactor = get_table_val(dnHoverL, Sf_Paved, N_Sf_Paved)

**Lean:** Roadway.lean. submergence_ignored: EPA reads the submergence table at HeadDn/HeadUp, SWMM5+ at HeadDn/RoadWidth. Since the table starts at 0.8, SWMM5+ applies no submergence until the tailwater is 80% of the road width. A 10 m road with 0.50 m upstream and 0.49 m downstream gives factor 0.60 in EPA and 1.00 in SWMM5+, so the flow is 67% high. stale_flow_when_dry: with HeadUp \<= 0 the stored flowrate is returned unchanged. low_table_wrong_axis: the low-head table (x = head in ft, 0 to 4) is read at h/L \<= 0.15.

**Engine check:** FULL RUN of extran4_roadway.inp (probe build): calls with HeadUp \< 0 keep a non-zero flow (1.2e-7 m3/s, the last wet value). In this model the head recedes smoothly to the road, so the stale value is small. A model whose head crosses the road in one step would keep a larger flow. The model's tailwater never rises above the road, so the submergence error is not exercised here.

**Impact:** Roadway overtopping flows without submergence reduction (too high when the tailwater is high), a slightly low free-flow coefficient, and flow that does not stop when the water falls below the road.

**Fix:** Read the low table at HeadUp (in the table's units), the submergence table at HeadDn/HeadUp, and set Flowrate = 0 when HeadUp \<= 0, as roadway.c does.

## 12. Rectangular-round conduit: the top width in the rounded bottom uses the arc's depth as its radius

**Severity:** Medium (found in stage 6)

**Where:** geometry/rectangular_round_conduit.f90 116-144 (rect_round_topwidth_from_depth) and geometry/geometry_lowlevel.f90 1363-1390 (llgeo_rect_round_topwidth_from_depth_singular)

**The code as written:**

> yBot =\> elemSGR(:,esgr_Rectangular_Round_Ybot)
>
> rBot =\> elemSGR(:,esgr_Rectangular_Round_Ybot)
>
> ...
>
> elsewhere (depth(thisP) \<= yBot(thisP))
>
> !% --- bottom circular section
>
> topwidth(thisP) = twoR \* sqrt(depth(thisP) \* (twoR \* rBot(thisP) - depth(thisP)))

**Lean:** Geometry.lean. rect_round_topwidth_uses_ybot: the coded width is the chord of a circle of radius yBot. rect_round_topwidth_ok_iff_semicircle: at the top of the arc the coded width equals the conduit width only when the bottom is a semicircle (rBot = wMax/2). rect_round_example: 1.0 m wide, 0.625 m bottom radius (yBot = 0.25 m): at the top of the arc the code gives 0.5 m against 1.0 m; at mid-arc 0.43 m against 0.75 m.

**Engine check:** FULL RUN of rect_round.inp (two 100 m RECT_ROUND conduits, 1.5 m high, 1.0 m wide, 0.625 m bottom radius, 0.03 m3/s): in every call in the arc the coded top width is 0.59 to 0.63 of the true chord width, for example 0.407 m against 0.693 m at 0.105 m depth.

**Impact:** Top width feeds the hydraulic depth A/T (er_EllDepth) used for wave speed, the time step and the Froude number, and the face flow limiters. In the arc A/T is overstated by up to 1/0.63 (about 1.6), so the wave speed is about 25% high and the time step correspondingly short. Areas and volumes are not affected. Only RECT_ROUND conduits with a bottom that is not a semicircle.

**Fix:** Point rBot at esgr_Rectangular_Round_Rbot in both routines (one character pair each).

## 13. Filled circular conduit: the sediment perimeter is scaled by the flow section's hydraulic radius, and conduits filled above the midpoint cannot start

**Severity:** High (found in stage 6)

**Where:** initialization/ic_lowlevel.f90 5175-5205 (filled circular block); fullHydRadius =\> er_FullHydRadius, set at 4993 from the link

**The code as written:**

> bottomHydRadius &
>
> = llgeo_tabular_from_depth_singular &
>
> (mm, elemR(mm,er_SedimentDepth), fullHydRadius(mm), &
>
> setting%ZeroValue%Depth, zeroR, RCirc )
>
> ...
>
> elemSGR(mm,esgr_Filled_Circular_bottomPerimeter) &
>
> = elemSGR(mm,esgr_Filled_Circular_bottomArea) / bottomHydRadius

**Lean:** Geometry.lean. filled_sediment_perimeter: the coded flow perimeter equals the true one (P_total - P_sed + T_sed) if and only if the radius used equals D/4, the whole-pipe value RCirc is normalised by. filled_perimeter_negative_example: with the engine's values for a 1.0 m pipe and 0.8 m of sediment (link FullHydRadius 0.0719 m), the coded flow perimeter at zero water depth is negative (about -5.5 m) where the true value is 0.8 m.

**Engine check:** FULL RUNS of a 1.0 m FILLED_CIRCULAR model: with 0.3 m and 0.45 m of sediment it runs; with 0.55, 0.6 and 0.8 m it stops in IC_uniformtable_array (CODE ERROR in geometry processing for uniform table, relative error 0.017 to 0.019 against tolerance 0.001, crash point 698731). The engine shows FullHydRadius(link) = 0.197 m (0.3 m sediment), 0.131 m (0.6 m) and 0.072 m (0.8 m) where D/4 = 0.25 m. With the lookup normalised by D/4 all three models start and run every step (engine-run/port/FIXTEST.md).

**Impact:** Above the midpoint: the model cannot run. Below it: the sediment arc is overstated by 0.25/rFull, so the flow perimeter is too small and the hydraulic radius too large (at 0.3 m of sediment the perimeter at the sediment surface is about 0.61 m against 0.92 m), and the conveyance is too high. The full perimeter and full hydraulic radius stored for the element carry the same error.

**Fix:** Use elemSGR(mm,esgr_Filled_Circular_TotalPipeHydRadius) (D/4) in the bottomHydRadius lookup, as EPA's xsect.c does with rFull = 0.25 yFull before it revises the full values.

## 14. Filled circular conduit: above the midpoint the top width is scaled by the sediment's top width instead of the diameter

**Severity:** Medium (found in stage 6)

**Where:** initialization/ic_lowlevel.f90 5225-5231; geometry/filled_circular_conduit.f90 107-143; geometry/geometry_lowlevel.f90 llgeo_filled_circular_topwidth_from_depth_singular

**The code as written:**

> !% --- solid fill level is above the midpoint, then max breadth for flow is at top of solid fill
>
> elemR(thisp,er_DepthAtBreadthMax) = zeroR
>
> elemR(thisP,er_BreadthMax) = elemSGR(thisP,esgr_Filled_Circular_bottomTopwidth)
>
> ...
>
> call xsect_table_lookup &
>
> (topwidth, YoverYfull, TCirc, thisP)
>
> !% --- get the topwidth by multiplying the T/Tmax with max breadth
>
> topwidth(thisP) = max(topwidth(thisP) \* breadthMax(thisP), setting%ZeroValue%Topwidth)

**Lean:** Geometry.lean. filled_topwidth_scale: D^2 - Bsed^2 = (D - 2s)^2 with Bsed = 2\*sqrt(s(D - s)), so the sediment's top width is below the diameter for every sediment depth except D/2, and the coded top width is the true one times Bsed/D. filled_topwidth_example: 0.8 m of sediment in a 1.0 m pipe gives Bsed = 0.8 m.

**Engine check:** FULL RUN with 0.8 m of sediment, after the finding 13 fix so the model starts: the coded top width is 0.800 of the circle's at every traced depth (0.640 m against 0.800 m at the sediment surface). With 0.3 m of sediment (below the midpoint, BreadthMax = D) the two agree to 0.02%.

**Impact:** Hidden today behind finding 13. Once 13 is fixed, the top width is low by the factor Bsed/D, which feeds the hydraulic depth, wave speed and limiters as in finding 12. EPA keeps wMax at the full diameter (xsect.c FILLED_CIRCULAR).

**Fix:** Multiply by esgr_Filled_Circular_TotalPipeDiameter in both top-width routines, and keep er_BreadthMax for its other uses.

## 15. Re-fetching an inflow table passes an uninitialised time to the pattern clock, and the run stops

**Severity:** High (found in stage 7)

**Where:** timeloop/boundary_conditions.f90 338-411 (bc_fetch_flow); interface.f90 2790-2878 (interface_get_next_inflow_time)

**The code as written:**

> real(8) :: new_inflow_time
>
> ...
>
> if (bc_level == 0) then
>
> ...
>
> new_inflow_time = BC%flowTimeseries(bc_idx, 1, brts_time)
>
> else
>
> !% --- on subsequent fetches we set the last value as the new first value
>
> BC%flowTimeseries(bc_idx, 1, brts_time) = BC%flowTimeseries(bc_idx, NN, brts_time)
>
> BC%flowTimeseries(bc_idx, 1, brts_value) = BC%flowTimeseries(bc_idx, NN, brts_value)
>
> end if
>
> do ii = 2, NN
>
> new_inflow_time = interface_get_next_inflow_time(bc_idx, new_inflow_time, timeEndEpoch)

**Lean:** TimeStep.lean. refetch_negative_interval: the re-fetched table seen in the engine (10800, 3600, 7200, 10800 s) has a first interval of -7200 s, so min(smallestTimeInterval, dt) in tl_limit_DT is negative.

**Engine check:** FULL RUNS of dwf_free.inp (inflow node with an hourly dry-weather pattern; settings.json stores 4 BC time slots so the table is re-fetched every 3 hours). On re-fetch new_inflow_time holds 7.06e-313 (plain build) or NaN (-finit-real=snan), not the last stored time 10800 s. The next pattern time is taken from about 0 s, the table becomes 10800, 3600, 7200, 10800 s, the smallest BC interval is -7200 s, and the run stops at 10800.5 s with 'EXITING ON TIME STEP ERROR -- PROBABLY BLOWING UP DUE TO EXCESSIVE HEAD' (crash point 1123938) at CFL 0.45. Setting new_inflow_time to the last stored time on re-fetch lets the same model run all 12 hours. A run without a pattern re-fetches without harm.

**Impact:** Any inflow with a pattern whose table needs more than BC.TimeSlotsStored entries (default 1000: about 42 days of an hourly dry-weather pattern) stops at the first re-fetch, with a message that blames the hydraulics.

**Fix:** On a re-fetch set new_inflow_time = BC%flowTimeseries(bc_idx, 1, brts_time) after copying the last value down.

## 16. Head boundary interpolation tests the time in the flow table

**Severity:** Medium (found in stage 7)

**Where:** timeloop/boundary_conditions.f90 690-697 (bc_interpolate_timeseries)

**The code as written:**

> if (Timeseries(bc_idx, lower_idx, brts_time) == tnow) then
>
> interpout = Timeseries(bc_idx, lower_idx, brts_value)
>
> return
>
> elseif (BC%flowTimeseries(bc_idx, upper_idx, brts_time) == tnow) then
>
> interpout = Timeseries(bc_idx, upper_idx, brts_value)
>
> return
>
> end if

**Lean:** TimeStep.lean. head_interp_uses_flow_table: stage 9.8 m at 0 s and 10.6 m at 3600 s, and a flow series with a point at 1800 s; at 1800 s the code returns 10.6 m where the interpolated stage is 10.2 m.

**Engine check:** FULL RUN of two_tide_outfalls.inp (one inflow, two stage-series outfalls) with boundary_conditions.f90 compiled -fcheck=bounds: 'At line 694 ... Index 2 of dimension 1 of array bc%flowtimeseries above upper bound of 1'.

**Impact:** With more stage-series outfalls than inflow BCs the routine reads outside the flow table (undefined data, possible crash). Otherwise a stage jumps to its next value whenever the model time hits a time in the corresponding flow table.

**Fix:** Use Timeseries(bc_idx, upper_idx, brts_time) in the second test.

## 17. The inflow-BC time-step limiter mixes per-BC arrays with the whole element depth column

**Severity:** Medium (found in stage 7)

**Where:** timeloop/timeloop.f90 1474-1603 (tl_limit_BCinflow_dt)

**The code as written:**

> where (BCQ \> zeroR)
>
> PlanArea = elemR(BCelemIdx,er_Length) \* elemR(BCelemIdx,er_BreadthMax)
>
> HeightRise = BCQ \* thisDT / PlanArea
>
> endwhere
>
> where ((HeightRise \> setting%SmallDepth%BCInflowSmallDepth) &
>
> .and. &
>
> (elemR(:,er_Depth) \< twoR \* setting%SmallDepth%InflowSmallDepthMultiplier &
>
> \* setting%SmallDepth%BCInflowSmallDepth))
>
> DTlimit = setting%SmallDepth%InflowSmallDepthMultiplier &
>
> \* setting%SmallDepth%LateralInflowSmallDepth \* PlanArea / BCQ
>
> endwhere

**Lean:** None: this is array conformance, shown by the compiler's bounds check.

**Engine check:** FULL RUN of two_tide_outfalls.inp with timeloop.f90 compiled -fcheck=bounds: 'At line 1543 ... Array bound mismatch for dimension 1 of array elemr (42/1)'. HeightRise has one entry per inflow BC; elemR(:,er_Depth) has one per element.

**Impact:** The depth test for inflow BC k reads element k, not the element the BC feeds (it should be elemR(BCelemIdx,er_Depth)). The limit itself uses the lateral-inflow small depth, not the BC one its test uses. Non-conforming Fortran, so the result depends on the compiler.

**Fix:** Index the depth by BCelemIdx and use BCInflowSmallDepth in the limit.

## 18. The head-BC inflow limiter stops at the first outfall that drains

**Severity:** Low (found in stage 7)

**Where:** timeloop/timeloop.f90 1625-1640 (tl_limit_BChead_inflow_dt)

**The code as written:**

> do ii=1, N_headBCnode
>
> ...
>
> if (Qface .ge. zeroR) exit !% --- no dt limit if this is an outflow

**Lean:** TimeStep.lean. limiter_exit_le: visiting every head BC never gives a larger step than the early exit. limiter_exit_example: outfall 1 drains, outfall 2 flows back and would allow 5 s; the code keeps 60 s.

**Engine check:** FULL RUN of two_tide_outfalls.inp (probe build): outfall 2's stage rises above its pipe and flows back in (Qface -1.0e-4 to -2.3e-3 m3/s, upstream depth from 0.1 mm), while outfall 1 drains; the limiter skips outfall 2 on more than 1000 calls.

**Impact:** Backflow from a tide or stage at the second or later outfall is not limited while the first outfall drains, so a dry pipe can be filled faster than the limiter intends.

**Fix:** cycle instead of exit.

## 19. Dry-weather patterns: the first pattern in the file is ignored, and weekends multiply the hourly and weekend factors

**Severity:** Medium (found in stage 7)

**Where:** interface/api.c 398-438 (api_get_flowBC); interface/interface.f90 2708-2745 (interface_get_BC_resolution)

**The code as written:**

> for(ii=0; ii\<4; ii++)
>
> {
>
> // jj is the pattern \#
>
> jj = Node\[node_idx\].dwfInflow-\>patterns\[ii\];
>
> if (jj \> 0)
>
> {
>
> ...
>
> case HOURLY_PATTERN :
>
> total_factor \*= Pattern\[jj\].factor\[thour\];
>
> case WEEKEND_PATTERN :
>
> if ((tweekday == 1) \|\| (tweekday == 7))
>
> total_factor \*= Pattern\[jj\].factor\[thour\];

**Lean:** TimeStep.lean. dwf_pattern_zero_ignored: a pattern with index 0 gives factor 1. dwf_weekend_double: on a weekend with both patterns SWMM5+ gives hourly x weekend, EPA's inflow_getDwfInflow gives the weekend factor alone. dwf_weekday_agree: weekdays with indices above 0 agree.

**Engine check:** FULL RUNS: dwf_pattern.inp (hourly pattern defined first) prints 'unexpected else in interface_get_BC_resolution at 3987044' and the inflow stays 0.09999 m3/s all day. dwf_pattern_second.inp (same pattern, defined second) starts at 0.075 m3/s and follows the pattern.

**Impact:** A model whose dry-weather pattern is the first one in \[PATTERNS\] runs with no pattern at all, and weekend flows are wrong wherever both an hourly and a weekend pattern are used. The external-inflow branch of the same routine tests pp \>= 0, as EPA does.

**Fix:** Test jj \>= 0 (and p1..p4 \>= 0 in interface_get_BC_resolution), and use the weekend factor in place of the hourly one on weekends.

## 20. Settings file: CFL_inflow_max is stored into CFL_lo, and the template's CFL keys are never read

**Severity:** Low (found in stage 7)

**Where:** definitions/define_settings.f90 2550-2553; definitions/settings_full_template.json 252-262

**The code as written:**

> !% CFL_inflow_max
>
> call json%get('VariableDT.CFL_inflow_max', real_value, found)
>
> if (found) setting%VariableDT%CFL_lo = real_value
>
> ...
>
> "VariableDT" : {
>
> "CFL_hi_max" : 0.6,
>
> "CFL_target" : 0.5,
>
> "CFL_lo_max" : 0.4,
>
> "CFL_inflow_max" : 0.4,

**Lean:** None (settings reading).

**Engine check:** Not run. Read from the code: the reader looks for VariableDT.CFL_hi and VariableDT.CFL_lo, the template writes CFL_hi_max and CFL_lo_max, and with JSON_CheckAllInputYN on the run would stop on the missing keys.

**Impact:** A user who sets CFL_inflow_max changes the lower CFL band instead, and cannot change CFL_inflow_max at all. The template's CFL_hi_max and CFL_lo_max have no effect. The shipped values happen to equal the defaults (0.4), so nothing changes until someone edits them.

**Fix:** Store CFL_inflow_max into CFL_inflow_max, and make the key names match.

## 21. Functional storage with a zero coefficient and exponent 1 reports itself full

**Severity:** Medium (found in stage 8)

**Where:** geometry/storage_geometry.f90 67-80 (storage_functional_depth_from_volume)

**The code as written:**

> if (aExpon == oneR) then
>
> !% --- for aExpon = 1 we have a quadratic relationship
>
> aa = aCoeff/(aExpon + oneR)
>
> bb =\> aConst
>
> vv =\> volume
>
> ...
>
> depth = (- bb + sqrt(bb\*\*2 + fourR \* aa \* vv) ) / (twoR \* aa)
>
> ...
>
> !% --- limit depth to the full depth of the element
>
> depth = min(depth,fulldepth)

**Lean:** Storage.lean. func_quadratic_roundtrip: with a positive coefficient the root is the exact inverse of V = C\*d + (a/2)\*d^2. func_quadratic_zero_coeff: with aCoeff = 0 the numerator -C + sqrt(C^2) and the denominator 2\*(0/2) are both zero. func_zero_coeff_true_depth: the depth should be V/C.

**Engine check:** FULL RUN of func_storage.inp (storage S1, FUNCTIONAL 0 1 100, i.e. a constant 100 m2 plan area): S1's depth is 3.000 m (its full depth) at every traced step while it holds 0.0099 to 0.18 m3, which is 0.1 to 1.8 mm of water. The same area written FUNCTIONAL 0 0 100 (func_storage_exp0.inp) gives depths of 0.099 to 0.41 mm, as it should. The 0/0 is NaN, and gfortran's min(NaN, fulldepth) returns fulldepth.

**Impact:** A storage unit described as constant area with exponent 1 sits at full depth from the first step, so its head drives water out of it and the network around it is wrong. EPA's node.c treats aCoeff \<= 0 as constant area.

**Fix:** Treat aCoeff == 0 like aExpon == 0 (depth = volume / aConst) before the quadratic branch.

## 22. Irregular channels take the hydraulic radius from the top-width table, and above full set the top width to a depth

**Severity:** High (found in stage 8)

**Where:** geometry/irregular_channel.f90 151-226 (irregular_perimeter_and_hydradius_from_depth) and 90-146 (irregular_topwidth_from_depth)

**The code as written:**

> thisTable =\> transectTableDepthR(:,:,tt_width)
>
> ...
>
> !% --- lookup the hydraulic radius
>
> call xsect_table_lookup_array (hydradius, normInput, thisTable, thisP)
>
> !% --- convert to physical hydraulic radius
>
> hydradius(thisP) = hydradius(thisP) \* transectR(tidx(thisP),tr_hydRadiusFull)
>
> ...
>
> ! irregular_topwidth_from_depth, AllowChannelOverflowTF = .false. (the default)
>
> where (volume(thisP) \>= fullvolume(thisP))
>
> !% --- volume above max level is rectangular at max breadth
>
> topwidth(thisP) = llgeo_openchannel_depth_above_full_pure(thisP)
>
> endwhere

**Lean:** Storage.lean. irregular_hydradius_uses_width: at zero depth the coded hydraulic radius is (b/Tmax)\*R_full \> 0 where the hydraulic-radius table gives 0. irregular_example: the engine's values at 0.124 m give a coded radius 2.8 times the table's. irregular_topwidth_overfull_is_depth: the overfull top width is Dfull + excess/(L\*Bmax), a depth.

**Engine check:** FULL RUNS of irregular_inbank.inp and irregular_overfull.inp (transect T1: 4 m bottom, 10 m top, 1 m deep). The coded hydraulic radius is 0.278 m at 0.1 mm depth (table value 0.0001 m), 0.320 m against 0.113 m at 0.12 m depth, 0.465 m against 0.370 m at 0.48 m and 0.652 m against 0.643 m at 0.94 m. Overfull, the top width is 1.0007 to 1.018 m against a 10 m BreadthMax. Initialisation (initial_condition.f90 1610) uses tt_hydradius correctly, so only the time loop is affected.

**Impact:** Every irregular channel runs with a hydraulic radius that is too large below full (2.8x at an eighth of full depth, so about twice the Manning conveyance), worst at shallow depth. Above full its top width is about one-tenth of the true value in this case, which overstates the hydraulic depth and wave speed.

**Fix:** Point thisTable at transectTableDepthR(:,:,tt_hydradius) for the hydraulic radius, and use llgeo_openchannel_topwidth_above_full_pure for the overfull top width.

# Observations (not defect claims)

## O1. The junction conservation fix stops on a condition the algebra does not need

lljunction_conservation_fix crashes when the inflow and outflow areas are both below ZeroValue%Area, even when the storage area is positive. fix_storage_only proves the fix is still exact then, with the whole residual going to storage. Reachability is not shown.

## O2. V-filter coefficient is not range-checked

Adjust%Flowrate%Coef is read from the settings file with no bounds (define_settings.f90 1009). vfilter_amplifies: for Coef \> 2 the filter flips the spike and makes it larger.

## O3. Quadratic correction in the first two table cells can make a lookup non-monotone

quad_lookup_dips: for the non-decreasing table 0, 1, 1, 5, the lookup halfway through cell 2 gives 0.5, below the 1 at the cell start. This is the EPA SWMM lookup algorithm, so it is inherited. Built-in shapes are smooth and do not trigger it. An irregular transect with a flat bench and then a steep bank in its lowest few percent of depth can.

## O4. Small/zero-depth face flux routines are initialisation-only

adjust_zero_and_small_depth_face is called only from initial_condition.f90 483. During the run, small depth is handled by the element momentum cutoff, the face flowrate limiter (Limiter.lean) and the zero-volume clamp (Budget.lean). Worth knowing if anyone expects these routines to act every step.

## O5. Building SWMM5+ with gfortran

SWMM5+ builds and runs under gfortran 13 with -fcoarray=single after Intel-only syntax is rewritten (engine-run/port/PATCHES.md). Most edits are dotted component access, (/a:b/) range constructors, logicals compared with ==, integers used as logicals, inquire(DIRECTORY=), ifport, fseek. One is non-conforming Fortran that Intel tolerates: an assignment to a possibly unallocated array, BC%headI and BC%flowI in util_key_default_bc. Under gfortran every run ends with a heap-corruption abort in the HDF5 static-dataset writer at finalisation (output.f90 4760). That is not investigated and may be a port artifact. It is why the engine checks use a probe trace instead of output files.

## O6. Geometry details that are not findings

llgeo_rect_round_area_from_depth_singular declares theta as default real (single precision); the area error from that is 1e-4 relative at 0.1 mm depth and below 1e-6 above 1 cm, so it is harmless. llgeo_rect_round_perimeter_from_depth_singular tests depth \< yBot and then depth \> yBot, and llgeo_rectangular_closed_perimeter_from_depth_singular tests depth \< ZeroValue%Depth and then depth \> ZeroValue%Depth, so a depth exactly equal to the break falls through to the full-conduit perimeter (perimeter_gap in Geometry.lean); the depth clamps use 0.99\*ZeroValue%Depth, so this needs an exact hit. The circular-family tables in define_xsect_tables.f90 are written as default-real literals, so they carry single-precision values (about 1e-8 relative). The power-function channel is stubbed (stop 5098734 / 66908731). Trapezoidal depth-from-volume divides by the mean side slope and has no guard for two vertical sides (not run).

## O7. Boundary-condition and time-step details that are not findings

Negative inflow values are set to 0 by flowValue = abs(max(flowValue, 0)); the 'ILLEGAL NEGATIVE INFLOW' check after it can never fire (negative_check_dead), and EPA SWMM accepts negative inflows. Pattern values are interpolated linearly between the times the BC table stores, so an hourly dry-weather pattern becomes a ramp where EPA holds each hour's value; daily volumes agree, timing shifts by up to half an hour. tl_roundoff_DT's comments say two and three decimal places where the code keeps one and two (roundDT_one_decimal), and 5.99 s becomes 5 s. tl_DT_standard leaves minCFL unset when Limiter.Dt.UseLimitMaxYN is false (the default is true). The fail-on-minimum check uses newDT \<= Minimum, so any step the minimum limiter sets ends the run when FailOnMinYN is on (the default).

## O8. Storage details that are not findings

Tabular storage integrates the area table into volume with EPA's trapezoid rule, including the triangle from the origin to the first point, but recovers depth from volume by linear interpolation; within a table interval that chord lies above the true volume by at most (A2 - A1)\*dDepth/8 (tabular_chord_gap_le). The functional curve built for other exponents has Junction.FunStorageN = 10 rows by default, so the same chord effect applies there. storage_plan_area_from_volume uses return where cycle is meant for implied and no-storage junctions, but every caller passes a pack of one storage type, so it cannot fire.

## O9. Air entrapment and initial-condition details that are not findings

Air tracking is off by default. The vent flow switches to the choked formula at absHead \>= 1.893\*atmHead, the critical ratio for kappa = 1.4 (choke_ratio_kappa_14), but the default polytropic exponent is 1.2, whose ratio is 1.1^6 = 1.7716 (choke_ratio_kappa_12); between the two the subsonic formula is used, at most 0.31% below the choked flow, with a 0.31% step at 1.893. In airpocket_pressure_head, alpha and beta are declared default real (single precision), and both the pressure and the air-mass updates use dt/2 per Runge-Kutta stage with the crk-weighted forms commented out. bc_fetch_head passes an uninitialised new_head_time like finding 15, but interface_get_next_head_time only uses it in an error message, so it is harmless. IC_junction_plan_area treats RECT_ROUND and RECT_TRIANG (closed shapes) as open channels, taking their top width at LargeBranchDepth rather than their maximum breadth.

# What this does not show

- Exact rationals, not IEEE floating point. Lean defines x/0 = 0, so every theorem that divides carries a nonzero hypothesis, and the Fortran divisions by zero are checked with gfortran.

- SWMM5+ has been built and run with gfortran (single image), not with Intel ifx on several images. Findings 3, 4, 5, 10 to 19, 21 and 22 were seen in full runs of the SWMM5+ test models and small SI models through a probe build. Findings 1, 2, 6, 7 and 8 rest on the Lean proofs plus gfortran runs of the copied lines.

- Real powers (h^1.5, r^0.385) are treated as abstract monotone laws. The counterexamples avoid them by substitution or by raising both sides to a power.

- Not yet modelled: the coarray image synchronisation of shared faces, the partitioning code, and the output writers. Pumps and culverts cannot run to the end in this commit (finding 9); their written parts are checked in stage 10. Air entrapment and the initial conditions were checked in the parts listed under stage 9, not line by line.

# AI use

Claude (Anthropic, Opus 5.5) did this work at Bob Dickinson's request: it chose the kernels, wrote every Lean definition, theorem and proof, wrote and ran the gfortran probes, and drafted this document. The Lean kernel checks each proof. The readings of the Fortran and the severity ratings are Claude's judgment and can be wrong. Bob is responsible for what is published.
