---
name: Quiet Failure
file: quiet-failure.html
version: 1.2.0
date: 2026-12-03
author: Robert Dickinson
links: {netlify: "https://quiet-failure.netlify.app/", artifact: "https://claude.ai/artifact/DehosSfjMvJSTptNXyKTub", repo: none}
engines:
  - {name: EPA SWMM, version: 5.2.4, driver: pyswmm 2.2.0, source: USEPA v5.2.4, license: public domain}
analyzer: {name: meter-core.js, version: 1.7.0, content_hash: "f90db29a:d77073c4:144842", baseline: HC-2026-11-10-h}
comparison_script: {name: out-diff.js, source: corinne-testing skill, run: unmodified}
units: US customary (CFS, ft, in, ac-ft); SI available in the page header
ai_use: built with Claude (Anthropic); see AI use
---

# Quiet Failure: eight SWMM models, five wrong on purpose, and what the report file and the fit statistics fail to notice

## In four points

1. **A model missing an entire inflow term reports a clean continuity error.** The variant with no `[INFLOWS]` section reads -0.062% against the correct model's -0.052%, with zero warnings and zero errors, while 58.8% of its conduits move past a tenth of their own peak.
2. **Halving the RDII improves the continuity error.** From -0.052% to -0.027%, closer to zero, because there is less water left to balance. Rank candidate models by continuity error and you select the broken one.
3. **Flow NSE and KGE are blind to the same fault.** The roughness variant scores conduit flow NSE of at least 0.931 in all 17 conduits while manhole B1-MH01 floods 8.81 hours instead of 2.82; kinematic wave scores flow NSE of at least 0.956 against dynamic wave while two manholes go from about a minute of flooding to 6.5 and 5.4 hours.
4. **The checks that do work are a byte comparison and a control.** Three runs here produce `.out` files that are byte-identical at 2,420,387 bytes, which puts the run-to-run noise floor at zero; a deliberately loud fault pushes continuity to 0.897% and proves the report file is not useless, only blind to one class of error.

## What it does

Compares what a SWMM report file says about a model against what that model's binary output actually contains. A synthetic sanitary collection system is generated eight ways: once correctly, five times with a single term removed, halved or coarsened, and twice as controls. All eight are run on EPA SWMM 5.2.4; the page then shows the `.rpt` verdict and the `.out` comparison side by side for any chosen variant. It is for modellers who accept a model on its continuity line, and for anyone whose models are assembled by a script rather than typed by hand. The page runs no engine: the eight runs happen at build time and only their numbers ship.

## How it computes

**The test bed.** `genmodel.py` writes eight `.inp` files. The correct model carries four inflow mechanisms: `[DWF]` on a 24-hour `[PATTERNS]` curve at 82 gpcd, three-term RTK `[HYDROGRAPHS]`/`[RDII]` per basin, a steady groundwater baseline, and a 0.30 cfs watermain leak, the last two written as `[INFLOWS]` baseline entries. Network: 4 basins, 17 conduits, 18 nodes, 1 outfall, all `CIRCULAR`, `FLOW_ROUTING DYNWAVE`. Period 10 days from 2026-03-01, four storms, `REPORT_STEP 00:05:00` against `ROUTING_STEP 0:00:30`.

**The five faults, one per file.**

| Variant | Change |
|---|---|
| `q1_noinflows` | the `[INFLOWS]` section is never written |
| `q2_rdii_half` | every RTK R multiplied by 0.5 |
| `q3_rough` | Manning's n 0.0130 to 0.0163 on every conduit (x1.25) |
| `q4_bigstep` | `ROUTING_STEP` 30 s to 120 s |
| `loud` | outfall invert 78.00 to 95.00 ft (control, meant to be caught) |

**The two null controls.** `repeat` is the correct model's file run again. `null_comment` is the correct model with one comment line changed.

**The output comparison.** For each conduit and reporting period:

```
d(t) = | flow_A(t) - flow_B(t) | / peak_A
```

normalised to each element's own peak so a lateral and a trunk sewer are judged alike, with a magnitude floor of 1 L/s converted to the file's units and printed with every result. Reported as distributions (median, p90, share past 1 / 10 / 25 percent) for the worst instant, the time-average and the change in the peak, kept separate because a small peak change beside a large worst instant means the hydrograph was reshaped in time rather than rescaled in magnitude. Node depths are compared the same way with a 0.001 floor.

This is not reimplemented here. `out-diff.js` from the corinne-testing skill is run unmodified, and its default floors are printed with every figure.

**The complexity index** is computed in `tools/complexity.js` at build time by `SACM.analyzeSet` then `SACM.grade(measure, anchor, undefined, undefined, 'soft')` from `meter-core.js` 1.7.0, extracted from the SWMM App Complexity Meter artifact's `#sacm-core` script, against baseline `HC-2026-11-10-h`.

## Goodness of fit (added in 1.2.0)

**What was computed.** For every conduit flow and every node depth, over all 2,880 reporting periods, against the correct model:

```
NSE = 1 - sum((test - ref)^2) / sum((ref - mean(ref))^2)
KGE = 1 - sqrt((r - 1)^2 + (alpha - 1)^2 + (beta - 1)^2)     Gupta et al. (2009)
      r = Pearson correlation, alpha = sd(test)/sd(ref), beta = mean(test)/mean(ref)
```

Elements are skipped if their reference peak is under 1 L/s (flow) or 0.001 ft (depth); none were. Script: `gof.py` (pyswmm `Output`, numpy), in the models zip.

**Three routing variants were added** to separate solver choice from input faults. Each is `base.inp` with one option line changed: `e_diffwave` (`INERTIAL_DAMPING FULL`, dynamic wave with the inertial terms dropped), `e_fullsv` (`INERTIAL_DAMPING NONE`), `e_kinwave` (`FLOW_ROUTING KINWAVE`). All three finished with zero warnings and errors; continuity -0.052%, -0.053% and 0.261%.

| Run vs correct model | Flow NSE median | Flow NSE min | Conduits NSE > 0.9 | Flow KGE median | Flow KGE min | Depth NSE median | Depth NSE min | Max depth diff, ft | B1-MH01 / MH02 / MH03 flooded, h |
|---|---|---|---|---|---|---|---|---|---|
| repeat (control) | 1.0000 | 1.000 | 17 / 17 | 1.000 | 1.000 | 1.0000 | 1.00 | 0.00 | 2.82 / 0.02 / 0.01 |
| q1_noinflows | 0.9807 | -9.556 | 11 / 17 | 0.920 | 0.443 | 0.9634 | -11.82 | 11.29 | 2.75 / 0.02 / 0.01 |
| q2_rdii_half | 0.8953 | 0.707 | 8 / 17 | 0.852 | 0.532 | 0.9299 | 0.04 | 13.42 | 0.00 / 0.00 / 0.00 |
| q3_rough | 0.9630 | 0.931 | 17 / 17 | 0.973 | 0.876 | 0.4536 | -7.03 | 13.27 | 8.81 / 0.04 / 0.02 |
| q4_bigstep | 0.9999 | 1.000 | 17 / 17 | 0.999 | 0.998 | 0.9999 | 1.00 | 3.48 | 2.81 / 0.00 / 0.00 |
| loud | 0.9972 | 0.160 | 13 / 17 | 0.981 | 0.517 | 0.9777 | -95926.18 | 12.94 | 2.82 / 0.02 / 0.01 |
| diffusion wave (INERTIAL_DAMPING FULL) | 1.0000 | 1.000 | 17 / 17 | 0.999 | 0.998 | 1.0000 | 0.99 | 3.21 | 2.82 / 0.02 / 0.01 |
| full St. Venant (INERTIAL_DAMPING NONE) | 1.0000 | 1.000 | 17 / 17 | 0.999 | 0.999 | 1.0000 | 1.00 | 4.02 | 2.90 / 0.02 / 0.01 |
| kinematic wave (KINWAVE) | 0.9734 | 0.956 | 17 / 17 | 0.970 | 0.924 | 0.4373 | -237.53 | 13.23 | 5.58 / 6.48 / 5.41 |

Correct model flooding: B1-MH01 2.82 h, B1-MH02 0.02 h, B1-MH03 0.01 h; total 0.019 MG (0.058 ac-ft). Roughness fault total 0.084 MG; kinematic wave total 0.063 MG; RDII halved floods nowhere.

**Findings.**
- The roughness fault passes any usual flow-fit threshold: NSE >= 0.931 in 17 of 17 conduits, median 0.963. The error is in depth (worst node depth NSE -7.03) and in flooding (B1-MH01 8.81 h vs 2.82 h).
- Diffusion wave and full St. Venant agree with the partial-damping reference to flow NSE 1.000 in every conduit and do not change any flooding classification. This is the expected baseline of agreement.
- Kinematic wave scores flow NSE >= 0.956 everywhere yet floods B1-MH02 and B1-MH03 for 6.5 and 5.4 h where dynamic wave floods them for about a minute: kinematic wave carries no backwater.
- KGE separates bias from shape: on conduit INT_B3 the missing inflow section gives beta 0.446 with r 0.982 (NSE -9.56, KGE 0.443).
- Wall-clock run time was 0.3-0.4 s for every routing choice on this network, too short to support any speed claim.

### The five OWA user models (added 2026-12-04)

Source: pyswmm/swmm-nrtestsuite public/user, commit e609fdbb47db410ee95a8c0353f21e4a7d890b58 (2023-03-01). Each model is its own reference, run as written (dynamic wave, INERTIAL_DAMPING NONE). Variants written by `variants.py`: Manning's n x1.25 on [CONDUITS] and on every NC line in [TRANSECTS]; ROUTING_STEP x4; INERTIAL_DAMPING PARTIAL; INERTIAL_DAMPING FULL; FLOW_ROUTING KINWAVE; a comment-only null control. No model has RDII, so that fault is not applied. All links compared (conduits, weirs and pumps), floor 1 L/s in each file's own units; a node counts as flooded at 0.1 h or more in the Node Flooding Summary. Null control: byte-identical `.out` on all five.

