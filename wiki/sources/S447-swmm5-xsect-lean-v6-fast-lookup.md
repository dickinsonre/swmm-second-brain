---
title: "S447: OpenSWMM 6's fast table lookup, proved equal in Lean 4 and measured"
type: source
raw: raw/notes/swmm5-xsect-lean-v6-fast-lookup-2026-12-09.md
kind: note
author: Robert Dickinson
published: 2026-12-09
ingested: 2026-12-12
tags: [lean, formal-proofs, swmm6, openswmm, cross-sections, performance, findings]
drafted_by: Claude (Anthropic), Fable 5.2
reviewed: 2026-12-25
---
**What it is.** `V6.md` on the branch `v6-fast-lookup` of dickinsonre/swmm5-xsect-lean (commit 609a8ce, 9 December 2026; the branch is not merged into main). It transcribes OpenSWMM 6's two geometry-table lookups into Lean and measures them compiled. Raw file: [raw/notes/swmm5-xsect-lean-v6-fast-lookup-2026-12-09.md](../../raw/notes/swmm5-xsect-lean-v6-fast-lookup-2026-12-09.md).

**How it was written.** Its AI-use section says Claude (Fable 5.2) did the update end to end at Bob's request on 2026-12-08: the 5.2.4 profile, the OpenSWMM 6 reading, the Lean transcriptions and 29 proofs, the C++ and Python checks, two engine builds and the runs, and the write-up. Bob chose the question and the engine.

**Claims worth keeping** (copied from the file)
- A profile of EPA 5.2.4 on twelve corpus models: no single function dominates; `lookup()` in xsect.c is the largest at 5 to 33% of run time on the nine network-dominated dynamic-wave models.
- OpenSWMM 6 (swmm6_rel 03becde) has `lookup_exact` (three divisions, shipped) and `lookup_fast` (multiplications, opt-in, marked "NOT bit-exact"). 29 theorems: the two are equal for every x ≥ 0 on any table (`lookupFast_eq_exact`); the 6.0 exact routine is 5.2.4's `lookup()`; all 41 OpenSWMM 6 tables pass the low-end slope test (`all_jumpFree`), so the 5.2.4 egg-shape jump is gone in OpenSWMM 6.
- 22 of the 41 tables differ from EPA 5.2.4: the seven masonry shapes were regenerated in OpenSWMM issue #27.
- Compiled, the two differ by at most 6.1 × 10⁻¹⁶ over 119,010,962 evaluations, and are equally close to the exact value (worst 5.5 × 10⁻¹⁶ and 5.3 × 10⁻¹⁶).
- Speed: 1.16 to 1.42 times faster per call; whole runs about 3% faster, resolved on one of three decks.
- Whole-model results move when the fast lookup is switched on by as much as when every Manning n is multiplied by (1 + 10⁻¹⁴): on 3000_NodeModel, 11.8% against 11.1% of conduits moving more than 10% at their worst instant. EPA 5.2.4 shows the same sensitivity (10.4%) while reporting routing continuity of −0.26%.
- Side finding 7: the regenerated masonry section-factor tables peak at index 49, one row above where `invLookup` cuts them, so the returned area sits 0.25 to 0.8% below the table peak (egg 0.57%).
- Seen, not investigated: `Greenville_all_SWMM5_Features.inp` stops in 6.0.0-alpha.4 with ERROR 119 for Link 1307, a VERT_ELLIPSE with Geom2 = 0, which EPA 5.2.4 runs.
- Not shown: double rounding is measured, not proved; transcription is by hand; one machine for timing; no observed data.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
