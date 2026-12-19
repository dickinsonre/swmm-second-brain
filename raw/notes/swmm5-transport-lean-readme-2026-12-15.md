# swmm5-transport-lean

The SWMM4 Transport conduit step in swmm5-transport (`FLOW_ROUTING TRANSPORT`,
[SWMMBobSWMM6/swmm5-transport](https://github.com/SWMMBobSWMM6/swmm5-transport) v0.1,
`src/solver/tranrout.c`), written down in Lean 4 and checked against the compiled engine step by step.
Companion to [Swmm4-lean](https://github.com/SWMMBobSWMM6/Swmm4-lean), which does the same for the
Fortran it follows (`ROUTE.FOR`, `TRANS.FOR`). Core Lean 4.24.0 only (no Mathlib); exact rationals.

**What it found.** The checker ran on 3,756,781 conduit steps from 11 test cases and 47 corpus
models. Every step matched the Lean definitions, and 98,615 runs of steps showed exactly the gap
`Measure.run_gap` predicts. In 52 of the 57 runs it could compare in full, the run's routing continuity error is the water
made or lost by Transport's own no-root rules, within the report's rounding. Rule -3 (no root, outflow set to
zero) made water on all 11 test cases. Transport has the same rule in SWMM 4.4H (`Swmm4-lean`,
Stage 21), so this is Transport's error, carried over faithfully, and not a porting defect.

## Lean (`SwmmTransport/`)

| File | What it covers | Main theorems |
| --- | --- | --- |
| `FullFlow.lean` | the head-slope pass (`tranrout.c` 290-307, `ROUTE.FOR`) | `wslope_ge`, `qnew_ge`, `relax_ge`, `relax_between`, `passes_ge`: the iterated full flow never drops below the slope-based `Qs`, over any number of passes and steps |
| `Intake.lean` | surcharge intake and junction storage (`tranrout.c` 266-271, `TRANS.FOR` 1166, 599-611, 504) | `taken_le`, `left_nonneg`, `conserves` and `held_nonneg` (the junction neither makes nor loses water over any run); **`not_monotone`, `drop_ge`** (finding T-L1) |
| `Continuity.lean` | the four-point equation with SWMM5's loss term, and the four no-root rules (`tranrout.c` 318-353, `ROUTE.FOR` 180-221) | `same_as_swmm4`, `coded_is_box`, `root_balances`; `zero_clamp`, `zero_clamp_makes`, `full_clamp`, `full_clamp_loses`, `pass_through`, `keep_last`, `keep_last_steady` |
| `Root.lean` | the root search and its choice of limb (`solveCont`) | `c1_pos`, `f_strict`, `unique_rising`, `rule2_no_rising_root`, `rule3_no_root`, `choose_mem`, `up_keeps_rising`, `down_both_above` |
| `Switch.lean` | the switch, the dispatch in `kinwave.c`, the storage flag in `flowrout.c` and `stats.c` | `keyword_wins`, `only_kinwave`, `caller_over_pragma`, `default_off`, `off_is_kw`, `declined_is_kw`, `flat_first`, `canPond_off`, `canPond_junction`, `canPond_storage` |
| `AofS.lean` | SWMM5's `circ_getAofS` above full, and the bisection `inletArea` uses instead | **`short_above_full`, `phantom_area`, `phantom_in_box`** (finding F-T1); `bisect_keeps`, `iter_keeps`, `start` |
| `Measure.lean` | the four-point measure against SWMM5's reported link volume `0.5·(A1+A2)·L`, and the dry rule | `step_gap`, **`run_gap`** (the two measures differ only at the ends of a run), `empty_ends`, **`dry_removes`**, `dry_phi` |
| `Storage.lean` | stock SWMM5's storage update under KINWAVE and TRANSPORT (`updateStorageState`) | `step_residual`, **`run_residual`** (finding T-L3), `consistent_closes`, `clamp_makes` |
| `XCheck.lean` | `lake build xcheck`: the definitions above run on every logged engine step | |

```sh
lake build                       # 60 theorems, no sorry
lake build xcheck                # the step-by-step checker
lake env lean check_axioms.lean  # propext, Classical.choice, Quot.sound only
```

## Findings

**T-L1. The intake is not monotone** (`Intake.not_monotone`, `drop_ge`). Offered exactly
`PsiMax·Qf`, a conduit takes all of it; offered any more, it takes only the slope-based full flow
`Qs`. The step down is at least `(PsiMax − 1)·Qs`, 7.6% of full flow for a circle. On the
2 ft test pipes with no head-slope gain, 17.2 cfs offered goes into the pipe and 17.3 cfs offered
sends 16.0 in and leaves 1.3 at the manhole. This is Transport's rule (`TRANS.FOR` 1166, 608-611),
kept on purpose.

**T-L2. Transport's continuity error comes from its no-root rules** (`Continuity.zero_clamp_makes`,
`full_clamp_loses`, `pass_through`, `keep_last`; checked by `xcheck`). When the root step balances,
it balances exactly (`root_balances`). When there is no root, each rule misses by a stated amount.
Rule -3 always makes water. Rule -2 loses water on shapes whose maximum flow is at full area. Summed
over a run, these misses are the run's routing continuity error in 52 of 57 runs
(`engine/results/compare.txt`; `docs/fig/rules_vs_rpt.png`). Five runs are not explained this way and are listed below.

**F-T1. SWMM5's area inverse is not an inverse above full** (`AofS.short_above_full`,
`phantom_area`). `circ_getAofS` returns the full area for any section factor at or above full, so
an inflow between `Qs` and `PsiMax·Qs` gets an area that carries `Qs`. That area lies past the
rising limb by at least `1 − aMax` (about 6.2% of the full area for a circle) and adds phantom
storage to the step (`phantom_in_box`). `tranrout.c` bisects on the rising limb instead, and every
bisection step keeps its bracket (`iter_keeps`). Stock SWMM5 kinematic wave does not call the inverse
above full: it sets the full area outright (`kinwave.c`: `else if ( qin >= 1.0 ) ain = 1.0;`), which
is the same area by design. **swmm5-kw v1.3's ENVELOPE option does call it**, expecting the rising
limb (`if ( qin >= Beta1 * pXsect->sMax ) ain = xsect_getAmax(pXsect) / Afull; else ain =
xsect_getAofS(pXsect, qin/Beta1) / Afull;`). For circular pipes and force mains it gets the full
area back for every inflow between full and maximum flow, so ENVELOPE's inlet area there is stock's.

