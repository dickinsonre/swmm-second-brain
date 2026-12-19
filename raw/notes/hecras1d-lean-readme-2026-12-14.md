# hecras1d-lean

[![Lean proofs](https://github.com/SWMMBobSWMM6/hecras1d-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/SWMMBobSWMM6/hecras1d-lean/actions/workflows/lean.yml)

Lean 4 proofs about the **HEC-RAS 1D pipe network solution**: the semi-implicit finite-volume method with cell volume tables split into rising and falling parts, which HEC-RAS 6.6 and 7.0 use for pipe networks. This is the HEC-RAS method as HEC publishes it, not SWMM5 RASPIPE (Bob's SWMM5 port of the same idea) and not HEC's code, which is closed.
Core Lean only, no Mathlib: 10 files, 128 theorems and lemmas, about 1,700 lines. A clean build takes about 6 seconds.
No `sorry`. No axioms beyond Lean's standard three (`propext`, `Classical.choice`, `Quot.sound`). `Audit.lean` prints them for 49 main theorems.

Part of the SWMM-in-Lean set (SWMM 1, EXTRAN III, SWMM 4, SWMM 5, SWMM5+, SWMM 6, EPANET 2.3). This is the first one for HEC-RAS.

## Sources

- HEC-RAS Hydraulic Reference Manual, [Modeling Pipe Networks](https://www.hec.usace.army.mil/confluence/rasdocs/ras1dtechref/latest/modeling-pipe-networks): the semi-implicit method of the 1D and 2D finite-volume solvers, extended with Casulli and Stelling (2013); cell volume tables split into positive and negative components for an additional iteration loop; above a cell's ceiling the computed level is the ceiling elevation plus the pressure head.
- HEC-RAS User's Manual 7.0, [Pipe Network - Simulations](https://www.hec.usace.army.mil/confluence/rasdocs/rasum/7.0/pipe-networks/pipe-network-simulations): diffusion wave is the default equation set; the adaptive time step compares estimated residence-time Courant values with a target of 0.9.
- V. Casulli and G. S. Stelling (2013), the method HEC cites; V. Casulli and P. Zanolli (2012), the nested Newton iteration it builds on.
- HEC-RAS 7.0.2 runs of HEC's EXTRAN examples 1, 2, 4 and 5 (`hecras/runC` in [swmm5-raspipe](https://github.com/SWMMBobSWMM6/swmm5-raspipe)), for the cross-check. US customary units (ft, ft², ft³), as RAS stored them; SI in brackets.

## Build

```
lake build              # toolchain pinned in lean-toolchain (leanprover/lean4:v4.37.0-rc2)
lake env lean Audit.lean
python3 crosscheck/ras_tables.py <dir with ExtranTestImport.p0*.hdf>
```

### Checked on every push

GitHub Actions (`.github/workflows/lean.yml`) rebuilds every stage on the pinned toolchain. It fails the build if any source file contains `sorry` or `admit`, or if any audited theorem depends on an axiom beyond Lean's standard three (`scripts/check_axioms.py`). A second, informational job tries the latest stable Lean, v4.37.0.

## What is proved

| Stage | File | Method step | Result |
|---|---|---|---|
| 1 | `S1_VolumeSplit.lean` | Cell volume tables, split T = T1 − T2 | A table in ramp form, V(η) = Σ c_j max(η − e_j, 0), has plan area T(η) = Σ c_j [η ≥ e_j]. With T1, T2 the running sums of rises and falls: **T = T1 − T2 and V = V1 − V2**; T1, T2 are nonnegative and never decrease; where T ≥ 0, 0 ≤ T2 ≤ T1; V1 and V2 are convex with slopes T1 and T2 (tangent inequalities from both sides). Above the crown of a closed table the volume is constant and T1 = T2. |
| 2 | `S2_VolumeMonotone.lean` | Tables with nonnegative plan area | For a sorted table, plan area at least m on an interval means the volume grows at least m per unit rise there. T ≥ 0 gives a nondecreasing volume; T ≥ m > 0 a strictly increasing one. |
| 3 | `S3_NestedNewton.lean` | Solving one cell, F(η) = V(η) + aη − b | F has at most one root. Replacing V2 by its tangent at the outer iterate x gives G_x ≥ F with G_x(x) = F(x). **From x at or below the root, the next outer iterate stays in [x, root]**, a fixed point solves the cell, and every inner Newton step from G_x ≥ 0 stays at or above G_x's root without climbing; on a stretch with no kink it lands on the root exactly. **Plain Newton cycles on every closed table** (Finding F1). |
| 4 | `S4_Conservation.lean` | The finite-volume update over a network | Tellegen's identity; face flows cancel over all cells; total volume changes only by boundary and lateral inflow, for one step and for a whole run. |
| 5 | `S5_WellPosed.lean` | The semi-implicit system, diffusion wave | Energy identity for two solutions. With nondecreasing tables and K ≥ 0, **levels are unique at every cell linked by flowing faces to a stage boundary or a wet free-surface cell**. **A sealed full run has no unique pressure** (Finding F2). |
| 6 | `S6_PressureStorage.lean` | Storage above the crown | With P > 0 per unit head above the crown, each wet cell's table strictly increases, so levels are unique with no connectivity argument. The tables then fall short of the mass balance by exactly Σ P max(η − crown, 0); flat tables give zero; one P is read as gap / Σ max(η − crown, 0). |
| 7 | `S7_MaxPrinciple.lean` | Diffusion-wave step, no inflow | **Lake at rest**: still water solves the next step, and is the only solution where Stage 5 applies. **No new maximum or minimum**: the cell with the highest new level cannot have risen, the lowest cannot have fallen. |
| 8 | `S8_Friction.lean` | Implicit friction, Q/(1 + c) | Never reverses a flow and never makes it larger, for any c ≥ 0. Explicit Q(1 − c) reverses at c > 1 and grows at c > 2. |
| 9 | `S9_TimeStep.lean` | Residence-time Courant number | Δt·out ≤ C·V with C ≤ 1 leaves at least (1 − C)V in every cell. Halving Δt halves C; doubling keeps C under a maximum if it was under half; rescaling by C_target/C hits the target. |

## Findings

| # | Finding | Kind | Evidence |
|---|---|---|---|
| F1 | Plain Newton cycles for ever on every closed cell table when a dry cell starts to fill and the face coefficient is small; nested Newton cannot | Proved for the method | `plain_newton_dry_cycle`; on RAS's own tables plain Newton failed in 4,409 of 12,528 cases (EXTRAN 1), nested Newton in none |
| F2 | With volume tables flat above the crown, a sealed run of full cells has no unique pressure: lifting every level in it by the same amount solves the system just as well | Proved for the method as published | `sealed_full_run_not_unique`; `levels_unique_with_storage` shows storage above the crown removes it |
| F3 | HEC-RAS 7.0.2 does not run flat tables: its mass balance exceeds the volume its own tables hold by 12.57 ft² (1.168 m²) per full cell per ft of head on EXTRAN 1 | Measured on RAS output, tied to a proved identity | `table_gap`, `flat_tables_no_gap`; `crosscheck/ras_tables.py` |

**F1: plain Newton cycles.** Take any sorted cell table that is dry below its invert, full above its crown (full volume V_f) and closed (plan area 0 above the crown). If the cell starts dry and a·crown ≤ b < V_f + a·invert, plain Newton goes to b/a (above the crown, where the plan area is 0), then to (b − V_f)/a (below the invert, where the plan area is 0), and back to b/a for ever. `cycleCell` is a three-row instance, with true level 1801/2002 ≈ 0.8996 and the cycle 900.5 → −0.5 → 900.5. On the 232 cells of HEC-RAS's EXTRAN 1 geometry, starting 1 ft below the invert with true levels at 10 % to 90 % of the pipe depth, plain Newton failed in 4,409 of 12,528 cases. The theorem's condition held in 4,408 of them; 4,407 failed and one converged, exactly on the edge of the condition (b/a equal to the crown, where rounding decides); two failures outside the condition were other two-cycles, with the upper point just below the crown in the next-to-top segment of the table, where the plan area has narrowed. By face coefficient relative to the cell's mean plan area: 2,087 of 2,088 failed at 0.01, 1,625 at 0.1, 697 at 0.5, none at 1, 2 or 10. Nested Newton solved all 12,528 cases in at most 5 outer and 5 inner steps, with no violation of the Stage 3 bracket or of inner monotonicity. EXTRAN 2, 4 and 5 give the same pattern. **This is not a defect in HEC-RAS:** it is the reason for the extra iteration loop, and HEC's starting guess is not published.

**F2: a sealed full run has no unique pressure.** In Casulli and Stelling's method, which HEC cites, a closed cell's volume table is flat above its ceiling, and HEC's manual reads the level there as ceiling plus pressure head. Stage 5 proves the levels are unique wherever flowing faces link a cell to a stage boundary or a wet free-surface cell. Where they do not, uniqueness fails: if a group of free cells is full, its tables are flat there, and no face that carries flow joins it to a cell outside, then lifting every level in the group by any c ≥ 0 gives another solution (`sealed_full_run_not_unique`). A pressurized system with no free surface anywhere, for example a closed loop of full pipes, therefore has no unique pressure in this form. Any storage P > 0 above the crown removes the problem (`levels_unique_with_storage`).

**F3: HEC-RAS 7.0.2 stores water above full crowns.** On EXTRAN 1's upper subsystem (pipes 8040, 8060 and 1602 with nodes 80408, 80608 and 82309: 89 cells, up to 84 full), the mass balance from RAS's own inflow hydrographs, pipe outflow and surface exchange exceeds the volume RAS's own cell tables hold at RAS's own levels by 10,864 ft³ (307.6 m³) at minute 133, while the summed head above the crowns is 864.2 ft (263.4 m). That is 12.57 ft² (1.168 m²) per full cell per ft of head (least squares over the whole run, 12.30 ft²). EXTRAN 2 gives 10,713 ft³, 12.39 ft² and 12.11 ft². The gap falls back to within 300 ft³ once the pipes drain. Flat tables would give a gap of exactly zero (`flat_tables_no_gap`), so RAS keeps some storage above the crown; with that storage F2 does not arise. HEC does not document it. The value is close to 4π ft² (12.566 ft²), SWMM's default minimum surface area, but nothing here shows that is how RAS sets it.

### Cross-check of the hypotheses on RAS's own tables

`crosscheck/ras_tables.py` reads the four HEC-RAS 7.0.2 plans (`crosscheck/ras_tables_output.txt`):

| Plan | Cells | Distinct tables | Unsorted | Volume ever falls | Smallest plan area below crown | Tables with a fall in plan area | Ramp form error | Tangent inequality violations |
|---|---|---|---|---|---|---|---|---|
| EXTRAN 1 | 232 | 22 | 0 | 0 | 13.57 ft² | 22 | 2.9e-16 | 0 of 11,130 |
| EXTRAN 2 | 232 | 22 | 0 | 0 | 13.57 ft² | 22 | 2.9e-16 | 0 of 11,130 |
| EXTRAN 4 | 232 | 22 | 0 | 0 | 13.57 ft² | 22 | 2.9e-16 | 0 of 12,916 |
| EXTRAN 5 | 233 | 27 | 0 | 0 | 65.06 ft² | 27 | 3.7e-16 | 0 of 14,330 |

Every table meets the hypotheses of Stages 1 to 3 (sorted, plan area positive below the crown). Every table also has a fall in plan area below the crown, since every pipe is round, so T2 is never zero and the nested loop is always needed.

![figure](docs/figure.png)

Left: plain Newton's two-cycle and nested Newton's climb to the true level on cell 5 of RAS's EXTRAN 1 geometry. Right: the gap between RAS's mass balance and its own tables on EXTRAN 1, against 12.57 ft² per ft times the summed head above the crowns.

## What this does not show

- HEC-RAS is closed source. These are proofs about the method HEC publishes and the papers it cites, not about HEC's code. Whether RAS carries out each step as modelled is not known. The cross-check tests the hypotheses on RAS's own tables and one output-level behaviour (F3); it does not run HEC's solver.
- Not covered: HEC-RAS's classic 1D unsteady river solver (the Preissmann four-point box scheme), 2D flow areas, culverts, inlets and the coupling to the surface, the shallow-water options' Eulerian-Lagrangian advection, and the face conveyance tables. The diffusion-wave conductance K is taken as given with K ≥ 0; its formula is not modelled.
- Rationals, not IEEE doubles. Rounding is not modelled.
- Stage 3 is for one cell. Finite termination of nested Newton is not proved (Brugnano and Casulli prove it); here the iterates are shown to be monotone and bracketed, and exact on a stretch without kinks. The network form of nested Newton is not modelled; Stage 5 proves only that its answer is unique.
- Existence is assumed, not proved: Stages 3 and 5 show that a solution, and each outer iterate, is unique and bracketed, not that one exists. (A piecewise-linear equation with rational data has a rational root, but that is not formalised here.)
- F1 assumes the iteration starts at a dry level. HEC's starting guess is not published.
- Stage 7's maximum principle is for the diffusion-wave step with no inflow. With momentum and advection it need not hold.
- F3 is one subsystem of one geometry in two plans, with a mass balance built from RAS's 1-minute output. It is a measurement, not an exact account, and it does not say how RAS stores the water.
- No field data. No person has yet checked, line by line, that each Lean model matches HEC's description.

## Layout

```
HecRas1DLean/Basic.lean              ordered-field helpers for Rat, finite sums (from epanet23-lean)
HecRas1DLean/S1_VolumeSplit          Stage 1
HecRas1DLean/S2_VolumeMonotone       Stage 2
HecRas1DLean/S3_NestedNewton         Stage 3
HecRas1DLean/S4_Conservation         Stage 4 (network type, Tellegen)
HecRas1DLean/S5_WellPosed            Stage 5
HecRas1DLean/S6_PressureStorage      Stage 6
HecRas1DLean/S7_MaxPrinciple         Stage 7
HecRas1DLean/S8_Friction             Stage 8
HecRas1DLean/S9_TimeStep             Stage 9
Audit.lean                           axiom audit
crosscheck/ras_tables.py             hypotheses, Newton runs and storage on HEC-RAS 7.0.2 output
crosscheck/ras_tables_output.txt     its output; ras_tables.json the full results
crosscheck/figure.py                 docs/figure.png
docs/HECRAS1D-Lean-Findings.docx     findings document
```

## AI use

Built with Claude, Anthropic's AI model, in December 2026, under the direction of Robert (Bob) Dickinson, who asked for a Lean proof of the HEC-RAS 1D solution rather than of his SWMM5 version, and who ran HEC-RAS 7.0.2 on HEC's EXTRAN examples. Responsibility for the work is his. Claude read HEC's manual pages, chose the theorems, wrote all the Lean code, the Python cross-check and the figure, and wrote this text. The proofs are machine-checked by the Lean kernel. The cross-check numbers come from running the script on RAS's files. The match between each Lean model and HEC's description rests on Claude's reading of the manual and the cited papers; the papers were not read directly, and no person has yet checked the correspondence. None of the findings has been raised with HEC.

## License

MIT. See `LICENSE`.