| Model | Change | Flow NSE min (link) | Flow NSE median | Flow NSE max (link) | Links NSE > 0.9 | Depth NSE min | Max depth diff, ft | Flooded nodes (as written -> changed) | Continuity % |
|---|---|---|---|---|---|---|---|---|---|
| user1 | roughness x1.25 | 0.779 (35) | 0.9769 | 1.000 (54) | 54 / 59 | -4.16 | 9.55 | 13 -> 16 | 0.081 |
| user1 | routing step x4 | 0.986 (35) | 0.9993 | 1.000 (1) | 59 / 59 | 0.95 | 5.89 | 13 -> 13 | -0.150 |
| user1 | INERTIAL_DAMPING PARTIAL | 0.990 (35) | 0.9993 | 1.000 (10) | 59 / 59 | 0.92 | 5.31 | 13 -> 13 | 0.108 |
| user1 | INERTIAL_DAMPING FULL | 0.982 (35) | 0.9993 | 1.000 (10) | 59 / 59 | 0.92 | 4.27 | 13 -> 13 | 0.099 |
| user2 | roughness x1.25 | -9.153 (WEIR14@TW07060-TW07050) | 0.9859 | 1.000 (TW03010) | 82 / 90 | 0.80 | 11.49 | 0 -> 0 | 0.282 |
| user2 | routing step x4 | 0.681 (TW01290) | 0.9998 | 1.000 (TW01020) | 88 / 90 | 0.98 | 1.42 | 0 -> 0 | 0.470 |
| user2 | INERTIAL_DAMPING PARTIAL | -1.041 (TW01290) | 0.9972 | 1.000 (TW01360) | 84 / 90 | 0.83 | 6.23 | 0 -> 0 | 0.280 |
| user2 | INERTIAL_DAMPING FULL | -0.010 (TW01221) | 0.9960 | 1.000 (TW01360) | 85 / 90 | 0.83 | 6.76 | 0 -> 0 | 0.279 |
| user3 | roughness x1.25 | 0.711 (SWELMRY) | 0.9626 | 0.999 (SWOLHOM) | 118 / 139 | 0.59 | 6.21 | 36 -> 37 | 0.006 |
| user3 | routing step x4 | 1.000 (CALEXAN) | 1.0000 | 1.000 (CALEXAN) | 139 / 139 | 1.00 | 0.52 | 36 -> 36 | -0.035 |
| user3 | INERTIAL_DAMPING PARTIAL | 0.999 (SWELMRY) | 1.0000 | 1.000 (CALEXAN) | 139 / 139 | 0.99 | 1.24 | 36 -> 36 | -0.015 |
| user3 | INERTIAL_DAMPING FULL | 0.969 (SWELMRY) | 0.9992 | 1.000 (CAUBPOR) | 139 / 139 | 0.97 | 0.71 | 36 -> 36 | 0.108 |
| user4 | roughness x1.25 | 0.993 (23708025-23708023) | 0.9999 | 1.000 (20704016-20704017) | 204 / 204 | -2.38 | 0.61 | 0 -> 0 | 0.049 |
| user4 | routing step x4 | -390.009 (23801003-23916026) | 0.9998 | 1.000 (20704016-20704017) | 174 / 204 | -174.74 | 10.53 | 0 -> 2 | -468.072 |
| user4 | INERTIAL_DAMPING PARTIAL | 0.996 (23916007-23916003) | 1.0000 | 1.000 (20704016-20704017) | 204 / 204 | -0.09 | 3.20 | 0 -> 0 | 0.026 |
| user4 | INERTIAL_DAMPING FULL | 0.996 (23916007-23916003) | 1.0000 | 1.000 (20704016-20704017) | 204 / 204 | -0.09 | 3.19 | 0 -> 0 | 0.026 |
| user5 | roughness x1.25 | -152.654 (789of) | 0.9590 | 1.000 (543) | 185 / 257 | 0.13 | 8.47 | 0 -> 0 | -2.090 |
| user5 | routing step x4 | -2.272 (LIB_1) | 1.0000 | 1.000 (.13_NAT) | 245 / 257 | 0.70 | 3.01 | 0 -> 0 | -2.298 |
| user5 | INERTIAL_DAMPING PARTIAL | -2.315 (LIB_1) | 0.9999 | 1.000 (0.06_NAT) | 236 / 257 | 0.46 | 3.22 | 0 -> 0 | -2.322 |
| user5 | INERTIAL_DAMPING FULL | -0.710 (LIB_3) | 0.9990 | 1.000 (536) | 234 / 257 | 0.73 | 3.37 | 0 -> 0 | -2.326 |
| user1 | KINWAVE (swmm5-kw) | -1.280 (43) | 0.9660 | 1.000 (38) | 47 / 59 | -606.53 | 22.52 | 13 -> 26 | -2.329 |
| user2 | KINWAVE (swmm5-kw v1.2, KWREVERSE=1) | -3.095 (WEIR14@TW07060-TW07050) | 0.6862 | 0.997 (TW03010) | 17 / 90 | -197.60 | 96.28 | 0 -> 3 | 15.415 |
| user3 | KINWAVE (swmm5-kw) | -3.798 (CPAC75) | 0.7631 | 0.980 (SELCDOM) | 26 / 139 | -1778.66 | 27.67 | 36 -> 81 | -2.646 |
| user4 | KINWAVE (swmm5-kw) | 0.576 (23809002-23808016) | 0.9998 | 1.000 (20712009-20712010) | 194 / 204 | -39459.65 | 10.84 | 0 -> 2 | 0.233 |
| user5 | KINWAVE (swmm5-kw v1.2, KWREVERSE=1) | -80412.464 (691chan) | 0.9133 | 1.000 (544) | 132 / 257 | -335.88 | 43.79 | 0 -> 2 | -0.667 |

Kinematic wave: stock EPA 5.2.4 refuses user2, user4 and user5 (ERROR 133). The KINWAVE rows use github.com/SWMMBobSWMM6/swmm5-kw main @ 074276c (engine v1.2), native glibc build, KWSPLIT=1 KWLOOP=1; KWREVERSE=1 only for user2 and user5, which stop on ERROR 115 (adverse slope) without it. Reference dynamic wave from the stock EPA 5.2.4 source built the same way. On user1, user3, user4 and the bench network v1.2 is byte-identical to v1.1 (b592d43). user4 has one split junction (23708026), max imbalance 2.2e-16 cfs. With reversal, user2 has 6 split junctions and a 15.415% continuity error; user5 has 63 split junctions, 1 loop-closing link and 7 of 28,798 loop steps unconverged (max residual 0.0205 cfs). Gates on 074276c: 8 of 10 pass here; the two WebAssembly gates fail only because this machine has no musl or wasm toolchain to build the comparison.

### OpenSWMM 6 against EPA SWMM 5.2.4 (added 2026-12-04)

Engine: OpenSWMM 6.0.0-alpha.4, HydroCouple/openswmm.engine branch swmm6_rel commit 57ca597 (2026-12-02), native Release build with 2D, HDF5, GeoPackage and GPU plugin off; reference is EPA SWMM 5.2.4 dynamic wave as written. FV is `FLOW_ROUTING FV` with all other options as written (WARNING 106: INERTIAL_DAMPING ignored under FV).

| Model | Engine | Flow NSE min (link) | Flow NSE median | Flow NSE max (link) | Links NSE > 0.9 | Depth NSE min | Max depth diff, ft | Flooded nodes (EPA -> SWMM6) | Continuity % | Wall time, s |
|---|---|---|---|---|---|---|---|---|---|---|
| bench (17 conduits) | SWMM6 DW | 1.000 (C_B1_1) | 1.0000 | 1.000 (C_B1_1) | 17 / 17 | 1.00 | 0.00 | 1 -> 1 | -0.052 | 0.6 |
| bench (17 conduits) | SWMM6 FV | 0.905 (C_B1_3) | 0.9718 | 0.998 (C_B3_1) | 17 / 17 | -75.93 | 14.00 | 1 -> 0 | 0.000 | 2.2 |
| user1 | SWMM6 DW | 1.000 (1) | 1.0000 | 1.000 (1) | 59 / 59 | 1.00 | 0.30 | 13 -> 13 | 0.084 | 0.3 |
| user1 | SWMM6 FV | 0.850 (70) | 0.9979 | 1.000 (10) | 58 / 59 | -3.44 | 65.27 | 13 -> 15 | 0.000 | 1.6 |
| user2 | SWMM6 DW | 0.999 (TW01221) | 1.0000 | 1.000 (TW01020) | 90 / 90 | 1.00 | 0.13 | 0 -> 0 | 0.287 | 1.6 |
| user2 | SWMM6 FV | -3.484 (WEIR3@TW01370-TW01357) | 0.9591 | 1.000 (TW03010) | 72 / 90 | -3.57 | 15.87 | 0 -> 0 | 0.000 | 171.0 |
| user3 | SWMM6 DW | 0.734 (CHIGMAU) | 0.9991 | 1.000 (CPORWLL) | 135 / 139 | 0.99 | 3.34 | 36 -> 34 | 0.002 | 4.1 |
| user3 | SWMM6 FV | -0.843 (SWELVIC) | 0.9110 | 0.983 (SWOLHOM) | 81 / 139 | -9.08 | 20.08 | 36 -> 48 | 0.000 | 14.2 |
| user4 | SWMM6 DW | 1.000 (20704016-20704017) | 1.0000 | 1.000 (20704016-20704017) | 204 / 204 | 1.00 | 0.00 | 0 -> 0 | 0.054 | 2.6 |
| user4 | SWMM6 FV | -10.474 (23811005-23811004) | 0.9995 | 1.000 (20704016-20704017) | 201 / 204 | -1556.51 | 2.07 | 0 -> 0 | 0.000 | 31.4 |
| user5 | SWMM6 DW | 0.988 (686) | 1.0000 | 1.000 (.13_NAT) | 257 / 257 | 1.00 | 0.13 | 0 -> 0 | -2.356 | 10.2 |
| user5 | SWMM6 FV | -67.909 (706chan) | 0.9728 | 1.000 (543) | 199 / 257 | -24.41 | 18.66 | 0 -> 0 | 0.000 | 142.6 |

FV reports zero depth at headwater manholes (B1-MH01 to B4-MH01 on the bench) and lets heads rise above the rim instead of flooding (user1 node 05yD77: 76.1 ft under FV, 16.3 ft under EPA dynamic wave). Wall times are single runs on one machine, not interleaved: indicative only.

### Four variables, median NSE / median KGE (added 2026-12-04)

Every element scored at every reporting period against EPA SWMM 5.2.4 dynamic wave on the same file. Floors: 1 L/s flow, 0.001 ft depth, 0.01 ft/s velocity. KGE is left out where a run's series is constant. Script: `score4.py`.