**T-L3. Storage units lose water under kinematic wave, in stock SWMM5 too** (`Storage.run_residual`,
`consistent_closes`; stage 3). `updateStorageState` sets the new volume from the outflow at its last
iteration's depth, and the outlet links are routed afterwards at the new depth and booked:

```c
v2 = vFixed - 0.5 * getStorageOutflow(i, j, links, dt) * dt;   /* flowrout.c 769; EPA master 07c371f: 569 */
...
Node[ Link[j].node1 ].outflow += qin;                          /* flowrout.c 381; EPA master: 190 */
```

A unit's balance over a run is then half the summed difference between the two outflows, plus half
the change in its booked net inflow from the first step to the last. Booking the outflow the volume
used would close it. In `Training/Exercise8_SurchargedWeirs` (storage units 2 and 22, plan area
`FUNCTIONAL 2 0 0`, 2 ft²) the units lose 246,340.709 and 300,237.613 ft³, and the instrumented
engine's mismatch plus end term gives the same numbers to the cubic foot. That is the run's whole
7.81%. Stock EPA 5.2.4 KINWAVE on the same model loses 9.179%. This is swmm5-kw's finding F4, now
measured exactly. It is not Transport's.

**T-L4. The dry rule deletes what the zero clamp made** (`Measure.dry_removes`). When a conduit's
inflow stops and its outflow falls to `QMINRTE` (1e-5 cfs), Transport sets both ends dry and the
volume left in the conduit, `0.5·(A1 + A2)·L`, leaves the books. In TORONTO1 rule -3 makes
25,231 ft³ and the dry rule deletes 22,806 ft³ of it, conduit by conduit. Both rules are SWMM 4.4H's.

**The report measures a conduit differently from the step** (`Measure.step_gap`, `run_gap`). The
four-point step balances 0.6/0.4-weighted flows and areas. SWMM5 reports `0.5·(A1 + A2)·L`. Over a
run of steps the two differ only by `Φ(first) − Φ(last)`, so a run that ends with water moving
carries an end term into the report's continuity error. It is 552.6 ft³ in extran1, 946.7 ft³ in
EXAM21 and 175.3 ft³ in ALL_Outfall_Types. The checker found the predicted gap exactly, in rationals,
in all 98,615 runs it closed.

**Off means swmm5-kw** (`Switch.off_is_kw`, `canPond_off`, `default_off`). With Transport off, the
conduit step and the ponding rule are swmm5-kw's own, and a file that sets no keyword, caller or
comment line is not Transport. The byte comparison in swmm5-transport (160 of 160 runs) is the
evidence on files; these say why it must hold.

## Engine (`engine/`)

| File | |
| --- | --- |
| `tranrout-xcheck.patch` | adds one log line per routed conduit step to `tranrout.c`, every double written with `%a` so it reads back exactly; on only when `TRXCHECK=<file>` is set |
| `run_cases.sh <swmm5-transport> <out>` | builds the instrumented engine and logs the eleven SWMM 4.4H test cases |
| `run_xcheck.py <exe> <corpus> <list> <out>` | forces each listed model to TRANSPORT and logs it |
| `compare_rpt.py <xcheck output>` | sets the rule volumes beside each run's `.rpt` continuity |
| `results/corpus_list.txt` | the 61 corpus models: `EPA/pump_exam.inp` and 60 drawn with seed 20261215 from the 1,782 that finish under TRANSPORT in under 3 s (SWMMBobSWMM6/1729-SWMM5-Models-2030) |
| `results/xcheck_results.txt`, `results/compare.txt` | the checker's output (now with `runs`, `runs_bad`, `runs_cut` for `Measure.run_gap`) and the comparison |
| `tranrout-balance.patch`, `run_balance.py`, `per_link.py` | stage 3: element water balances, the dry rule's removals, storage-unit mismatch |
| `results/stage3/` | the five runs' `.bal` files and `summary.txt` |

