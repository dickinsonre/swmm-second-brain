# swmm4-lean

Repository: https://github.com/SWMMBobSWMM6/Swmm4-lean

SWMM 4.4H (Wayne Huber's 2004 code, `SWMMEnablement/WCH_2004_SWMM44H`) written down in Lean 4,
piece by piece, with every piece run against the compiled Fortran. Companion to the SWMM 5.2.4
work in `dickinsonre/swmm5-xsect-lean`. Core Lean 4.24.0 only (no Mathlib); exact rationals.

The running write-up is `SWMM4_Lean_Findings.docx`; `swmm4-lean.md` is the technical summary for AI and technical readers.

## Lean (`Swmm4/`)

| File | What it covers |
| --- | --- |
| `Rdii.lean`, `RdiiSum.lean`, `RdiiExamples.lean`, `RdiiMonth.lean` | `RDIIRES.FOR` / `RDIISHED.FOR` triangular unit hydrographs: closed form of the ordinate sum, aligned case exact, K = 0 and K < 0, month boundaries, the response-array shift |
| `GreenAmpt.lean` | `GAMP.FOR` label 210: ponded depth added twice to `F` and `FU` |
| `Horton.lean` | `HORTON.FOR`: loss never exceeds supply or capacity; the non-convergence fallback overshoots |
| `Snow.lean` | `SNOWIN.FOR` + `SNOW.FOR` plowing: conserves volume when every target area exists, loses a share when one does not |
| `TransDepth.lean` | Transport `DEPTH.FOR`: low-end quadratic missing a factor, negative depths |
| `ExtranTables.lean` | `EXTBLK.FOR`: area tables increase; area and width tables disagree for egg and ellipses |
| `XRoute.lean` | `XROUTE.FOR` (ISOL 0): momentum update, dqdh, junction head update, conduit-order independence, surcharge blend, local-loss swap; `NHEAD.FOR` DR1 surface and the fill-drain phantom |
| `Extran2.lean` | Stage 6b: YROUTE and ZROUTE denominators (`yroute_denominator_negative`, `flip_of_neg`, `zero_guard`), KSUPER normal-flow limit, NHEAD SUB/CR1 surfaces, `BOUND.FOR` weir end contractions, submergence table, weir-to-orifice join, tide gates, type 4 pumps and on/off, free-outfall depth |
| `Runoff.lean` | Stage 7: `OVERLND.FOR` Romberg extrapolation exact for even-power errors, Newton derivative >= 1, dry-start exponent; `WSHED.FOR` runoff booking (step volume conserves exactly, end-of-step rate does not); `HYDRO.FOR` final subsurface storage loop, RUNOFF44's 56.928% recomputed |
| `Stats.lean` | `STATS.FOR` event separation as a fold (`conserves`: events hold all wet-record volume), return period `(NOMOS+1-2A)/(rank-A)` antitone in rank, frequency column, NOMOS rounding |
| `Quality.lean` | `BUILD.FOR` Michaelis-Menten buildup consistent in pieces (`mm_split`); `QSHED.FOR` exponential washoff never removes more than the exact step (`code_le_exact`); the `DMEAN` weight against the trapezoid rule; `GUTNR.FOR` extrapolation of a first-order solve (`dy_first_order`) |
| `Strt.lean` | `UNIT.FOR` Puls step and `INTERP` (`conserves`, `mean_outflow`); Transport `ROUTE.FOR` four-point equation (`coded_is_box`); Extran orifice equivalent pipe (`equiv_pipe`); type 3 pump curve (`rate_between`) |
| `Storage.lean` | Stage 13: `VOLUME.FOR` storage-table volume report: chord overstates by b(y-y0)(y1-y)/2 (`chord_bias`, `chord_over`, `chord_bias_le`); above the table the report is a ray through the table top (`offEnd_ray`); power-coefficient units |
| `Pumps.lean` | Stage 14: type 1 wet well under XROUTE (`call`, `credit_sub_debit`, `patched_balances`) and ZROUTE (`z_drops_inflow`); the depth clamp's overdraft (`created_overdraft`) |
| `Stage15.lean` | Stage 15: SNOW melt routing conserves water (`route_conserves`); a leaving plug keeps its load (`plug_conserves`); the coded plug-flow start (`startPlugs`) |
| `Stage16.lean` | Stage 16: EQUATE's exponent cutoff (`coded_past_cutoff`, `coded_before_cutoff`, `fixed_past_cutoff`); QUALSOLN's limit term (`ratio_pos`, `coded_limit_neg`) |
| `Stage17.lean` | Stage 17: RAIN's statistics loop drops the last storm (`codedTotal_append`); catchbasin recharge per land use (`recharge`, `weighted_is_one`) |
| `Stage21.lean` | Stage 21: TSTORG's guard makes water (`clip_makes`) and the patched step balances (`patched_balances`, `patched_keeps_stop`); the wet well missing from the initial volume (`gap_is_start`); ROUTE's fallbacks (`zero_clamp_makes`, `no_admissible_point`, `full_clamp_residual`); infiltration (`qinf`, `ginfil_lowers`); FILTH's ADWF (`adwfUsed`) |
| `Stage22.lean` | Stage 22: HTIDES runs a four-point tide early (`coded_runs_early`, `patched_is_shift`) and TIDCF misplaces its last quarter (`quarter_offset`); IRRSECT's segment area (`part_is_triangle`, `branches_meet`); DEPTHX25's bridge depth (`coded_depth_ratio`, `width_is_area`) |
| `Stage23.lean` | Stage 23: SHEDQUAL leaves decay out of its solution and books it anyway (`coded_overbooks`, `patched_balances`); GTCOLD KTYPE 5 drops EVAP (`coded_drops_evap`, `patched_takes_exactly`); QHYDRO J3 defaults stop at 10 (`decay_not_defaulted`) |
| `Stage24.lean` | Stage 24: STRT divides the SI viscosity by 929.03 every step (`coded_after`), and Stokes velocity scales as 1/ν (`stokes_scales`) |
| `Stage25.lean` | Stage 25: the four-year leap rule against the calendar (`agree_1901_2099`, `differ_1900_2100`); a half-silted pipe's bed is as wide as the pipe (`half_silted_bed`) |
| `Stage28.lean` | Stage 28: QUALPARM's width carries the last call's depth (`first_call`, `later_width`); a 15 ft/s per-element wind reaches REAERATE as 4.572 ft/s |
| `Stage29.lean` | Stage 29: RS2INTER's downstream ratio pinned at 1 and column 14 all halves (`dn_pinned`, `col14_half`, `s2_factor_half`); WRTFLOW's leap-year rollback (`stock_after_leap`, `agree_iff_common`) |
| `Stage30.lean` | Stage 30: bridge cell areas by the shoelace formula from the engine's printed polygons (`rect_stock`, `rect_fixed`, `trap_stock`, `trap_fixed`, `trap_true`) |
| `XCheck.lean` | `lake build xcheck`: runs the Lean functions on every update recorded by instrumented XROUTE (tags P, C), YROUTE (P, C), ZROUTE (Z), the transverse weir (W), NHEAD (D, J), OVERLND (O, B), STRT detention steps (U, T), Transport conduit steps (R), and separates a flow interface series (S) into STATS events: `xcheck series.rat <MIT s> <area ac>` |

```sh
lake build                       # 123 theorems, no sorry
lake build xcheck                # call-by-call checker for engine/extran
lake env lean check_axioms.lean  # propext, Classical.choice, Quot.sound only
```

## Engine (`engine/`)

`build_linux.sh <WCH_2004> <builddir>` is the repository's `build_swmm44h.sh` plus one line that
links include files case-insensitively (the sources name `'CONTR.inc'`, `'Contr.inc'`, `'tapes.inc'`,
`'OVERLAND.INC.'` and so on, which a Linux file system does not resolve). `build_variant.sh` copies
the stock build, applies a sed patch to one file and relinks.

| Folder | Run | What it shows |
| --- | --- | --- |
| `rdii/` | `sh engine/rdii/run.sh <exe>` | 16 decks; `results.txt` stock, `results_fix_shift.txt` with `fix_shift.sed` |
| `greenampt/` | `sh engine/greenampt/run.sh <build> <stock exe> <fixed exe>` | harness call of GAMP, one storm deck, `fix_gamp.sed` |
| `horton/` | `sh engine/horton/run.sh <build>` | harness calls of HORTON |
| `snow/` | `sh engine/snow/run.sh <exe> <WCH_2004>` | SWDAT4 plowing variants |
| `transport/` | `sh engine/transport/run.sh <build>` | harness calls of DEPTH |
| `extran/` | `sh engine/extran/run.sh <build>` | instrumented XROUTE vs Lean; NEQUAL 4 loss decks; conduit order; dead-end branches with `fix_dr1.sed`; alternative continuity (`results.txt`) |
| `extran/` | `sh engine/extran/run6b.sh <build>` (after run.sh) | weir end contractions `weir/fix_endcon.sed`; tide-gated weir `weir/fix_gate.sed`; YROUTE/ZROUTE (`isol/`) denominator counts and Lean vs engine; NHEAD case counts (`results6b.txt`) |
| `surface/`, `ground/` | `sh engine/surface/run.sh <build> <WCH_2004>` | impervious-plane step sweep with `fix_meanvol.sed`; bookkeeping model `model.py`; RUNOFF44 and SWDAT4 continuity; `ground/fix_gwfinal.sed`; instrumented OVERLND vs Lean (`results.txt`) |
| `ground/` | `sh engine/ground/run.sh <build> <WCH_2004>` | RUNOFF44 with the HYDRO, GUTTER and GQUAL groundwater loops fixed (`results.txt`) |
| `stats/` | `sh engine/stats/run.sh <build> <WCH_2004>` | STATS example at MIT 6, 1, 24 h; `dnt.py` reads the interface file; `compare.py` checks Lean's events against the report (`results.txt`) |
| `quality/` | `sh engine/quality/run.sh <build> <WCH_2004>` | RUNOFF44 washoff with RCOEF 1.5, 15, 150 and three steps, stock vs `fix_washoff.sed` (`results.txt`) |
| `gutter/` | `sh engine/gutter/run.sh <build_gwg> <WCH_2004>` | RUNOFF44 continuity against WET / WETDRY / DRY settings; `fix_dmean.sed`; `fix_gutbal.py` tried and not adopted (`results.txt`) |
| `orifice/` | `sh engine/orifice/run.sh <build>` | free side orifice at 5, 10, 20 cfs; steady head against the orifice law (`results.txt`) |
| `storage/` | `sh engine/storage/run.sh <build> [build_volfix]` | storage junction, linear area, tables of 2 to 11 points, above the table, power function; `fix_volume.sed` (`results.txt`) |
| `pumps/` | `sh engine/pumps/run.sh <build>` | pump types 1, 2, 4, 5 under ISOL 0 and 2 on stock and three patched builds; type 1 calls replayed against Lean (`results.txt`) |
| `groundwater/` | `sh engine/groundwater/run.sh <build> <WCH_2004>` | GROUND under saturation; exits counted; the old XSINFL line restored (`results.txt`) |
| `strt/eq/` | `sh engine/strt/eq/run.sh <build> <WCH_2004>` | STRT example with the detention area swept across the EQUATE cutoff; stock and fix_equate (`results.txt`) |
| `qualsoln/` | `sh engine/qualsoln/run.sh <build>` | harness calling QUALSOLN for NOD then NO3-N; exact solution in exact.py; fix_limit (`results.txt`) |
| `catchbasin/` | `sh engine/catchbasin/run.sh <build> <WCH_2004>` | RUNOFF44 with large catchbasins, stock and fix_cbrecharge; recharge entries counted (`results.txt`) |
| `rain/` | `sh engine/rain/run.sh <build> <WCH_2004>` | Rain example: B1 fix, storm statistics stock and fix_laststorm, grand total with and without echo (`results.txt`) |
| `temp/` | `sh engine/temp/run.sh <build> <WCH_2004>` | Temp example: monthly tables against the daily echo (`check_temp.py`, `results.txt`) |
| `allpatch/` | `sh engine/allpatch/run.sh <build> <WCH_2004>` | stage 18: build_all (every adopted patch) against stock on the nine shipped examples; `results.txt` (checks), `peaks.txt` (peaks, patch 22 check) |
| `jan2003/` | `sh engine/jan2003/run.sh <build> <SWMM4_january>` | stage 19: Bob's 276 January 2003 decks; `corpus.txt`, `attribute.txt` (each Extran patch alone), `fails.txt` |
| `testbank/` | `sh engine/testbank/run.sh` | stage 20: ten made-up Extran decks (T1-T6) on stock, all patches but 12 and 22, and one patch each (`results.txt`) |
| `tstor/` | `sh engine/tstor/run.sh <build> [<SWMM4_january>]` | stage 21: Transport storage units, lift stations, ROUTE fallbacks, infiltration and DWF decks (tdeck.py); fix_clip, fix_liftinit, fix_adwf, fix_pause; the zero fallback in the 2003 Transport decks (`results.txt`) |
| `tide/` | `sh engine/tide/run.sh <build> [<SWMM4_january>]` | stage 22: NTIDE 4 tides from four tide-table points and from 16 points; stock, hours fix alone, both patches; highs and lows by hgl.py (`results.txt`) |
| `bridge/` | `sh engine/bridge/run.sh <build>` | stage 22: bridges with and without piers at a free outfall; stock and fix_depthx25 (`results.txt`) |
| `shedqual/` | `sh engine/shedqual/run.sh` | stage 23: subcatchment-to-subcatchment quality (deck S2S), stock and fix_shedqual (`results.txt`) |
| `tempk/` | `sh engine/tempk/run.sh` | stage 23: made-up TD-3200 file, KTYPE 1, 5, 6; stock and fix_ktype5 (`results.txt`) |
| `strtps/` | `sh engine/strtps/run.sh` | stage 24: one plug-flow tank with particle sizes in US and SI; stock and fix_vis, settling velocities logged per step (`results.txt`) |
| `combine/` | `sh engine/combine/run.sh` | stage 25: Runoff files merged by Combine in both orders; record stamps and volumes (`dates.py`, `results.txt`) |
| `combine/down/` | `sh engine/combine/down/run.sh` | stage 27: Combine's merged files read by Transport |
| `rainuser/` | `sh engine/rainuser/run.sh` | stage 25: Rain IFORM 3 with the rainfall last and first; stock and fix_first (`results.txt`) |
| `sediment/` | `sh engine/sediment/run.sh` | stage 25: a half-silted pipe at steady flow; normal depths for the true and coded sections (`normal.py`) |
| `ogates/` | `bash engine/ogates/run.sh` | stage 25: head-dependent gated orifices; stock and fix_ogates compared byte for byte |
| `dates/` | `sh engine/dates/run.sh` | stage 25: JDATE, KDATE, DATED on every day 1890-2110 against the calendar |
| `psi/` | `sh engine/psi/run.sh` | stage 26: Transport PSI logged on every call for six shapes against their geometry; fix_depth10 for type 10 at full; `dpsi.sh`: DPSI against the geometry slope, fix_dpsi |
| `tidefile/` | `sh engine/tidefile/run.sh` | stage 27: NTIDE 6 tide file against the same tide as NTIDE 5; stock, fix_dates, fix_both |
| `finda/` | `sh engine/finda/run.sh` | stage 28: FINDA logged for shapes 1-13 against the shape tables |
| `natural/` | `sh engine/natural/run.sh` | stage 28: a type 16 natural channel against the same trapezoid as type 13 |
| `transwq/` | `bash engine/transwq/run.sh <WCH_2004>` | stage 28: the shipped linked-DO deck; QUALPARM harness and fix, per-element lines (F6/F4), wind units, REAERATE harness |
| `m2inter/` | `bash engine/m2inter/run.sh` | stage 29: Extran IM2 = 1 on three pipe networks, stock and patched; logging build of the YNORM/YC the correction uses; RS2INTER harness |
| `b9/` | `bash engine/b9/run.sh` | stage 29: the B9 flow file (ASCII, binary, New Year starts) against Extran's outflow; leading-record date fix |
| `slop/` | `bash engine/slop/run.sh` | stage 29: Transport with a closed loop of elements; SLOP's flag reset |
| `wqsi/` | `bash engine/wqsi/run.sh` | stage 30: the shipped linked-DO deck in US and converted to SI; finding 66's wind fix and finding 39's limit fix on it |
| `bridge/pier/` | `sh engine/bridge/pier/run.sh` | stage 30: bridge cell polygons from the program's own printout; the last-point fix (finding 71) |
| `combine/run_fix.sh` | `sh engine/combine/run_fix.sh` | stage 30: finding 56's stamp patch, through Transport |
| `pscale/` | `sh engine/pscale/run.sh <WCH_2004> <SWMM4_january>` | stage 31: FORMAT scale-factor scan; EXAM41 and the 2003 Extran decks on the alternative-check patches (findings 72, 73) |
| `testbank/weirpulse/` | `sh engine/testbank/weirpulse/sweep.sh` (and `run.sh`) | stage 31: T2's weir logged call by call; crest, manhole and step sweep (finding 74) |
| `weir74/` | `sh engine/weir74/run.sh` | stage 32: per-step water ledger for finding 74; trial fix_drop |
| `route45/` | `sh engine/route45/run.sh <SWMM4_january>` | stage 32: finding 45 carry trial on the lift-station and 2003 Transport decks |
| `earthinfo/` | `sh engine/earthinfo/run.sh <WCH_2004>` | stage 32: EarthInfo samples from the Rain guide, raw and processed; findings 75, 76 |
| `weir74b/` | `sh engine/weir74b/run.sh [<SWMM4_january>]` | stage 33: the fix for finding 74 (fix_dqdh, the weir's dQ/dH in the surcharge denominator) on three weir types, the made-up decks and the 2003 Extran decks |
| `dqdh/` | `sh engine/dqdh/run.sh [<SWMM4_january>]` | stage 34: the drowned weir's submergence slope (fix_dqdh_sub) and the IPTYP 3 pump curve's slope (fix_pump3, finding 77) in the surcharge denominator; ISOL 2 as reference |
| `surtol/` | `sh engine/surtol/run.sh <SWMM4_january>` | stage 35: every 2003 Extran deck with ITMAX 300 and SURTOL / 10, under its own ISOL and ISOL 0, against the Courant summary; finding 78 |
| `open36/` | `sh engine/open36/run.sh <SWMM4_january>` | stage 36: TRANS37 under the finding 45 carry at three slopes; T2 with Villemonte submergence against manhole area, weir top and ISOL 2 |
| `stage37/` | `sh engine/stage37/run.sh <SWMM4_january>` | stage 37: SWMM5's free-flow weir dq/dh for Villemonte (fix_dqdh_vil); two carry variants and a per-step log of TRANS37's conduit against its booked storage |
| `upbal/` | `sh engine/upbal/run.sh <SWMM4_january>` | stage 38: the fix for finding 45 (fix_upbal_all: the upstream area takes the balance at each ROUTE fallback; Lean Stage31) on TRANS37, the lift decks, the 2003 and made-up Transport decks |
| `stage38/` | `sh engine/stage38/run.sh` | stage 38: Villemonte on T2 with SWMM5's weir under-relaxation and a straight tail near equal heads |
| `trans22/` | `sh engine/trans22/run.sh <SWMM4_january>` | stage 39: TRANS22's loss traced by per-conduit box residuals; NEWTON's untaken last step (finding 79, fix_newton) with finding 45's fix on the 2003, made-up, storage and lift decks |
| `strt/` | `sh engine/strt/run.sh <build> <WCH_2004>` | STRT example, instrumented UNIT vs Lean (`results.txt`) |
| `transport/` | `sh engine/transport/run.sh <build> <WCH_2004>` | TRANS example on a RUNOFF44 interface file; step sweep; instrumented ROUTE vs Lean (`results.txt`) |

## Document (`docs/`, `tools/`)

```sh
python3 docs/figs.py        # 24 figures from the recorded numbers -> docs/fig/
node tools/complexity.js    # SWMM App Complexity Meter (HydroCouple = 100) -> tools/complexity.json
sh docs/build.sh            # assembles docs/make_docx.js from docs/parts/ and writes SWMM4_Lean_Findings.docx
```

`tools/meter-core.js` and `tools/anchor.json` are copied from the Meter artifact (analyzer 1.7.0, baseline HC-2026-11-10-h).

## Licence

MIT (see `LICENSE`). SWMM 4.4H itself is not copied here; the engine checks patch and build it from `SWMMEnablement/WCH_2004_SWMM44H`. Some large run records (`*.rec`, `fort.*`) are left out; the `run.sh` scripts make them again.

## AI use

Claude (Anthropic, Opus 5.5) read the SWMM 4.4H Fortran, wrote the Lean definitions and proofs,
the test decks, harnesses, instrumentation and patches, ran them, drew the figures and drafted the write-up. The Lean kernel checked
every theorem. Bob Dickinson chose the target. Bob is responsible for what is published.