| Network | Run | Link flow | Link depth | Link velocity | Node depth |
|---|---|---|---|---|---|
| bench | missing inflows | 0.981 / 0.920 | 0.554 / 0.813 | 0.543 / 0.865 | 0.963 / 0.921 |
| bench | RDII halved | 0.895 / 0.852 | 0.923 / 0.894 | 0.968 / 0.956 | 0.930 / 0.910 |
| bench | roughness x1.25 | 0.963 / 0.973 | 0.465 / 0.796 | -0.699 / 0.753 | 0.454 / 0.801 |
| bench | routing step x4 | 1.000 / 0.999 | 1.000 / 0.999 | 0.996 / 0.996 | 1.000 / 0.998 |
| bench | loud control | 0.997 / 0.981 | -0.393 / 0.731 | -1.364 / 0.596 | 0.978 / 0.942 |
| bench | diffusion wave | 1.000 / 0.999 | 1.000 / 0.998 | 1.000 / 0.998 | 1.000 / 0.999 |
| bench | full St. Venant | 1.000 / 0.999 | 1.000 / 0.999 | 1.000 / 0.999 | 1.000 / 1.000 |
| bench | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| bench | kinematic wave (swmm5-kw v1.2) | 0.973 / 0.970 | 0.507 / 0.781 | -1.589 / 0.697 | 0.437 / 0.731 |
| bench | OpenSWMM 6 DW | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| bench | OpenSWMM 6 FV | 0.972 / 0.955 | 0.625 / 0.821 | -0.973 / 0.650 | -1.247 / 0.510 |
| user1 | roughness x1.25 | 0.977 / 0.931 | 0.975 / 0.858 | 0.919 / 0.775 | 0.918 / 0.760 |
| user1 | routing step x4 | 0.999 / 0.997 | 1.000 / 0.999 | 0.999 / 0.998 | 0.999 / 0.994 |
| user1 | partial damping | 0.999 / 0.996 | 0.998 / 0.988 | 0.998 / 0.987 | 0.999 / 0.988 |
| user1 | diffusion wave | 0.999 / 0.996 | 0.998 / 0.990 | 0.997 / 0.988 | 0.999 / 0.986 |
| user1 | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user1 | kinematic wave (swmm5-kw v1.2) | 0.966 / 0.841 | 0.968 / 0.858 | 0.915 / 0.850 | 0.626 / 0.438 |
| user1 | OpenSWMM 6 DW | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user1 | OpenSWMM 6 FV | 0.998 / 0.984 | 0.988 / 0.895 | 0.916 / 0.820 | 0.923 / 0.739 |
| user2 | roughness x1.25 | 0.986 / 0.963 | 0.971 / 0.875 | 0.919 / 0.823 | 0.969 / 0.864 |
| user2 | routing step x4 | 1.000 / 0.996 | 1.000 / 0.998 | 1.000 / 0.999 | 1.000 / 0.998 |
| user2 | partial damping | 0.997 / 0.979 | 0.995 / 0.974 | 0.991 / 0.960 | 0.994 / 0.972 |
| user2 | diffusion wave | 0.996 / 0.981 | 0.994 / 0.969 | 0.989 / 0.954 | 0.992 / 0.967 |
| user2 | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user2 | kinematic wave (swmm5-kw v1.2) | 0.686 / 0.543 | 0.423 / 0.520 | -0.297 / 0.347 | 0.182 / 0.505 |
| user2 | OpenSWMM 6 DW | 1.000 / 1.000 | 1.000 / 0.999 | 1.000 / 0.999 | 1.000 / 0.999 |
| user2 | OpenSWMM 6 FV | 0.959 / 0.930 | 0.891 / 0.793 | 0.456 / 0.622 | 0.844 / 0.723 |
| user3 | roughness x1.25 | 0.963 / 0.880 | 0.937 / 0.881 | 0.937 / 0.815 | 0.965 / 0.852 |
| user3 | routing step x4 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user3 | partial damping | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user3 | diffusion wave | 0.999 / 0.994 | 1.000 / 0.996 | 0.998 / 0.991 | 1.000 / 0.995 |
| user3 | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user3 | kinematic wave (swmm5-kw v1.2) | 0.763 / 0.622 | 0.460 / 0.480 | 0.252 / 0.358 | 0.300 / 0.344 |
| user3 | OpenSWMM 6 DW | 0.999 / 0.993 | 1.000 / 0.996 | 0.999 / 0.994 | 0.999 / 0.990 |
| user3 | OpenSWMM 6 FV | 0.911 / 0.864 | 0.977 / 0.926 | 0.883 / 0.861 | 0.928 / 0.863 |
| user4 | roughness x1.25 | 1.000 / 0.999 | 0.958 / 0.839 | 0.815 / 0.796 | 0.956 / 0.837 |
| user4 | routing step x4 | 1.000 / 0.999 | 1.000 / 1.000 | 1.000 / 0.999 | 1.000 / 1.000 |
| user4 | partial damping | 1.000 / 1.000 | 1.000 / 0.998 | 1.000 / 0.994 | 1.000 / 0.999 |
| user4 | diffusion wave | 1.000 / 1.000 | 1.000 / 0.997 | 1.000 / 0.994 | 1.000 / 0.999 |
| user4 | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user4 | kinematic wave (swmm5-kw v1.2) | 1.000 / 0.998 | 0.995 / 0.951 | 0.981 / 0.935 | 0.990 / 0.925 |
| user4 | OpenSWMM 6 DW | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user4 | OpenSWMM 6 FV | 1.000 / 0.997 | 0.711 / 0.654 | -0.113 / 0.619 | 0.272 / 0.520 |
| user5 | roughness x1.25 | 0.959 / 0.897 | 0.952 / 0.876 | 0.869 / 0.778 | 0.961 / 0.874 |
| user5 | routing step x4 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 0.999 | 1.000 / 1.000 |
| user5 | partial damping | 1.000 / 0.997 | 1.000 / 0.997 | 1.000 / 0.992 | 1.000 / 0.998 |
| user5 | diffusion wave | 0.999 / 0.991 | 0.999 / 0.990 | 0.996 / 0.980 | 1.000 / 0.995 |
| user5 | null control | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 | 1.000 / 1.000 |
| user5 | kinematic wave (swmm5-kw v1.2) | 0.913 / 0.824 | 0.557 / 0.549 | -0.567 / 0.074 | -0.149 / 0.337 |
| user5 | OpenSWMM 6 DW | 1.000 / 0.999 | 1.000 / 0.999 | 1.000 / 0.998 | 1.000 / 0.999 |
| user5 | OpenSWMM 6 FV | 0.973 / 0.904 | 0.944 / 0.865 | 0.634 / 0.691 | 0.862 / 0.812 |

Flow is the forgiving variable. Version 1.2 scores four quantities at every element and every period: node depth, link flow, link depth and link velocity. On the bench the roughness fault keeps a median flow NSE of 0.963 while link depth falls to 0.465, node depth to 0.454 and velocity to -0.699. Kinematic wave on the bench: flow 0.973, velocity -1.589. On user4, the 209-conduit network, the roughness fault scores flow 0.9999 against velocity 0.815, and OpenSWMM 6 finite volume scores flow 0.9995 against node depth 0.272. The null controls read 1.000 on all four variables on all six networks, so these gaps are the runs, not the instrument. A modeller who checks flow alone, by either statistic, will pass every one of these runs.

### Kinematic wave as the baseline (added 2026-12-04)

Baseline: swmm5-kw main @ ef8765f (engine v1.2), KWSPLIT=1 KWLOOP=1, KWREVERSE=1 on user2 and user5; its .out is byte-identical to the 074276c runs on all six networks. Median NSE / median KGE of each engine against it.

| Network | Engine | Link flow | Link depth | Link velocity | Node depth |
|---|---|---|---|---|---|
| bench | EPA 5.2.4 DW (as written) | 0.975 / 0.970 | 0.573 / 0.811 | -1.233 / 0.619 | 0.706 / 0.725 |
| bench | EPA DW full St. Venant | 0.976 / 0.971 | 0.564 / 0.803 | -1.364 / 0.637 | 0.707 / 0.724 |
| bench | EPA diffusion wave | 0.975 / 0.970 | 0.582 / 0.809 | -1.182 / 0.612 | 0.706 / 0.726 |
| bench | OpenSWMM 6 DW | 0.975 / 0.970 | 0.573 / 0.811 | -1.233 / 0.619 | 0.706 / 0.725 |
| bench | OpenSWMM 6 FV | 0.950 / 0.970 | 0.729 / 0.760 | -1.009 / 0.640 | -0.268 / 0.780 |
| user1 | EPA 5.2.4 DW (as written) | 0.958 / 0.824 | 0.959 / 0.838 | 0.927 / 0.852 | 0.619 / 0.487 |
| user1 | EPA DW partial | 0.960 / 0.819 | 0.968 / 0.867 | 0.942 / 0.849 | 0.627 / 0.500 |
| user1 | EPA diffusion wave | 0.956 / 0.814 | 0.972 / 0.873 | 0.942 / 0.851 | 0.637 / 0.498 |
| user1 | OpenSWMM 6 DW | 0.958 / 0.825 | 0.959 / 0.838 | 0.927 / 0.852 | 0.619 / 0.488 |
| user1 | OpenSWMM 6 FV | 0.953 / 0.826 | 0.909 / 0.709 | 0.847 / 0.719 | 0.534 / 0.393 |
| user2 | EPA 5.2.4 DW (as written) | 0.514 / 0.427 | -0.006 / 0.200 | 0.103 / 0.420 | 0.248 / 0.309 |
| user2 | EPA DW partial | 0.516 / 0.427 | 0.169 / 0.207 | 0.098 / 0.399 | 0.261 / 0.309 |
| user2 | EPA diffusion wave | 0.525 / 0.444 | 0.166 / 0.207 | 0.098 / 0.399 | 0.261 / 0.309 |
| user2 | OpenSWMM 6 DW | 0.515 / 0.426 | -0.006 / 0.201 | 0.102 / 0.420 | 0.250 / 0.309 |
| user2 | OpenSWMM 6 FV | 0.487 / 0.411 | -0.010 / 0.046 | 0.024 / 0.383 | 0.150 / 0.214 |
| user3 | EPA 5.2.4 DW (as written) | 0.629 / 0.576 | 0.157 / 0.187 | 0.284 / 0.471 | 0.201 / 0.109 |
| user3 | EPA DW partial | 0.629 / 0.576 | 0.158 / 0.187 | 0.277 / 0.463 | 0.201 / 0.107 |
| user3 | EPA diffusion wave | 0.627 / 0.579 | 0.161 / 0.198 | 0.279 / 0.466 | 0.205 / 0.099 |
| user3 | OpenSWMM 6 DW | 0.581 / 0.542 | 0.119 / 0.146 | 0.282 / 0.466 | 0.111 / 0.109 |
| user3 | OpenSWMM 6 FV | 0.708 / 0.637 | 0.229 / 0.274 | 0.244 / 0.476 | 0.318 / 0.137 |
| user4 | EPA 5.2.4 DW (as written) | 1.000 / 0.998 | 0.994 / 0.951 | 0.982 / 0.935 | 0.991 / 0.922 |
| user4 | EPA DW partial | 1.000 / 0.998 | 0.994 / 0.945 | 0.981 / 0.934 | 0.994 / 0.941 |
| user4 | EPA diffusion wave | 1.000 / 0.998 | 0.994 / 0.945 | 0.981 / 0.934 | 0.994 / 0.941 |
| user4 | OpenSWMM 6 DW | 1.000 / 0.998 | 0.995 / 0.951 | 0.982 / 0.935 | 0.991 / 0.922 |
| user4 | OpenSWMM 6 FV | 0.999 / 0.994 | 0.482 / 0.488 | -0.308 / 0.545 | -0.244 / 0.301 |
| user5 | EPA 5.2.4 DW (as written) | 0.895 / 0.817 | 0.413 / 0.494 | -0.128 / 0.327 | -0.418 / 0.405 |
| user5 | EPA DW partial | 0.894 / 0.831 | 0.408 / 0.494 | -0.163 / 0.308 | -0.417 / 0.394 |
| user5 | EPA diffusion wave | 0.908 / 0.852 | 0.414 / 0.493 | -0.156 / 0.327 | -0.462 / 0.397 |
| user5 | OpenSWMM 6 DW | 0.895 / 0.817 | 0.415 / 0.495 | -0.129 / 0.329 | -0.419 / 0.407 |
| user5 | OpenSWMM 6 FV | 0.898 / 0.828 | 0.630 / 0.606 | -0.162 / 0.232 | -2.085 / 0.004 |

Turn it round and make kinematic wave the baseline: swmm5-kw v1.2 (main @ ef8765f, byte-identical to 074276c on all six networks), with every other engine scored against it. The dynamic wave family moves together. On the bench, EPA dynamic wave, EPA diffusion wave and OpenSWMM 6 dynamic wave all score a median node depth NSE of 0.706 against kinematic wave, and on user4 all three score 0.991 to 0.994: the inertial terms change almost nothing once backwater is in. The step that matters is from kinematic wave to any method that carries backwater. On user4, the 209-conduit pipe network, it hardly shows: flow scores 1.000 for the three dynamic wave engines and 0.999 for finite volume. Where water backs up it shows everywhere: on user3, with storage and pumps, node depth falls to 0.201, and on user5, the channel network run with reversed conduits, to -0.418. OpenSWMM 6 finite volume is a second step beyond that, on depth and surcharge: node depth against kinematic wave falls to -0.268 on the bench, -0.244 on user4 and -2.085 on user5. Flow stays the closest variable throughout. This measures change, not accuracy: no monitored flow says which answer is right.

## Inputs and outputs

