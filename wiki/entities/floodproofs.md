---
title: "floodproofs (William Katzenmeyer's Lean proofs)"
type: entity
updated: 2026-12-23
sources: [S491, S492, S493, S490]
tags: [lean, formal-proofs, swmm5, swmm6, verification, repositories]
reviewed: 2026-12-25
---
FloodProofs is William M. Katzenmeyer's repository of Lean 4 proofs and tests for flood software, https://github.com/gpt-cmdr/floodproofs [S492](../sources/S492-floodproofs-readme.md). Its SWMM part has 29 theorems [S493](../sources/S493-floodproofs-swmm-readme.md). It is separate work from Bob's [SWMM-in-Lean set](../concepts/swmm-in-lean-set.md), on some of the same code.

**The two SWMM suites** [S493](../sources/S493-floodproofs-swmm-readme.md)

| Suite | Theorems | Subject | Goes with |
|---|---|---|---|
| T12 | 13 | side orifice at the crown | USEPA #248, openswmm.engine #244 |
| T13 | 16 | SLOT with a variable step | USEPA #247, openswmm.engine #245 |

T13 proves properties of the limiter as first proposed. The merged one uses a different budget and skips storage nodes, and the README says T13 makes no tested claim about it [S493](../sources/S493-floodproofs-swmm-readme.md).

**Where it meets Bob's work**
- T12 and SWMM5 Lean finding 13 both concern the orifice at its crown. The SWMM6 document counts 765 flow reversals in 12 hours on a side orifice deck, in both engines, at the 9 December commit [S491](../sources/S491-swmm6-lean-findings-document.md).
- T13 and S6-1 both concern the slot at long steps. Bob's recheck ran the merged limiter: SLOT with EXPLICIT at a 20 s variable step goes from 4.628% to −0.077% continuity, and a fixed 20 s step stays at 9.099% [S491](../sources/S491-swmm6-lean-findings-document.md). That is a test of the merged code, on one deck, where T13 has none.

**A useful difference in method.** FloodProofs labels each claim by rung: L1 for a proof about a model of the code, L2 when the compiled engine was tested too [S492](../sources/S492-floodproofs-readme.md). It has a second AI model family referee the first [S492](../sources/S492-floodproofs-readme.md). The Lean documents here give the same information in a table of proof, engine reproduction and tested patch for each finding [S490](../sources/S490-swmm5-lean-findings-document.md).

**Not compared here.** This wiki has not set the theorems of the two projects side by side.

See [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [swmm6-lean](swmm6-lean.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md).
