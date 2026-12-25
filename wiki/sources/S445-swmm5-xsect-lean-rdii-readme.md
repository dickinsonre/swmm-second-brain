---
title: "S445: SwmmRdii README, the RTK unit hydrograph sum checked in Lean 4"
type: source
raw: raw/notes/swmm5-xsect-lean-rdii-readme-2026-12-08.md
kind: note
author: Robert Dickinson
published: 2026-12-08
ingested: 2026-12-12
tags: [lean, formal-proofs, rdii, swmm5, swmm6, openswmm, findings]
drafted_by: Claude (Anthropic), Fable 5.2
reviewed: 2026-12-25
---
**What it is.** The README of the `rdii/` folder in Bob's repository dickinsonre/swmm5-xsect-lean, on main at commit 3d7bfa8 (8 December 2026). It asks whether the RTK unit hydrograph ordinates in EPA SWMM 5.2.4 (`rdii.c`) and OpenSWMM 6.0.0-alpha.4 (`RDII.cpp`) sum to R, answers in Lean 4.24 (core only), and checks the answer in both compiled engines. Raw file: [raw/notes/swmm5-xsect-lean-rdii-readme-2026-12-08.md](../../raw/notes/swmm5-xsect-lean-rdii-readme-2026-12-08.md).

**How it was written.** Its AI-use section says Claude (Anthropic, Fable 5.2) did the work end to end at Bob's request: read both engines, wrote the Lean definitions and proofs, the Python transcription, test decks and runner, built and ran both engines, wrote the OpenSWMM 6 patch and its tests, and drafted the README. "The Lean kernel checked every theorem." Bob chose the target, asked for SWMM6 to be checked before any fix, and chose SWMM6 as the place for the fix. The theorems were not rebuilt for this wiki (Q134).

**Claims worth keeping** (copied from the file)
- No, not for every T, K and time step. For one unit of excess rain the engine returns R × S, with S = 1 + d²/(tPeak·t2) − e²/(tBase·t2), t2 = tBase − tPeak; d is the distance from the peak to the nearest rain-interval boundary and e is tBase mod interval. S = 1 exactly when the interval divides both tPeak and tBase.
- The causes, in rdii.c: mid-point sampling of the triangle (lines 1393-1398) and integer division that drops the last partial interval (`n = (UnitHyd[i].tBase[m][k] / rainInterval) + 1`, line 1024).
- 68 theorems, axioms `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`, no `native_decide`.
- Thirteen decks through stock 5.2.4 match the exact values to within 5 × 10⁻⁷, from −69% to +11%; routing continuity stays inside ±0.54% in all of them. Example: deck B (T 0.125 h, K 1, 5-min wet step) gives S = 10/9, engine 1.1111116, and the report's RDII Ratio prints 0.111 where R is 0.100.
- On a grid of 6,496 inputs, a 1-hour wet step puts 4,420 more than 0.1% off and 310 more than 5% off (range −27.0% to +11.1%); a 5-minute step puts 281 more than 0.1% off.
- OpenSWMM 6 (swmm6_rel 03becde) has the same three expressions; `uhOrd6_eq` proves its ordinate equals 5.2.4's, and it writes byte-identical RDII files on all 13 decks.
- Side findings: tBase is truncated to the second and loses one in 1,134 of the 6,496 grid pairs (deck H loses 1.83% of R); K = 0 and K < 0 are accepted with no warning (K = 0 returns 31% of R, K = −0.5 returns 50%).
- A fix as an OpenSWMM 6 option, off by default: `RDII_UH_METHOD CONSERVING`. Proved to sum to exactly 1; with the option absent the patched engine's output is byte-identical to the unpatched one. 18 GoogleTest cases written first. A patch file only; nothing pushed or proposed upstream (see S446).
- Not shown: rounding (the theorems are over rationals), monthly hydrograph sets, real models (no corpus census), observed flow.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [RDII unit hydrographs (RTK)](../concepts/rdii-unit-hydrographs.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