**Reads at build time:** nothing from the user. `genmodel.py` writes the eight `.inp` files; `pyswmm` produces eight `.rpt` and eight `.out`; `run.py` scrapes the reports; `out-diff.js` compares the binaries; `results.json` and `series.json` are the only numbers the page is allowed to print.

**Sections written into each `.inp`:** `TITLE, OPTIONS, EVAPORATION, RAINGAGES, HYDROGRAPHS, RDII, JUNCTIONS, OUTFALLS, CONDUITS, XSECTIONS, DWF, PATTERNS, INFLOWS, TIMESERIES, REPORT, COORDINATES` — 16 in the correct model, 15 in `q1_noinflows`, which is the fault.

**The page exports:** per-variant comparison CSV, the per-element series CSV, the evidence matrix CSV, a GIF or WebM of the session, `quiet-failure-bench-repro.zip` carries every bench `.inp`, `.rpt` and `.out`, the input diffs and `rerun.sh`, and `quiet-failure-models.zip` carries the OWA models, scripts and results.

**Units.** US customary throughout, with an SI toggle in the header that converts display only; the engine runs in `CFS`.

## Checks

**Rerun today, 1 December 2026, on this build.** All eight models were rerun through EPA SWMM 5.2.4 via pyswmm 2.2.0, and all five output comparisons were recomputed with `out-diff.js`.

| Measure | Correct | q1 | q2 | q3 | q4 | loud |
|---|---|---|---|---|---|---|
| Continuity error, % | -0.052 | -0.062 | -0.027 | -0.062 | -0.057 | 0.897 |
| Warnings / errors | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| RDII inflow, ac-ft | 5.016 | 5.016 | 2.508 | 5.016 | 5.014 | 5.016 |
| External inflow, ac-ft | 10.849 | 0.0 | 10.849 | 10.849 | 10.849 | 10.849 |
| Conduits past 10% of own peak | — | 58.82% | 88.24% | 58.82% | 5.88% | 41.18% |
| Worst conduit, % of own peak | — | 44.94 | 65.42 | 37.61 | 11.25 | 215.75 |
| Largest node depth difference, ft | — | 11.288 | 13.422 | 13.271 | 3.480 | 12.938 |

- Every figure above reproduced the 7 November 2026 build **exactly**, to all printed digits, 24 days later on the same container image.
- `base.out`, `repeat.out` and `null_comment.out` share one SHA-256 prefix `b8935eefce67198f` and are 2,420,387 bytes each; `out-diff.js` reports them byte-identical and refuses to compare further. Run-to-run noise floor: zero.
- The five faulty variants produce five distinct `.out` hashes: `74139940d48159e5`, `d3c63af53e89feed`, `96801005f06a0899`, `b67730ad97280936`, `111d021000fbcded`.
- Each pair compared over 2,880 reporting periods, 17 conduits and 18 nodes, every period, none subsampled.
- `q3_rough` volume check: dry weather inflow, RDII and external inflow identical to the correct model to all printed digits, confirming that the report's volume table carries no signal for that fault.
- Complexity index (version 1.1.0) measured, not estimated: **55.0** for the hand-written source and **48.7** for the shipped `.html` alone. The shipped figure is a self-referential fixed point: the build converges so that the index printed in the page is the index measured from the page containing it, confirmed over repeated passes. The analyzer's extracted size of 144,842 bytes matches the content hash `f90db29a:d77073c4:144842` recorded in the Meter's own summary.
- Seven figures rendered and checked for hard-coded colours: 7 of 7 use CSS custom properties only, so both themes are legible.
- jsdom smoke suite on the shipped file: all six tabs render, all five variants and six elements plot, both unit systems convert, three themes cycle, the seven-step tour completes, every CSV handler fires, Escape closes the dialog and returns focus. Zero `onerror` events.

**Copied from the 7 November 2026 build, not rerun today.** Nothing numerical. The `.inp` generator, the eight models and the harness are unchanged; `results.json` and `series.json` were regenerated from today's runs and compared against the November copies rather than inherited.

**Human review.** No person has reviewed this app's Doc tab, its figures or this file. No person has checked the `out-diff.js` measures against an independent implementation.

## What this does not show

- **No observed flow anywhere.** The network is invented so the right answer is known. The bench shows that two models differ and that the report file cannot see the difference. It cannot show which model matches a real sewer, and with synthetic data that question is not well posed.
- **One invented network, plus five standard ones.** The OWA user models widen the census to weirs, pumps, storage and irregular channels, but six networks are still not a survey.
- **One network shape for the fault bench.** 4 basins, 17 conduits, 18 nodes, all `CIRCULAR`, all `DYNWAVE`. Nothing is stratified by pipe shape, routing method or network size, so no claim extends to a gothic section, a `KINWAVE` run or a thousand-node model.
- **Ten days, one rainfall pattern, four storms.** Every percentage here is a property of this experiment, not a constant of SWMM.
- **One machine, one engine build, one compile.** The byte-identical repeat run is evidence about this binary on this container. It is not a general claim about SWMM determinism across platforms.
- **Five chosen faults are not a survey.** They were picked because each is easy to introduce and hard to see, which is a different criterion from being representative of how models actually go wrong.
- **Conduits only.** The network contains no pumps, orifices, weirs or outlets, so the link comparison has never been exercised against them.
- **The motivating incident is a single case.** Variant 1 reproduces one real failure of an AI-written model writer. One case shows the failure mode exists; it says nothing about how often it happens.
- **The continuity error is blind; the report is not entirely blind.** The volume table does show external inflow falling to 0.0 and RDII falling from 5.016 to 2.508 ac-ft. Nothing flags either. Reading them as wrong requires arriving with an expectation, which nobody has on an inherited model. The page states this rather than overclaiming.
- **Test evidence reads 0** on the complexity index because the checks run in Python and Node harnesses outside the page, not because nothing was checked.


The new cases have their own limits. The analytical channels are steady, prismatic and rectangular, so they test the momentum balance and the boundary, not unsteady storage or pipes. Greenville's reference loses 5.71% of its water. Bellinge is one event and seven instruments, and the gauge-to-node mapping is ours, made by sensor name and gauge zero. The Simon decks were written to teach features, not to be typical networks, and five of the six have fewer than 60 links.

## How to reproduce

```bash
python3 genmodel.py                 # writes the 8 .inp files
python3 run.py                      # runs all 8 on EPA SWMM 5.2.4 via pyswmm
node out-diff.js base.out q1_noinflows.out --json   # and for each of the 5 variants
node tools/build.js                 # Doc tab + complexity + assembles the .html
node tools/builddocx.js             # the same essay as Word
node smoke.js                       # jsdom suite on the shipped file
```

Everything needed for the bench is in `quiet-failure-bench-repro.zip` (inp, rpt, out, input diffs, engine versions, `rerun.sh`); the OWA and engine-comparison inputs and scripts are in `quiet-failure-models.zip`. Confirm the two null controls are byte-identical before reading any other row: if they are not, the instrument is lying and every other figure is unreadable.

## Credits and licenses

- **Corinne Wiesner-Friedman** — the ten-test discipline this bench rests on and the `out-diff.js` comparison script, from her work on exact cross-section geometry for OpenSWMM 6. Tests used here: 3 (difference the `.out` instead of trusting continuity), 4 (null-effect controls), 5 (network census), 6 (noise floor before any ratio) and 10 (what this does not show). Not used: 1, 2 and 7 (geometry and solver-scheme tests; nothing here changes either), 8 (no embedded engine, so no parity contract) and 9 (faults are planted, so no defect register). Her rule, applied here: never let the engine's own quality number be the only evidence, because it is computed from the very model under test and so closes whether or not the model is right.
- **EPA SWMM 5.2.4** — public domain, US Environmental Protection Agency. **pyswmm** 2.2.0.
- **Raza Ali, M.Eng, P.Eng** — the question that prompted the build, on the opportunities and limitations of AI-assisted hydraulic modelling.
- **SWMM App Complexity Meter** (Robert Dickinson) — the analyzer and the HydroCouple baseline behind the complexity figure.
- sql.js is not used here. The page carries html2canvas 1.4.1 and gif.js 0.2.0 (both MIT) inside itself and loads them only when the GIF button is first used, so recording needs no network; if GIF encoding fails the recording is saved as WebM and the page says so.

## AI use

This page, its documents and the experiment behind them were built with Claude (Anthropic) under my direction, and the extent was substantial. Claude wrote the model generator, the variant definitions, the run harness, the series extraction, the figures, the single-file application and the first draft of the essay. I specified the experiment, chose which five faults to introduce, and decided what the results meant.

Two things are worth keeping apart. The engine runs are not AI output: EPA SWMM 5.2.4 produced every `.rpt` and `.out` file in this study, and the output comparison uses a pre-existing verified script that was run rather than rewritten. The prose, the layout and the framing are AI-written and edited by me.

There is a loop here worth naming rather than leaving implicit. Variant 1 reproduces a real failure by an AI-written SWMM model writer, caught by a code review. This page about that failure was also AI-written. That is not an irony, it is the working arrangement: the machine writes, the engine arbitrates, and a person decides what counts as acceptable. Remove the middle term and you have a very fluent model that nobody has checked.


For version 1.2.0 Claude also ran and scored the analytical channels, Greenville, Bellinge, the six training decks and the Session 80 pair, on EPA SWMM 5.2.4, swmm5-kw, OpenSWMM 6.0.0-alpha.4 and EXTRAN 4.4H, and wrote the analytical solution; those engines, not the AI, produced every run's numbers.

## Changes

`1.2.0 (2026-12-03, census added 2026-12-04)`
- Networks tab gains a baseline switch: score every engine against swmm5-kw kinematic wave (ef8765f), with the elements that differ most and those that stay the same, and a chart of each engine against kinematic wave on all six networks.
- New Networks tab: a map of each of the six networks coloured by NSE or KGE, per-element strip charts and median bar charts for node depth, link flow, link depth and link velocity.
- Kinematic wave rerun on swmm5-kw v1.2 (074276c); user2 and user5 now run with adverse conduits reversed.
- OpenSWMM 6.0.0-alpha.4 dynamic wave and finite volume run on all six networks against EPA 5.2.4.
- The five OWA user models (user1 to user5) run through the same changes: null controls byte-identical on all five, roughness quiet on all five, kinematic wave refused by three.
- All eight models rerun on EPA SWMM 5.2.4 via pyswmm 2.2.0: every continuity figure, volume and `.out` SHA-256 prefix reproduced the 1.1.0 build exactly.
- New Scores tab and Doc section: NSE and KGE for all 17 conduits and 18 nodes at every period, for the four quiet faults and three new routing variants (diffusion wave, full St. Venant, kinematic wave), with flooding hours from each `.rpt`.
- Tagline corrected to "Four look just as right in the report file": the report does catch the loud control.
- `gof.py`, `gof.json` and the three routing `.inp` files added to the models zip.
- Complexity index not remeasured for 1.2.0; the figures above are from 1.1.0.

`1.1.0 (2026-12-01)`
- Doc tab rebuilt to the current rules: "What is unique about this app", three sizes of summary with one figure in the one-page size, four opening questions answered at the end, a one-sentence summary under every heading, seven inline SVG figures, related topics, and a measured complexity box.
- Doc tab moved last, after About, and relabelled `Doc`.
- Doc tab and `.docx` now render from one source, `doc/essay.json`, instead of being written separately.
- This technical summary added, embedded in the page as `<script type="text/markdown" id="app-md">`, linked from the head and from the About tab.
- Related topics drawn from the second brain's entity pages: 88 distinct Netlify addresses across 293 entity pages; six chosen, each with a number from that app's own page. The build refuses to ship an address the repo does not name.
- Complexity index added, measured with the Meter's own analyzer rather than estimated.
- All eight engine runs and all five output comparisons rerun; every figure reproduced the November build exactly.

