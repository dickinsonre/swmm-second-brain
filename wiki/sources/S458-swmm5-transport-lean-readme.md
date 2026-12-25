---
title: "S458: swmm5-transport-lean, the Transport conduit step checked in Lean 4 against the engine (README, commit a4be746)"
type: source
raw: raw/notes/swmm5-transport-lean-readme-2026-12-15.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [lean, formal-proofs, transport, kinematic-wave, continuity, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-transport-lean at commit a4be746 (15 December 2026). The SWMM4 Transport conduit step in [swmm5-transport](../entities/swmm5-transport.md) v0.1 (`src/solver/tranrout.c`), written in Lean 4 and checked against the compiled engine step by step. Companion to [swmm4-lean](../entities/swmm4-lean.md). Raw file: [raw/notes/swmm5-transport-lean-readme-2026-12-15.md](../../raw/notes/swmm5-transport-lean-readme-2026-12-15.md).

**How it was written.** Its AI-use section: built with Claude on 15 December 2026 (stages 1 to 3) at Bob's request. Claude chose the theorems, wrote the Lean, two instrumentation patches, run scripts and checker, ran them and wrote the README. "No person has yet reviewed the Lean line by line. Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 60 theorems, no `sorry`; core Lean 4.24.0; exact rationals.
- The checker ran on 3,756,781 conduit steps from 11 test cases and 47 corpus models (61 drawn; 14 route no conduit through Transport). Every step matched the Lean definitions; 98,615 of 98,615 runs of steps showed exactly the gap `Measure.run_gap` predicts. 0 mismatches over 32,712 rule -3 steps and 166 rule -2 steps; rule -1 never fired.
- **T-L1.** The intake is not monotone: offered exactly `PsiMax·Qf` a conduit takes all of it; offered more, it takes only `Qs`. The step is at least `(PsiMax − 1)·Qs`, 7.6% of full flow for a circle; 17.2 cfs offered goes in, 17.3 cfs offered sends 16.0 in and leaves 1.3 at the manhole. Transport's own rule, kept on purpose.
- **T-L2.** Transport's continuity error comes from its no-root rules; in 52 of 57 runs the rules' misses are the run's continuity error. Rule -3 always makes water. Transport has the same rule in SWMM 4.4H, so this is Transport's error, not a porting defect.
- **F-T1.** SWMM5's `circ_getAofS` returns the full area for any section factor at or above full; `tranrout.c` bisects on the rising limb instead. Stock kinematic wave does not call the inverse above full. swmm5-kw v1.3's ENVELOPE option does, so for circular pipes and force mains its inlet area between full and maximum flow is stock's.
- **T-L3.** Storage units lose water under kinematic wave, in stock SWMM5 too. `updateStorageState` sets the volume from one outflow (`flowrout.c` 769) and the outlet links book another (`flowrout.c` 381). In Training/Exercise8_SurchargedWeirs the two units lose 246,340.709 and 300,237.613 ft³, "the run's whole 7.81%"; stock EPA 5.2.4 KINWAVE loses 9.179%. "This is swmm5-kw's finding F4, now measured exactly."
- **T-L4.** The dry rule deletes what the zero clamp made: in TORONTO1 rule -3 makes 25,231 ft³ and the dry rule deletes 22,806 ft³.
- The report's link volume `0.5·(A1+A2)·L` differs from the four-point step's measure only at the ends of a run: 552.6 ft³ in extran1, 946.7 in EXAM21, 175.3 in ALL_Outfall_Types.
- Stage 3 accounts for the five unexplained runs with nothing left (Exercise8 547,302 ft³; TORONTO1 −1,640; extran1 −3,050; EXAM21 1,121; ALL_Outfall_Types −278). The columns add up (our check).

**Limits it states.** Only the five runs were traced in stage 3. No root is proved to exist (core `Rat` has no intermediate value theorem). Cross-section functions enter as hypotheses. The storage mismatch was measured in doubles, not by the Lean checker.

**Feeds:** [swmm5-transport-lean](../entities/swmm5-transport-lean.md), [swmm5-transport](../entities/swmm5-transport.md), [swmm5-kw](../entities/swmm5-kw.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
