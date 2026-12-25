---
title: "SwmmDynwave (Lean 4 model of SWMM 5.2.4 routing and runoff)"
type: entity
updated: 2026-12-12
sources: [S448, S425]
tags: [lean, formal-proofs, swmm5, dynamic-wave, runoff, verification, repositories]
reviewed: 2026-12-25
---
SwmmDynwave is the second Lean library in Bob's repository dickinsonre/swmm5-xsect-lean, beside the cross-section work of [swmm5-xsect-lean](swmm5-xsect-lean.md). It sits on the branch `stage1-dynwave-order-independence` (commit f07d95f, 12 December 2026), which is not merged into main [S448](../sources/S448-swmmdynwave-lean-readme.md). The README describes the work as Claude's (Fable 5.2, then Opus 5.5), with Bob choosing the target: an AI-written text, and every engine run in it is Claude's, not rerun for this wiki [S448](../sources/S448-swmmdynwave-lean-readme.md).

**What it covers.** One routing step of `dynwave_execute` with its five loops and every node type; the variable time step; the kinematic wave and steady flow loop; subcatchment runoff with Horton, Green-Ampt and curve number; RDII for one triangle; groundwater; first passes at water quality, LID, snow, regulators, culverts, control rules, street inlets and climate [S448](../sources/S448-swmmdynwave-lean-readme.md). Weirs, orifices, pump curves, the ODE solvers, cross-section geometry, `exp`, `pow` and `log` enter as parameters [S448](../sources/S448-swmmdynwave-lean-readme.md). Engine: tag v5.2.4, commit 7952ca8; Lean 4.24.0, core only [S448](../sources/S448-swmmdynwave-lean-readme.md).

**The method.** Each piece of C is transcribed into Lean, properties are proved, and the Lean function is then run against the compiled engine on recorded calls [S448](../sources/S448-swmmdynwave-lean-readme.md):

| Lean function | Engine calls compared | Largest relative difference |
|---|---|---|
| `momentum` | 11,113 | 5.3e-16 |
| `junctionDepth` | 13,863 | 1.9e-16 |
| `setNodeDepth` | 31,233 | 2.4e-13 |
| `curveNumber` | 4,040 | 1.2e-12 |
| Green-Ampt | 3,304 + 57,600 + 51,840 | within 3e-11 |

**What it proves.**
- Order: the parallel loops of a dynamic wave step give the same answer in any order. In doubles this holds for thread count; for link numbering only in exact arithmetic. In the engine, 1 to 8 threads and junction shuffles were bit-identical, and a conduit shuffle moved 75% of values on a grid by up to 1.8e-10 relative [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Signs: `dqdh`, `sumdqdh` and `oldSurfArea` never go negative over a step; no node depth or overflow is ever negative; no infiltration method takes more water than is there [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Exceptions: pumps sharing a wet well break order independence, proved by counterexample and seen in the engine [S448](../sources/S448-swmmdynwave-lean-readme.md).

**What it found.** Defects 5 to 22, numbered after the four of SwmmXsect, listed on [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md). Several show a run whose continuity error looks clean while the answer is wrong: 24% less pond seepage at 0.002% (finding 9), a 7.2% imbalance printed as 0.000% (finding 22) [S448](../sources/S448-swmmdynwave-lean-readme.md). See [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md).

**The counts.** The README's opening says 154 theorems and eighteen defects; its body runs to finding 22 and its review tests name findings 23 to 31; the findings document from the same branch says 185 theorems as of 9 December [S448](../sources/S448-swmmdynwave-lean-readme.md). Q144.

**Limits it states.** Not a verified engine; not convergence; sequential orders only; `linkFlow` and `initNode` unchecked against the engine; stages 5 to 7 are first passes [S448](../sources/S448-swmmdynwave-lean-readme.md).

**Not yet ingested.** The branch's findings document, "SWMM5 Lean Findings.docx", is in raw/notes as text (about 17,000 words) and waits for a chapter-by-chapter ingest.

See [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [Swmm5Plus Lean](swmm5plus-lean.md).