`1.0.0 (2026-11-07)`
- First build: five tabs, eight engine runs, the `.rpt`-against-`.out` bench, the evidence matrix, the three controls, CSV and GIF export.

### Worst element per run, with highlights and lowlights (added 2026-12-05)

The Scores tab shows the lowest element score for every network and change (any variable, NSE or KGE) as a grid, and every element as dots for one network. Each run carries one summary sentence. The sentences were written by Claude (AI) by rule from the per-element NSE on all four variables, the flooded-node counts and continuity; a 'quiet' lowlight means every link's flow scores at least 0.9 while another variable falls below 0.5.

| Network | Change | Kind | Summary |
|---|---|---|---|
| bench | Roughness x1.25 | lowlight | Quiet: every link's flow scores 0.931 or better, yet link velocity at C_B3_3 drops to ≤ −10. |
| bench | Routing step x4 | highlight | Close: flow ≥ 1.000 everywhere; the weakest variable is link velocity, 0.938 at C_B3_3. |
| bench | Diffusion wave | highlight | Close: flow ≥ 1.000 everywhere; the weakest variable is link velocity, 0.944 at C_B3_3. |
| bench | Kinematic wave (swmm5-kw) | lowlight | Quiet: every link's flow scores 0.956 or better, yet link velocity at C_B3_2 drops to ≤ −10. |
| bench | OpenSWMM 6 DW | highlight | Indistinguishable from the reference: every element scores 0.99 or better on all four variables. |
| bench | OpenSWMM 6 FV | lowlight | Quiet: every link's flow scores 0.905 or better, yet link velocity at C_B3_2 drops to ≤ −10. |
| user1 | Roughness x1.25 | lowlight | Flow mostly holds (median 0.977) but 5 links fall below 0.9, worst 35 at 0.779. Flooded nodes 13 → 16. |
| user1 | Routing step x4 | highlight | Close: flow ≥ 0.986 everywhere; the weakest variable is node depth, 0.954 at 01y43N. |
| user1 | Partial damping | highlight | Close: flow ≥ 0.990 everywhere; the weakest variable is node depth, 0.918 at 04y36. |
| user1 | Diffusion wave | highlight | Close: flow ≥ 0.982 everywhere; the weakest variable is node depth, 0.916 at 04y36. |
| user1 | Kinematic wave (swmm5-kw) | lowlight | Flow breaks at 43 (−1.280); 12 of 59 links fall below 0.9 while the median stays 0.966. Flooded nodes 13 → 26. Continuity 0.09% → −2.33%: the report does catch this one. |
| user1 | OpenSWMM 6 DW | highlight | Indistinguishable from the reference: every element scores 0.99 or better on all four variables. |
| user1 | OpenSWMM 6 FV | lowlight | Flow mostly holds (median 0.998) but 1 link falls below 0.9, worst 70 at 0.850. Flooded nodes 13 → 15. |
| user2 | Roughness x1.25 | lowlight | Flow breaks at WEIR14@TW07060-TW07050 (−9.153); 8 of 90 links fall below 0.9 while the median stays 0.986. |
| user2 | Routing step x4 | lowlight | Flow mostly holds (median 1.000) but 2 links fall below 0.9, worst TW01290 at 0.681. |
| user2 | Partial damping | lowlight | Flow breaks at TW01290 (−1.041); 6 of 90 links fall below 0.9 while the median stays 0.997. |
| user2 | Diffusion wave | lowlight | Flow breaks at TW01221 (−0.010); 5 of 90 links fall below 0.9 while the median stays 0.996. |
| user2 | Kinematic wave (swmm5-kw) | lowlight | Flow breaks at WEIR14@TW07060-TW07050 (−3.095); 73 of 90 links fall below 0.9 while the median stays 0.686. Flooded nodes 0 → 3. Continuity 0.28% → 15.41%: the report does catch this one. |
| user2 | OpenSWMM 6 DW | highlight | Indistinguishable from the reference: every element scores 0.99 or better on all four variables. |
| user2 | OpenSWMM 6 FV | lowlight | Flow breaks at WEIR3@TW01370-TW01357 (−3.484); 18 of 90 links fall below 0.9 while the median stays 0.959. |
| user3 | Roughness x1.25 | lowlight | Flow mostly holds (median 0.963) but 21 links fall below 0.9, worst SWELMRY at 0.711. Flooded nodes 36 → 37. |
| user3 | Routing step x4 | highlight | Indistinguishable from the reference: every element scores 0.99 or better on all four variables. |
| user3 | Partial damping | highlight | Close: flow ≥ 0.999 everywhere; the weakest variable is node depth, 0.988 at SCANOUT1. |
| user3 | Diffusion wave | highlight | Close: flow ≥ 0.969 everywhere; the weakest variable is node depth, 0.965 at CAUBSPS. |
| user3 | Kinematic wave (swmm5-kw) | lowlight | Flow breaks at CPAC75 (−3.798); 113 of 139 links fall below 0.9 while the median stays 0.763. Flooded nodes 36 → 81. Continuity −0.01% → −2.65%: the report does catch this one. |
| user3 | OpenSWMM 6 DW | lowlight | Flow mostly holds (median 0.999) but 4 links fall below 0.9, worst CHIGMAU at 0.734. Flooded nodes 36 → 34. |
| user3 | OpenSWMM 6 FV | lowlight | Flow breaks at SWELVIC (−0.843); 57 of 139 links fall below 0.9 while the median stays 0.911. Flooded nodes 36 → 48. |
| user4 | Roughness x1.25 | lowlight | Quiet: every link's flow scores 0.993 or better, yet link velocity at 23702011-23702010 drops to ≤ −10. |
| user4 | Routing step x4 | lowlight | Flow breaks at 23801003-23916026 (≤ −10); 30 of 204 links fall below 0.9 while the median stays 1.000. Flooded nodes 0 → 2. Continuity 0.05% → −468.07%: the report does catch this one. |
| user4 | Partial damping | lowlight | Quiet: every link's flow scores 0.996 or better, yet link velocity at 23916007-23916003 drops to ≤ −10. |
| user4 | Diffusion wave | lowlight | Quiet: every link's flow scores 0.996 or better, yet link velocity at 23916007-23916003 drops to ≤ −10. |
| user4 | Kinematic wave (swmm5-kw) | lowlight | Flow mostly holds (median 1.000) but 10 links fall below 0.9, worst 23809002-23808016 at 0.576. Flooded nodes 0 → 2. |
| user4 | OpenSWMM 6 DW | highlight | Indistinguishable from the reference: every element scores 0.99 or better on all four variables. |
| user4 | OpenSWMM 6 FV | lowlight | Flow breaks at 23811005-23811004 (≤ −10); 3 of 204 links fall below 0.9 while the median stays 1.000. |
| user5 | Roughness x1.25 | lowlight | Flow breaks at 789of (≤ −10); 73 of 258 links fall below 0.9 while the median stays 0.959. |
| user5 | Routing step x4 | lowlight | Flow breaks at LIB_1 (−2.272); 12 of 258 links fall below 0.9 while the median stays 1.000. |
| user5 | Partial damping | lowlight | Flow breaks at LIB_1 (−2.315); 21 of 258 links fall below 0.9 while the median stays 1.000. |
| user5 | Diffusion wave | lowlight | Flow breaks at LIB_3 (−0.710); 24 of 258 links fall below 0.9 while the median stays 0.999. |
| user5 | Kinematic wave (swmm5-kw) | lowlight | Flow breaks at 691chan (≤ −10); 126 of 258 links fall below 0.9 while the median stays 0.913. Flooded nodes 0 → 2. Continuity −2.35% → −0.67%: closer to zero, so the report would score it better. |
| user5 | OpenSWMM 6 DW | highlight | Close: flow ≥ 0.988 everywhere; the weakest variable is link velocity, 0.859 at LIB_6. |
| user5 | OpenSWMM 6 FV | lowlight | Flow breaks at 706chan (≤ −10); 59 of 258 links fall below 0.9 while the median stays 0.973. Continuity −2.35% → 0.00%: closer to zero, so the report would score it better. |

### Worst element as a time series (added 2026-12-05)

Scores tab, card 'The worst element as a graph'. For user1 to user5, each change and each of the four variables, the element with the lowest NSE and the element with the lowest KGE (unclamped, from score4.json) are plotted as time series: model as written on EPA 5.2.4 against the changed run, thinned to the minimum and maximum of each of 60 time slices. A lollipop chart above the plots puts the lowest NSE and lowest KGE side by side on an axis that is linear from 0 to 1 and logarithmic in (1 − score) below zero. Data: worst.json (built by worst.py). Worst by NSE and worst by KGE are often different elements; KGE is less punishing of a large bias at a low-variance element than NSE, so its minimum is usually higher. Example: on user4, link velocity in conduit 23916007-23916003 (1.88 ft long, 8 ft circular) scores NSE −341.7 under partial damping and −341.5 under diffusion wave, peaking at 64.8 ft/s against 13.3 ft/s as written.

### Review fixes (6 December 2026)

- Header and tab strip share one sticky container, so the tabs stay readable while scrolling.
- The Networks introduction names the active baseline (EPA 5.2.4 dynamic wave or swmm5-kw kinematic wave).
- Verdicts are two labelled questions: "Passed continuity and warning screen?" (|continuity| < 0.5%, no warnings or errors) and "Hydraulic differences detected?" (any element past a tenth of its own peak). The summaries now say four of five broken models passed the screen; the fifth, the loud control, was caught at 0.897%.
- "Instant" is now "reporting time" (5-minute series). A small peak change beside a large time-aligned gap is flagged as timing and shape, worth investigating.
- Investigation view: the depth differences in the Evidence table, the bench panel and the Scores tables, the flooding hours, the Scores headline and the bench elements in the Networks "most different" list are links. Each opens the element with the run's ten days (hourly), flooding intervals shaded from the .out at the 5-minute step, and every 5-minute value three hours either side of the largest difference. Data: inv.json, built by inv.py from the bench .out files, embedded gzip-compressed.
- Example: roughness x1.25 at B1-MH01, largest difference +13.27 ft on 2 March at 17:05 (0.729 ft as written, 14.000 ft changed, the manhole full). Hours flooded 2.92 -> 8.92 from the .out at the reporting step; the .rpt Node Flooding Summary, at the routing step, says 2.82 -> 8.81.
- `quiet-failure-bench-repro.zip` (20 MB): inp, rpt, out, input diffs, engine versions and commits, SHA-256 of every .out, `rerun.sh`. Rerun on 6 December 2026 in a fresh folder: all 13 .out files byte-identical, OpenSWMM 6 included.

### Solver tradeoffs: how far each method gets you (added 2026-12-06)

Five solvers ran the same six files: steady flow and kinematic wave on Bob Dickinson's swmm5-kw, EPA diffusion wave, and OpenSWMM 6 dynamic wave and finite volume. Each was scored against EPA SWMM 5.2.4 dynamic wave for five decisions: conveyance (links within flow NSE 0.9), peak flow, peak timing, surcharge (peak hydraulic grade line) and flooding. Two numbers answer the question of how far each method gets you. X is the share of steady flow's error that kinematic wave removes. Y is the share of kinematic wave's remaining error that the next solver removes.

