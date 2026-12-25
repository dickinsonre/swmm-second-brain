---
title: Formal proofs for SWMM
type: concept
updated: 2026-12-23
sources: [S427, S425, S426, S424, S22, S434, S445, S447, S448, S449, S454, S460, S463, S464, S492, S493]
tags: [verification, formal-proofs, swmm5, swmm6, ai]
reviewed: 2026-12-25
---
A formal proof states a property of the engine code once and has a checker confirm it for every input, where a model run can only find counterexamples one at a time. In this wiki the idea comes from a Claude answer Bob filed, six ideas and three limits, all AI-written passages [S427](../sources/S427-note-formal-proofs-claude-answer.md), and it has one worked example: [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), 78 Lean 4 theorems on SWMM 5.2.4's cross-sections [S425](../sources/S425-swmm5-xsect-lean-readme.md).

**The six ideas, and what backs each here**

| # | The idea (AI-written passage [S427](../sources/S427-note-formal-proofs-claude-answer.md)) | What backs it |
|---|---|---|
| 1 | Give engine functions addresses: a property such as "area never decreases with depth", written once, is confirmed by a checker | All 15 area and depth tables proved strictly increasing [S425](../sources/S425-swmm5-xsect-lean-readme.md). The answer's next candidates (table interpolation, Preissmann slot width, node continuity) have not been tried (Q135) |
| 2 | Write the specification from hydraulics, not from the code, because buggy code drags an LLM-written specification along | In a study of 1,403 C programs, 903 of them incorrect, misled specifications outnumbered weak ones among the false passes [S426](../sources/S426-note-formal-proofs-citations-checked.md). RECT_TRIANGULAR is such a case: the code accepts a 1.5 ft triangle in a 1 ft section with no warning [S426](../sources/S426-note-formal-proofs-citations-checked.md) |
| 3 | Proofs as references for the ports: "A .out diff only shows that engines agree, not that they are right" | In two plasma codes, errors that global energy checks missed showed up against Lean-proved reference values [S426](../sources/S426-note-formal-proofs-citations-checked.md). See below |
| 4 | Prefer descriptions where the property cannot fail: derive the constant from the table | The `sMax` multipliers 1.065, 1.077 and 1.045 against table peaks 1.06517, 1.07694 and 1.05 [S425](../sources/S425-swmm5-xsect-lean-readme.md), read again from `xsect.dat` [S426](../sources/S426-note-formal-proofs-citations-checked.md) |
| 5 | Do not rebuild the plain-English layer; the published agents score how well they drive SWMM, not whether the engine is right | See [AI agents that drive SWMM](ai-agents-that-drive-swmm.md) |
| 6 | A one-page claim template: function, input domain, property, tolerance, evidence; recurring forum failures become named, checkable claims | Not yet tried. See [The missing specification](the-missing-specification.md) and [OpenSWMM.org (the forum)](../entities/openswmm-forum.md) |

**Idea 3 against this wiki's own runs.** Five translations of EPA SWMM 5.2.4 are identical to it, byte for byte, on 38 of 38 left-out models [S424](../sources/S424-note-gate38-fast-ports.md). The egg-shaped jump and the rect-triangular full area are in EPA's own `xsect.c` [S425](../sources/S425-swmm5-xsect-lean-readme.md), so agreement with EPA cannot reveal them; no source here has checked a translation against the Lean findings. This is the point of [Agreement Is the Null](../entities/agreement-is-the-null.md).

**Idea 6 has a precedent in the sources.** [S22](../sources/S22-li-ten-problems.md) says "A specification, a shared model set like your 1,729-model corpus, and a certify step would fix more of this list than any new solver."

**Where it does not carry over** (AI-written passages [S427](../sources/S427-note-formal-proofs-claude-answer.md))
- Reals against doubles. The proofs are over exact rationals and the C runs in `double`; the engine probe shows the findings survive floating point [S425](../sources/S425-swmm5-xsect-lean-readme.md), and the same probe gave the same digits on the v5.2.4 tag [S426](../sources/S426-note-formal-proofs-citations-checked.md).
- Being early: a Lean 4 library of CFL limits, finite-volume stability and floating-point error analysis exists, with no shallow-water module. Not confirmed (Q133).
- Proofs stop at the engine. Whether a model matches a real sewer is calibration and judgment; "no proof covers Manning's n". See [Calibration, validation and uncertainty](calibration-validation-uncertainty.md).

**Not in the sources.** Lean is a proof assistant: a program that checks every step of a proof against a small trusted core, its kernel. A "kernel-checked" theorem is one that core accepted.

**A census before a proof.** The 1729 corpus census applied the Lean-law idea without Lean: EPA 5.2.4's reader rules, checked against EPA on 4,690 lines with none wrong [S434](../sources/S434-note-corpus-1729-census-epa524.md). Its note suggests that what is left for a proof is the cross-section routine, the outfall token rule and the gage interval, not the lookups (AI-written passage) [S434](../sources/S434-note-corpus-1729-census-epa524.md). See [The 1729 corpus census](corpus-census-against-epa-reader.md).

See [Continuity is not validation](continuity-is-not-validation.md), [The byte-for-byte gate](byte-for-byte-gate.md), [The SWMM findings register](findings-register.md).

**Added 12 December 2026: what came next.** The Lean work went on in four directions, each described in an AI-drafted README that says Bob chose the target. RTK: 68 theorems that the ordinates sum to R × S [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md). OpenSWMM 6's table lookups: 29 theorems that its fast lookup equals its exact one [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md). [SwmmDynwave](../entities/swmmdynwave-lean.md): routing, runoff and the rest of 5.2.4, transcribed and then run against the engine call by call, with findings 5 to 22 [S448](../sources/S448-swmmdynwave-lean-readme.md). [Swmm5Plus Lean](../entities/swmm5plus-lean.md): 206 theorems on SWMM5+'s kernels, 22 defects [S449](../sources/S449-swmm5plus-lean-readme.md). All of them keep the same trust base, Lean 4.24.0 core with three standard axioms, and all of them state that rationals are not doubles. The SwmmDynwave method adds a second leg: each Lean function is compared with the compiled engine on recorded calls, to 5.3e-16 relative for `momentum` [S448](../sources/S448-swmmdynwave-lean-readme.md). See [Lean findings in EPA SWMM 5.2.4](lean-findings-swmm524.md).

**Added 19 December 2026.** The work spread to every engine Bob's apps run: SWMM 1, EXTRAN III, SWMM 4.4H, Transport in SWMM5, RASPIPE, OpenSWMM 6, the HEC-RAS pipe method and EPANET 2.3. The first step in Rattle also began, against EPA's doubles rather than rationals. The table of projects is on [The SWMM-in-Lean set](swmm-in-lean-set.md) [S454](../sources/S454-swmm1-lean-readme.md), [S460](../sources/S460-swmm5-xsect-rattle-readme.md), [S463](../sources/S463-epanet23-lean-readme.md), [S464](../sources/S464-swmm6-lean-readme.md).

**Added 23 December 2026: a second author.** William Katzenmeyer's [floodproofs](../entities/floodproofs.md) has 29 SWMM theorems, on the side orifice at its crown and on the slot with a variable step [S493](../sources/S493-floodproofs-swmm-readme.md). It separates a proof about a model of the code (L1) from tests of the compiled engine (L2), and calls only the second "the code-verification evidence proper" [S492](../sources/S492-floodproofs-readme.md).