### What the checker found, 15 December 2026

| | |
| --- | --- |
| Conduit steps checked | 3,756,781 (11 cases, 47 corpus models; 14 corpus models route no conduit through Transport) |
| Intake (`taken`, `kfull`) | 0 mismatches |
| `Qs ≤ Qf` at every step | 0 violations |
| No-root rules: outlet values and sign of the miss | 0 mismatches over 32,712 rule -3 steps and 166 rule -2 steps; rule -1 never fired |
| Root steps, normalized residual `miss/(Qf·WD)` | at most 2.0e-3 outside pump_exam; 1.9e-2 in pump_exam, where sub-second steps make `C1` large |
| Engine's `C1`, `C2` against `coded_is_box` | the two residuals differ by at most 1.4e-12 on every root step; rule -3's miss matches `Qf·WD·C2` to 6.1e-7 relative |
| Runs of steps with exactly the gap `Measure.run_gap` predicts | 98,615 of 98,615 (177 more cuts where the constants changed, each checked as its own run) |
| Continuity error explained by the rules (stage 2) | 52 of 57 runs, pump_exam being a sample; the other five traced in stage 3 (tolerance: twice the report's 0.001 unit, plus the root steps' own miss, plus 5%) |

pump_exam's log is 16.5 million steps. The checker reads every no-root step and one root step in
200, so its root-step totals are a sample.

### Stage 3: the five runs the rules did not explain

`engine/tranrout-balance.patch` (`TRBAL=<file>`) sums every node's and link's own water balance over a
run, the dry rule's removals and each storage unit's outflow mismatch. `engine/run_balance.py` runs
it. `engine/per_link.py` splits each conduit's balance into rule steps, root steps and dry steps.
`engine/results/stage3/summary.txt`, ft³ (+ lost, − made):

| Run | System | Storage units | Rule steps | Root steps | Dry rule | Left |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Training/Exercise8_SurchargedWeirs` | 547,302 | 546,578 | −97,011 | 4,738 | 92,996 | 0 |
| `XPSWMM/TORONTO1_v1.43` | −1,640 | 0 | −25,231 | 785 | 22,806 | 0 |
| `OWA_EXTRAN/extran1` | −3,050 | 0 | −8,691 | 5,641 | 0 | 0 |
| `SWMM5_NCIMM/EXAM21_SW5` | 1,121 | 0 | 0 | 1,121 | 0 | 0 |
| `Hydraulics/ALL_Outfall_Types_Model` | −278 | 0 | −592 | 314 | 0 | 0 |

The rule and root columns are in SWMM5's measure. The root steps balance to 2e-3 in the four-point
measure, so what they show is the end term of `run_gap` (and, in TORONTO1 and Exercise8, the ends of
the runs the dry rule cuts). The first version of the balance missed the first step's flows, 161 ft³
in EXAM21. That was the instrumentation, and it is fixed.

### What this does not show

- The five runs stage 2 did not explain are traced in stage 3. Storage units, the dry rule and the
  end term account for them, with nothing left. Other runs in the corpus have not been traced the
  same way.
- The storage theorem takes the node's losses as zero when the volume is fixed, a fixed step, and no
  ponding cap. The checks on Exercise8 meet all three. The storage mismatch was measured by the
  instrumented engine in doubles, not by the Lean checker.
- No root is proved to exist: core Lean's `Rat` has no intermediate value theorem. The solver's
  bracket and Newton step are taken as given, and the checker measures the residual.
- The square root in `qNew = Qs·√(ws/S0)` enters in squared form, and the cross-section functions
  (`ψ`, the area tables) enter as hypotheses (`Rising`, `ψ(1) = 1`), not as SWMM5's tables.
- The volumes compare the four-point weighted miss times the step with the report's totals. They
  are not a separate mass balance.
- No person has reviewed the Lean or the instrumentation line by line.

## AI use

swmm5-transport-lean was built with Claude, Anthropic's AI model, on 15 December 2026 (stages 1 to
3), at the request and under the direction of Robert (Bob) Dickinson. He asked for a Lean proof of the
Transport code in swmm5-transport. Claude chose the theorems, wrote the Lean files, the
two instrumentation patches, the run scripts and the checker, and ran them on the test cases and the
corpus sample. It also wrote this README. The checks are mechanical: Lean's kernel checks every
theorem, and the checker compares exact rationals read from the engine's own doubles. No person has
yet reviewed the Lean line by line. Bob is responsible for what is published.

## License

MIT (see `LICENSE`).