On conveyance, kinematic wave raises the share of links within NSE 0.9 from 7.9 to 94.1 percent under steady flow to 18.7 to 100 percent. That is an X of 4 to 52 percent on the five OWA models and 100 percent on the bench. Any dynamic wave scheme removes nearly all that is left: EPA diffusion wave 81 to 100 percent of kinematic wave's remaining error, OpenSWMM 6 dynamic wave 96 to 100 percent. The second figure is a parity check, since both engines descend from the same code. Finite volume removes 49 to 92 percent.

The flooding decision is where kinematic wave buys least. On four of the six networks it removes none of steady flow's flooding error: it floods the same wrong manholes. On user4 it passes the flow screen on 194 of 204 links and still floods two manholes that EPA dynamic wave leaves dry. On user3, with pumps and storage, EPA dynamic wave floods 36 nodes, steady flow 88 and kinematic wave 81, 48 of them extra. OpenSWMM 6 dynamic wave floods 34 and finite volume 48. A method can get most of the way on flow and still change the flooding answer, because kinematic wave has no backwater and no pressurization.

Simpler is not always cheaper. On the networks that need junction splitting, loop iteration and reversed conduits, kinematic wave ran slower than EPA dynamic wave: 3.56 s against 1.25 s on user2 and 21.3 s against 8.69 s on user5. OpenSWMM 6 finite volume ran 5 to 159 times longer than EPA dynamic wave. Finite volume is also worse than kinematic wave on surcharge on three networks (Y of −354, −441 and −49 percent on the bench, user4 and user5), because it lets heads rise above the rim instead of flooding and reports zero depth at headwater manholes, so part of that gap is a difference of definition.

All of this is agreement with EPA dynamic wave, not accuracy. The Solver tradeoffs tab shows every decision, network and run time in one table, with X, Y and the flooded nodes on the same row.

Reference: EPA SWMM 5.2.4 dynamic wave on the same file. Steady flow and kinematic wave on swmm5-kw (KWSPLIT=1 KWLOOP=1, KWREVERSE=1 on user2 and user5). X = (steady error - KW error) / steady error. Y = (KW error - solver error) / KW error; negative means the error grew. Data: tradeoff.json, built by tradeoff.py; run times from timing.sh (native builds, median of 3, one run for FV).

**Conveyance (% links failing flow NSE 0.9)**

| Network | Steady | KW | X | EPA diffusion | Y | OpenSWMM 6 DW | Y | OpenSWMM 6 FV | Y |
|---|---|---|---|---|---|---|---|---|---|
| bench | 76.5 | 0 | 100% | 0 | — | 0 | — | 0 | — |
| user1 | 42.4 | 20.3 | 52% | 0 | 100% | 0 | 100% | 1.7 | 92% |
| user2 | 84.4 | 81.1 | 4% | 5.6 | 93% | 0 | 100% | 20 | 75% |
| user3 | 92.1 | 81.3 | 12% | 0 | 100% | 2.9 | 96% | 41.7 | 49% |
| user4 | 5.9 | 4.9 | 17% | 0 | 100% | 0 | 100% | 1.5 | 69% |
| user5 | 65.9 | 48.8 | 26% | 9.3 | 81% | 0 | 100% | 22.9 | 53% |

**Peak flow (median % error)**

| Network | Steady | KW | X | EPA diffusion | Y | OpenSWMM 6 DW | Y | OpenSWMM 6 FV | Y |
|---|---|---|---|---|---|---|---|---|---|
| bench | 5.18 | 3.41 | 34% | 0.06 | 98% | 0 | 100% | 3.95 | -16% |
| user1 | 18.2 | 15.5 | 15% | 1.8 | 88% | 0.04 | 100% | 2.19 | 86% |
| user2 | 17.2 | 16.8 | 2% | 2.37 | 86% | 0.04 | 100% | 15.2 | 9% |
| user3 | 28.9 | 28 | 3% | 0.59 | 98% | 0.18 | 99% | 16.1 | 42% |
| user4 | 3.74 | 0.49 | 87% | 0.05 | 90% | 0.04 | 92% | 0.74 | -51% |
| user5 | 14.9 | 10 | 33% | 1.13 | 89% | 0.09 | 99% | 5.21 | 48% |

**Peak timing (median shift, min)**

| Network | Steady | KW | X | EPA diffusion | Y | OpenSWMM 6 DW | Y | OpenSWMM 6 FV | Y |
|---|---|---|---|---|---|---|---|---|---|
| bench | 90 | 25 | 72% | 0 | 100% | 0 | 100% | 15 | 40% |
| user1 | 4 | 2 | 50% | 0 | 100% | 0 | 100% | 1 | 50% |
| user2 | 10 | 15 | -50% | 0 | 100% | 0 | 100% | 5 | 67% |
| user3 | 14 | 16 | -14% | 0 | 100% | 0 | 100% | 4 | 75% |
| user4 | 0 | 0 | — | 0 | — | 0 | — | 0 | — |
| user5 | 10 | 5 | 50% | 0 | 100% | 0 | 100% | 2 | 60% |

**Surcharge (median peak HGL error, file length unit)**

| Network | Steady | KW | X | EPA diffusion | Y | OpenSWMM 6 DW | Y | OpenSWMM 6 FV | Y |
|---|---|---|---|---|---|---|---|---|---|
| bench | 0.04 | 0.041 | -3% | 0 | 100% | 0 | 100% | 0.186 | -354% |
| user1 | 0.256 | 0.251 | 2% | 0.012 | 95% | 0 | 100% | 0.138 | 45% |
| user2 | 1.15 | 0.806 | 30% | 0.155 | 81% | 0.004 | 100% | 0.752 | 7% |
| user3 | 1.31 | 1.02 | 22% | 0.005 | 100% | 0.001 | 100% | 0.57 | 44% |
| user4 | 0.043 | 0.032 | 26% | 0.001 | 97% | 0 | 100% | 0.173 | -441% |
| user5 | 0.22 | 0.19 | 14% | 0.009 | 95% | 0.002 | 99% | 0.283 | -49% |

**Flooding (nodes missed + extra)**

| Network | Steady | KW | X | EPA diffusion | Y | OpenSWMM 6 DW | Y | OpenSWMM 6 FV | Y |
|---|---|---|---|---|---|---|---|---|---|
| bench | 2 | 2 | 0% | 0 | 100% | 0 | 100% | 1 | 50% |
| user1 | 19 | 19 | 0% | 0 | 100% | 0 | 100% | 2 | 89% |
| user2 | 4 | 3 | 25% | 0 | 100% | 0 | 100% | 0 | 100% |
| user3 | 58 | 51 | 12% | 0 | 100% | 2 | 96% | 12 | 76% |
| user4 | 2 | 2 | 0% | 0 | 100% | 0 | 100% | 0 | 100% |
| user5 | 2 | 2 | 0% | 0 | 100% | 0 | 100% | 0 | 100% |

**Flooded nodes (0.1 h or more) and run time, s**

| Network | EPA DW | Steady | KW | OpenSWMM 6 DW | OpenSWMM 6 FV | t EPA DW | t steady | t KW | t diffusion | t 6 DW | t 6 FV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bench | 1 | 3 | 3 | 1 | 0 | 0.43 | 0.27 | 0.38 | 0.42 | 0.62 | 2.7 |
| user1 | 13 | 26 | 26 | 13 | 15 | 0.34 | 0.22 | 0.31 | 0.34 | 0.33 | 1.7 |
| user2 | 0 | 4 | 3 | 0 | 0 | 1.25 | 3.02 | 3.56 | 1.34 | 1.78 | 198.6 |
| user3 | 36 | 88 | 81 | 34 | 48 | 3.58 | 2.75 | 3.85 | 3.71 | 4.86 | 17.9 |
| user4 | 0 | 2 | 2 | 0 | 0 | 2.84 | 1.84 | 3.02 | 2.67 | 3.13 | 36.5 |
| user5 | 0 | 2 | 2 | 0 | 0 | 8.69 | 17.25 | 21.25 | 8.65 | 10.46 | 153.4 |

### A second reference: the OWA EXTRAN manual examples and EXTRAN 4.4H (added 2026-12-06)

Every score so far used EPA SWMM 5.2.4 dynamic wave as the reference, and OpenSWMM 6 descends from the same code, so a high score meant agreement with one lineage. The EXTRAN manual examples give a second reference. The OWA regression suite holds eleven of them converted to SWMM5 (a basic pipe system, a tide gate, a sump orifice, a weir, storage with a side orifice, off-line and in-line pump stations, every conduit shape, a metric detention pond and three-point pump curves), and the original input decks survive in the SWMM 4 example set. EXTRAN 4.4H, the 2004 CDM/OSU Fortran that Wayne Huber, Chuck Moore and Bob Dickinson maintained, was built here with gfortran from the WCH_2004_SWMM44H repository and run on those decks. It shares no code with EPA SWMM 5 and uses a different surcharge algorithm.

The two codes agree on 8 of the 11 examples: median link-flow NSE 0.985 to 0.999, with every link or all but one at 0.9 or better. They part on the pumps. On the off-line pump station (example 6) only 6 of 11 links agree, and the head upstream of the wet well differs by up to 13 ft; on the three-point pump curves (example 10) only 3 of 6 links agree and the median is 0.48. The hot-start build of example 8 agrees on 2 of 3 links. Pumps were on the list of edge cases where engines differ, and the second code finds them without being told where to look.

The ranking of solvers survives the change of reference. Scored against EXTRAN 4.4H, kinematic wave clears flow NSE 0.9 on 0 to 100 percent of links (44 percent on the basic pipe system against 67 percent when EPA is the reference), steady flow stays lowest, and EPA diffusion wave and OpenSWMM 6 dynamic wave stay on top. One result reverses: on both pump examples OpenSWMM 6 finite volume agrees with EXTRAN better than EPA dynamic wave does (9 of 11 links against 8 of 11, and 5 of 6 against 3 of 6). With six to eleven links a single link moves those shares by 9 to 17 points, so that is a lead to follow, not a finding.

The rebuilt EXTRAN also passes a historical check. Rerun on Example 1, it reproduces the maximum depths printed in the 1988 EXTRAN User's Manual within 0.15 ft at all ten junctions and its maximum flows within 5 percent at eight of nine conduits; the exception is conduit 8060, where 4.4H prints a 67.6 cfs spike against 44.2 in the manual and 43.7 from EPA SWMM 5.2.4. EPA 5.2.4 is within 0.64 ft and 12 percent of the same printed values. The manual numbers come from an OCR of the scanned page, and four readings are marked as doubtful.

The EXTRAN examples are now in the Scores, Networks and Solver tradeoffs tabs. In the Solver tradeoffs tab the Reference selector switches between EPA dynamic wave and EXTRAN 4.4H.

Inputs: pyswmm/swmm-nrtestsuite public/extran (commit e609fdbb), REPORT_STEP set to four routing steps in every file. EXTRAN 4.4H: SWMMEnablement/WCH_2004_SWMM44H built with gfortran 13.3, run on EXAM1-10.DAT and EX8HOT.DAT from SWMMBobSWMM6/1729-SWMM5-Models-2030/january5_2003_examples, normalised by norm.py. EXTRAN output is interpolated from its 20 s step to each SWMM5 reporting time; heads are compared. Nodes left out of the EXTRAN head comparison: extran3 82309 (sump lowered in the deck, orifice in SWMM5), extran6 82310 (off-line pump wet well on its own datum).

