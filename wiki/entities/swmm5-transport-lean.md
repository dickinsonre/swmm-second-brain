---
title: "swmm5-transport-lean (the Transport conduit step in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S458]
tags: [lean, formal-proofs, transport, kinematic-wave, continuity, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5-transport-lean writes the conduit step of [swmm5-transport](swmm5-transport.md) v0.1 in Lean 4 and checks it against the compiled engine step by step: 60 theorems, stages 1 to 3, 15 December 2026 [S458](../sources/S458-swmm5-transport-lean-readme.md). The README says Claude did the work at Bob's request and no person has reviewed the Lean line by line [S458](../sources/S458-swmm5-transport-lean-readme.md).

**The check.** An instrumented engine logs every conduit step with each double written so it reads back exactly, and a Lean checker replays it in exact rationals: 3,756,781 steps from 11 test cases and 47 corpus models, every one matching [S458](../sources/S458-swmm5-transport-lean-readme.md).

**Findings** [S458](../sources/S458-swmm5-transport-lean-readme.md)

| ID | What | Whose |
|---|---|---|
| T-L1 | The intake is not monotone: offered 17.2 cfs a test pipe takes it all; offered 17.3 cfs it takes 16.0 and leaves 1.3 at the manhole | Transport's rule, kept on purpose |
| T-L2 | The continuity error is the water made or lost by the no-root rules, in 52 of 57 runs; rule -3 always makes water | Transport's, also in SWMM 4.4H |
| F-T1 | SWMM5's `circ_getAofS` is not an inverse above full | SWMM5; swmm5-kw v1.3's ENVELOPE option calls it there |
| T-L3 | Storage units lose water under kinematic wave because the volume uses one outflow and the outlet books another; Exercise8's 7.81 % is all of it | stock SWMM5 (9.179 % on the same model); swmm5-kw's F4 |
| T-L4 | The dry rule deletes most of what the zero clamp made: 22,806 of 25,231 ft³ in TORONTO1 | SWMM 4.4H's rules |

**Why it matters here.** T-L3 is [swmm5-kw](swmm5-kw.md)'s finding F4, "now measured exactly" [S458](../sources/S458-swmm5-transport-lean-readme.md). See [Continuity is not validation](../concepts/continuity-is-not-validation.md), [swmm4-lean](swmm4-lean.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