| Example | Links | EPA continuity % | EXTRAN 4.4H continuity % | EXTRAN vs EPA: flow NSE median | lowest | links >= 0.9 | KW vs EPA, % links >= 0.9 | KW vs EXTRAN | 6 FV vs EPA | 6 FV vs EXTRAN | EPA vs EXTRAN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| extran1 | 9 | 0.011 | 0.06 | 0.995 | 0.957 | 9 of 9 | 66.7 | 44.4 | 77.8 | 88.9 | 100.0 |
| extran2 | 9 | -4.052 | -8.88 | 0.995 | 0.956 | 9 of 9 | 66.7 | 44.4 | 77.8 | 88.9 | 100.0 |
| extran3 | 10 | 0.085 | 0.23 | 0.996 | 0.994 | 10 of 10 | 100.0 | 100.0 | 70.0 | 70.0 | 100.0 |
| extran4 | 10 | 0.02 | 0.1 | 0.995 | 0.969 | 10 of 10 | 70.0 | 60.0 | 60.0 | 60.0 | 100.0 |
| extran5 | 10 | -0.205 | 0.32 | 0.991 | 0.821 | 9 of 10 | 60.0 | 60.0 | 40.0 | 40.0 | 90.0 |
| extran6 | 11 | -0.054 | -0.02 | 0.964 | -0.363 | 6 of 11 | 63.6 | 45.5 | 45.5 | 81.8 | 72.7 |
| extran7 | 10 | 0.05 | -5.28 | 0.989 | 0.880 | 9 of 10 | refused | refused | 60.0 | 60.0 | 90.0 |
| extran8a | 9 | -0.982 | 2.2 | 0.985 | -1.820 | 2 of 3 | 0.0 | 0.0 | 0.0 | 0.0 | 66.7 |
| extran8b | 9 | -0.383 | -0.03 | 0.999 | 0.954 | 9 of 9 | 77.8 | 77.8 | 88.9 | 100.0 | 100.0 |
| extran9 | 1 | 0.688 | -0.1 | 0.997 | 0.997 | 1 of 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| extran10 | 6 | 0.131 | -0.12 | 0.477 | -2.506 | 3 of 6 | 0.0 | 0.0 | 66.7 | 83.3 | 50.0 |

**Example 1 against the 1988 manual (Table 3-2, OCR; ? = doubtful reading)**

| Quantity | Element | 1988 manual | EXTRAN 4.4H rerun | EPA SWMM 5.2.4 |
|---|---|---|---|---|
| max depth, ft | 80408 | 13.4 | 13.4 | 13.4 |
| max depth, ft | 80608 | 16.7 | 16.7 | 16.7 |
| max depth, ft | 81009 | 3.36 | 3.33 | 2.85 |
| max depth, ft | 81309 | 3.55 | 3.51 | 3.1 |
| max depth, ft | 82309 ? | 21.68 | 21.53 | 22.32 |
| max depth, ft | 10208 | 2.51 | 2.54 | 2.53 |
| max depth, ft | 10309 | 2.84 | 2.88 | 2.76 |
| max depth, ft | 15009 | 2.51 | 2.5 | 2.45 |
| max depth, ft | 16009 ? | 2.95 | 2.99 | 2.95 |
| max depth, ft | 16109 | 3.01 | 2.97 | 2.96 |
| max flow, cfs | 8040 | 51.0 | 50.7 | 46.4 |
| max flow, cfs | 8060 ? | 44.2 | 67.6 | 43.7 |
| max flow, cfs | 8100 | 61.1 | 60.6 | 53.8 |
| max flow, cfs | 8130 | 54.9 | 54.6 | 51.0 |
| max flow, cfs | 1030 | 120.0 | 124.0 | 122.4 |
| max flow, cfs | 1570 ? | 51.1 | 52.4 | 50.5 |
| max flow, cfs | 1600 | 72.7 | 72.1 | 72.0 |
| max flow, cfs | 1630 | 121.0 | 124.0 | 122.4 |
| max flow, cfs | 1602 | 68.7 | 72.0 | 72.0 |
| minutes flooded | 80408 | 1.3 | 1.0 | 0 |
| minutes flooded | 80608 | 149.0 | 146.7 | 144.6 |

### Review fixes, second round (2026-12-06)

- The tradeoff scorer now takes a results folder (`tradeoff.py <runs_dir> <out.json>`) and pairs every series with the reference by timestamp; unmatched periods are dropped and counted. On user1 and user5 kinematic wave and steady flow miss one reference period each; no other run drops any.
- Each solver cell in the Solver tradeoffs table carries the run's own continuity error, red at 1% or more, beside X and Y.
- New decisions: worst-node peak HGL error (with the node) and rim exceedances missed plus extra.
- quiet-failure-networks-repro.zip (76 MB): every run behind the tab, the scorers and rerun.sh; the rebuild on 6 December 2026 matched the published numbers exactly.

### New cases and export verification (added 2026-12-06)

Two analytical channels, Greenville, Bellinge and six EPA training decks give the solver question references other than one engine, and Session 80 shows an export that loses four fifths of the rain without an error.

Until now every score in this app measured agreement with EPA SWMM 5.2.4 dynamic wave, or with EXTRAN 4.4H for the manual examples. That answers how close a cheaper solver comes to a trusted one. It does not answer how close any of them comes to the truth, and it hides the case where the trusted one is itself in trouble. So the Solver tradeoffs tab now has a third group, New cases, and every row in it states its reference, the tolerance it is scored against and whether each run completed. There are three kinds of reference: exact (an analytical solution), engine (EPA dynamic wave, flagged in red when its own continuity error is 1% or more) and measured (the Bellinge gauges).

Share of links (channel stations) inside the tolerance; tolerance is link-flow NSE ≥ 0.9 against EPA SWMM 5.2.4 dynamic wave, or channel depth within 2% or 1 cm of the analytical profile.

| Case | Reference | Ref. continuity | Steady | Kinematic | Diffusion | OpenSWMM 6 DW | OpenSWMM 6 FV |
|---|---|---|---|---|---|---|---|
| Channel: uniform flow (control) | Analytical | exact | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Channel: M1 backwater | Analytical | exact | 50.0% | 50.0% | 100.0% | 100.0% | 100.0% |
| Greenville SI, full model | EPA SWMM 5.2.4 dynamic wave | +5.71% (flag) | 22.7% | 43.3% | 95.9% | refused | refused |
| Greenville SI, imposed inflows | EPA SWMM 5.2.4 dynamic wave | +5.66% (flag) | 23.2% | 43.2% | 96.8% | refused | refused |
| Bellinge, 31 Aug 2015, full model | EPA SWMM 5.2.4 dynamic wave (the gauges are scored in their own card below) | +0.58% | refused | refused | 96.5% | 99.0% | 84.3% |
| Simon 42: uphill example (adverse conduits) | EPA SWMM 5.2.4 dynamic wave | -0.01% | 0.0% | 0.0% | 100.0% | 100.0% | 100.0% |
| Simon 44: all culverts | EPA SWMM 5.2.4 dynamic wave | +0.02% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Simon 46: TunnelMH (SLOT surcharge) | EPA SWMM 5.2.4 dynamic wave | -0.25% | 0.0% | 0.0% | 100.0% | 66.7% | 66.7% |
| Simon 51: many flow splits | EPA SWMM 5.2.4 dynamic wave | +0.03% | 14.3% | 14.3% | 57.1% | 100.0% | 4.8% |
| Simon 61: cycling pumps | EPA SWMM 5.2.4 dynamic wave | -0.65% | 23.7% | 71.2% | 98.3% | 100.0% | 67.8% |
| Simon 65: all outfall types | EPA SWMM 5.2.4 dynamic wave | -0.25% | 80.0% | 80.0% | 100.0% | 100.0% | 80.0% |

The two analytical cases are scored on depth, not on link flow, and have their own decision in the tab. They are a 6 km rectangular channel, 5 m wide, Manning's n 0.03, bed slope 0.001, carrying 10 m³/s through 60 reaches of 100 m. In the first the channel runs at normal depth, 1.8293 m from Manning's equation, and every engine lands within 0.2 mm of it except OpenSWMM 6 finite volume at 19 mm, still inside the 2% tolerance. That is the control. In the second the downstream depth is held at 3.0 m, so the water backs up into a gradually varied profile, integrated here with fourth-order Runge-Kutta until halving the step changed nothing past 2×10⁻¹⁴ m. EPA dynamic wave and OpenSWMM 6 dynamic wave reproduce it within 0.4 mm, diffusion wave within 14.7 mm, finite volume within 21 mm. Kinematic wave and steady flow are 1.097 m low at the downstream end and miss the tolerance at 30 of the 60 stations, because neither can see a downstream boundary at all. Their reports read −0.591% and 0.000% continuity, no warnings.

Greenville is the InfoSWMM training network in its all-features SI form: 172 nodes, 235 links, 30 subcatchments, five pumps under control rules. Its EPA dynamic wave reference loses 5.71% of its water, so the row carries a red flag and every score in it is agreement with a doubtful answer. OpenSWMM 6 refuses the file outright (ERROR 119: link 1307, a vertical ellipse, has a zero second dimension). Of the rest, diffusion wave matches 95.9% of links, kinematic wave 43.3% and steady flow 22.7%. PUMP-15 starts 168 times in the reference, 171 under diffusion wave (median shift 2 minutes) and once under kinematic wave. The worst peak HGL error is 2.12 m, at JCT-148, for both kinematic and steady; diffusion wave is within 0.02 m. Nothing floods in any run, because the model's relief twins carry the surcharge. Run again with every node's inflow imposed from the reference, so hydrology is identical by construction, the numbers barely move (43.2%, 23.2%, 96.8%): the gap is hydraulic.

Bellinge is a real Danish catchment with a public sensor record. The event modelled here is the storm of 31 August 2015, about 24 to 29 mm in two hours. EPA dynamic wave runs it in 99 s with +0.584% continuity and floods 20 nodes. Kinematic wave and steady flow are refused, by stock 5.2.4 and by swmm5-kw alike, because two pumps leave the wet well at G70F11P and swmm5-kw splits conduits and regulators, not pumps. Against EPA dynamic wave, diffusion wave matches 96.5% of links and OpenSWMM 6 dynamic wave 99.0%; both flood the same 20 nodes, and the pumps start 204 and 206 times against 205. OpenSWMM 6 finite volume takes 2,130 s, 21 times as long, matches 84.3% of links, floods 29 nodes (the 20 plus 9 more) and starts the pumps 317 times.

Then the gauges. Six level sensors and one pump flow meter from the cleaned Bellinge record, minute by minute over the same 30 hours, against each engine. The best fit is the pump sump G71F68Y: Nash-Sutcliffe 0.83, peak 0.27 m low and 24 minutes late. The gauge at G71F090 scores 0.74, peak within 6 cm. The other pump sump, G80F13P, is the worst: the model peaks 2.00 m below the gauge and 83 minutes early. The pump G71F68Yp1 moves 4,010 m³ in the model against 2,572 m³ measured, and starts 9 times against 6. And EPA dynamic wave, diffusion wave and OpenSWMM 6 dynamic wave barely differ from each other: across all seven instruments their Nash-Sutcliffe scores are within 0.11 and their peaks within 4 mm, while the model and the gauges are up to 2 m apart. Finite volume moves a few scores both ways (0.72 instead of 0.83 at G71F68Y, 0.76 instead of 0.74 at G71F090) and is the only engine to start G71F68Yp1 the measured 6 times, yet its pump-flow Nash-Sutcliffe falls to −0.27. On this event the choice among dynamic solvers is not what limits the answer; the model is.

Bellinge gauges, 31 Aug 06:00 to 1 Sep 12:00 2015, 1-minute data (peak error is model minus gauge; positive shift = model later):

| Gauge | Model element | Minutes paired | EPA DW | Diffusion | OpenSWMM 6 DW | OpenSWMM 6 FV |
|---|---|---|---|---|---|---|
| G71F04R_Level2 | G71F090 | 1800 of 1800 | NSE 0.74, peak -0.06 m, +10 min | NSE 0.74, peak -0.06 m, +11 min | NSE 0.74, peak -0.06 m, +10 min | NSE 0.76, peak -0.07 m, +10 min |
| G71F05R_LevelInlet | G72K020 | 1800 of 1800 | NSE -2.52, peak -0.07 m, +13 min | NSE -2.55, peak -0.08 m, +13 min | NSE -2.52, peak -0.07 m, +13 min | NSE -2.37, peak -0.07 m, +13 min |
| G71F05R_LevelBasin | G71F05R_skyl | 1800 of 1800 | NSE 0.24, peak +0.19 m, -26 min | NSE 0.34, peak +0.19 m, -26 min | NSE 0.24, peak +0.19 m, -26 min | NSE 0.09, peak +0.19 m, -26 min |
| G71F06R_LevelInlet | G71F06R | 1800 of 1800 | NSE 0.45, peak +0.01 m, -25 min | NSE 0.46, peak +0.01 m, -25 min | NSE 0.45, peak +0.01 m, -25 min | NSE 0.45, peak +0.03 m, -33 min |
| G71F68Y_LevelPS | G71F68Y | 1800 of 1800 | NSE 0.83, peak -0.27 m, +24 min | NSE 0.83, peak -0.27 m, +24 min | NSE 0.83, peak -0.27 m, +24 min | NSE 0.72, peak -0.21 m, +8 min |
| G80F13P_LevelPS | G80F13P | 1798 of 1800 | NSE -0.13, peak -2.00 m, -83 min | NSE -0.13, peak -2.00 m, -83 min | NSE -0.13, peak -2.00 m, -83 min | NSE -0.13, peak -2.07 m, +41 min |
| G71F68Yp1 | G71F68Yp1 | 1778 of 1800 | NSE 0.05, peak +0.003 m³/s, -152 min, 4010 vs 2572 m³, 9 vs 6 starts | NSE 0.05, peak +0.003 m³/s, -152 min, 4003 vs 2572 m³, 9 vs 6 starts | NSE 0.05, peak +0.003 m³/s, -152 min, 4010 vs 2572 m³, 9 vs 6 starts | NSE -0.27, peak +0.003 m³/s, -159 min, 3601 vs 2572 m³, 6 vs 6 starts |

Six decks from the Simon EPA training set test the edges. On All Culverts (44) every solver matches every link: there is nothing for a cheaper method to get wrong. Uphill (42) is refused by stock kinematic wave (ERROR 115, adverse slope); swmm5-kw runs it with the conduits reversed and gets no link right, while diffusion and OpenSWMM 6 dynamic wave get all of them. TunnelMH (46) is the loud one: kinematic wave loses 21.77% of its water and steady flow 22.11%. Many Flow Splits (51) is the hard one: diffusion wave matches 57.1% of links, kinematic wave 14.3% and finite volume 4.8%. On Cycling Pumps (61) kinematic wave starts the pumps 1,132 times against 1,113, and finite volume only 82 times, a median 84.5 minutes late. All Outfall Types (65) is refused by stock kinematic wave (ERROR 133) and runs at 80% under swmm5-kw. Every run that was not refused completed, with at most two warnings.

Session 80 is a different kind of test. It is the same network exported from InfoWorks ICM and back. The export runs without an error and reports +0.133% continuity, which nobody would question. It also receives 0.257 in of rain instead of 1.283 in, a fifth, and its outfall peaks at 30.25 cfs instead of 172.10. The export wrote GAGE1's recording interval as 1 minute against a 5-minute intensity series, so each value is applied for one minute in five. EPA SWMM 5.2.4 says so, once, as WARNING 09. Change that one field to 00:05 and the export reproduces the original to the third decimal: 1.283 in, 172.11 cfs, +0.056%. The archived reports from the training set show the same numbers. It is the Quiet Failure bench again, found in the wild: a warning, not an error, and a continuity figure that improves nothing but confidence.

What the new cases add up to is this. Against an exact answer, the dynamic wave codes are exact to a fraction of a millimetre, diffusion wave to centimetres, and kinematic wave and steady flow are wrong by a metre wherever the downstream end controls. Against an engine, the ranking from the OWA networks holds: diffusion wave and OpenSWMM 6 dynamic wave on top, finite volume uneven, kinematic and steady last and often refused. And in both settings the runs that were furthest off reported clean continuity.

### QA report tab (added 2026-12-06)

The QA report tab writes a report in the format Lewis Rossman used for EPA's SWMM 5 quality assurance report (EPA/600/R-06/097, 2006) for any run you load: the network described from its .inp, how it was run, the runoff and flow routing continuity tables from the .rpt, and from the .out the peak flow of every conduit and the maximum water elevation of every node plotted run against run, hydrographs at locations chosen by rule (the largest peak, the three conduits whose peaks differ most, the two nodes whose levels differ most), a table of the largest differences, Nash-Sutcliffe (NSE) and Kling-Gupta (KGE) scores of run B against run A for the flow in every conduit and the depth at every node (median, lowest, share at 0.9 or better, and the nodes ranked lowest first), and a finding made of three separate tests (peak flows, the largest depth difference at the same reporting time, and flooding), with an overall verdict of agreement only when all three pass, because matching peaks can hide a node that is metres apart at the same instant. Every model behind the app is built in with its outputs (228 runs on up to six engines, 199 comparisons, from the bench to Bellinge), so a report is two menu choices away: pick a model, run A and run B, or leave run B empty for a single-run report. Your own .inp, .rpt and .out files work the same way. It prints, saves as HTML and exports every comparison as CSV, and the files never leave the browser. Its .out reader returned the same values as swmm-toolkit 0.17.0 on EPA SWMM 5.2.4 and OpenSWMM 6 files, and the rerun kit reproduced 288 of 288 published new-case numbers.

The report now ends with a section that graphs every element: the flow and the depth in every link (conduits, pumps, orifices, weirs and outlets) and the depth at every node, run A solid against run B dashed, each graph captioned with its NSE and KGE. You set how many graphs of each kind to show, ranked worst fit first, largest first or by name, with a name filter; the same limit decides how many go into the report's .docx, which carries the whole report (text, tables, Rossman's figures and the element graphs) and is written in the browser. For loaded files the graphs use every reporting period; for the bundled runs they come from per-model data files (qa-data/, 11.7 MB compressed) cut into at most 200 time buckets per run, each keeping its largest-magnitude value so every peak survives. Writing this section turned up a reader bug, fixed: link and node type codes in the .out were read as floats instead of integers, so every non-conduit link carried a meaningless type number. Conduits were still told apart correctly (type 0 reads the same either way), so no published number changed. The report also opens with a map of the network drawn from the .inp coordinates (with subcatchment outlines where the .inp has them): links coloured by flow NSE and nodes by depth NSE of run B against run A, or link width by peak flow for a single run. Clicking an element on the map shows its graphs. Every node and link is graphed by default; Bellinge's 3,108 graphs draw as they scroll into view. Any run can now be run A, and any other run can be run B: the comparisons against the reference run are bundled in the page, and every other pair (1,597 of them) is computed the same way at full resolution and stored in qa-pairs/<model>.txt, loaded on demand. The all-runs report works from any run A. A comparison is not symmetric: peak differences are percentages of run A, and NSE measures run B against run A's variation, so kinematic wave against dynamic wave on OWA user1 gives a median peak difference of 18.3%, and dynamic wave against kinematic wave 15.5%. Subcatchments are now compared too. The .out reader gained a subcatchment accessor (runoff is variable 4; peaks checked against the .rpt Subcatchment Runoff Summary for OWA user1). Every report with subcatchments adds a peak-runoff figure in section 3, runoff NSE, KGE, RMSE and PBIAS in section 6, subcatchments coloured by runoff NSE on the map, and every subcatchment's runoff graphed first in the last section. A bar chart in section 6 shows, for each variable, the share of elements with NSE of 0.9 or better, 0.5 to 0.9 and below 0.5; the all-runs report draws the same chart for every run. On the bundled models the runoff agrees almost exactly between engines (median runoff NSE 1.000; SWMM 6 peaks differ by at most 2.6% on Bellinge), so the differences the report finds start in the routing. A run-B choice of "All runs, one report" (offered when run A is the reference run) writes one report for the model against every other bundled run: a run table, the map coloured by each element's lowest NSE among the runs, two summary tables (how far each run is from A, and goodness of fit), continuity tables side by side, and every link and node graphed with all runs overlaid, one dashed colour per run and a line of NSE, KGE, RMSE, PBIAS and peak per run. Any comparison where a run stopped with an engine error, wrote no results, or shares no reporting time with run A is now reported as "Comparison unavailable" with the engine's error text, and nothing else is computed from it: no peaks, depths, flooding, scores, map colours, graphs or export rows. Before this check, stock EPA kinematic wave on EXTRAN example 7 (ERROR 133, zero paired times) produced "Water depths agree", a 1e+30 ft depth difference and zero flooded nodes from an empty output. Goodness of fit now also reports RMSE in real units (m³/s for flow, m for depth) and percent bias (PBIAS) on flow, as Moriasi et al. (2007) recommend alongside NSE; RSR is not added because NSE = 1 − RSR². Every graph carries all four measures and the two peaks (run A, run B and their difference). The number of graphs per kind is set either in the box beside Write the report (blank means all) or in the box at the top of the last section; the two stay in step.

### Release fixes (6 December 2026, evening)

- Mobile: nothing widens the page at 320, 375, 414, 768, 1024 or 1440 px (checked on every tab and with a QA report open: scrollWidth equals clientWidth); selects and flex rows shrink, wide tables scroll inside their cards, the onboarding panel is sized to the screen with a sticky Close row and a corner close button, touch targets are at least 44 px on touch screens, and the tab strip keeps the active tab in view. No overflow is hidden to get there.
- Shareable views: the tab and every selector on it are kept in the address (for example `#tab=trade&tr-g=new&tr-d=depth`), Back and Forward work, and a QA report link such as `#tab=qa&qa-net=session80&qa-ra=orig&qa-rb=exported_fix` writes the report when opened.
- Make a GIF carries html2canvas 1.4.1 and gif.js 0.2.0 inside the page and loads them on first use; if GIF encoding fails it says so and saves WebM.
- Tabs grouped as Start, Explore, and Use and verify. One valid HTML document (the page had been wrapped in a second one). Open Graph and Twitter preview tags with quiet-failure-og.png. The bundled QA runs unpack only when the QA tab is first opened.
- QA report finding: three separate tests, overall agreement only when all three pass.
- Reading: body text raised to 16 px (boxes 14.5 px, small print 13.5 px, tables 13.5 px), and the long method paragraphs on Evidence, Scores, Solver tradeoffs and QA report now show their first sentence with the rest behind labelled disclosures (How X and Y are calculated, What this comparison does not establish, Engine and reproduction details, and so on). Nothing was removed.
- QA report: graphs of every link's flow and depth and every node's depth, with a user-set limit per kind, and a .docx export of the whole report. The .out reader's link and node type codes are now read as integers.
- QA report: a goodness-of-fit section with NSE and KGE for every conduit flow and every node depth, a node table ranked by depth NSE, NSE and KGE columns in the conduit table, and both scores for every element in the CSV. On the bench roughness case the figures match the Scores tab exactly (flow NSE median 0.963, lowest 0.931; depth NSE median 0.454, lowest −7.03).
