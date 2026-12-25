---
title: The SWMM-in-Lean set
type: concept
updated: 2026-12-23
sources: [S425, S448, S449, S454, S455, S456, S458, S460, S461, S462, S463, S464, S489, S490, S491, S493]
tags: [lean, formal-proofs, verification, findings, repositories]
reviewed: 2026-12-25
---
Two of the READMEs call it "the SWMM-in-Lean set": one Lean 4 project per engine, from SWMM 1 to EPANET 2.3 [S463](../sources/S463-epanet23-lean-readme.md), [S462](../sources/S462-hecras1d-lean-readme.md). By 19 December 2026 it had grown past the four SWMM5 and SWMM5+ projects on [Formal proofs for SWMM](formal-proofs-for-swmm.md). Every README in the set says Claude did the work at Bob's direction. Four say outright that no person has checked the Lean against the code line by line [S458](../sources/S458-swmm5-transport-lean-readme.md), [S461](../sources/S461-swmm5-raspipe-lean-readme.md), [S462](../sources/S462-hecras1d-lean-readme.md), [S463](../sources/S463-epanet23-lean-readme.md); none reports that a person has (Q145).

**The projects, as their READMEs give them**

| Project | Engine | Theorems | Tied to the program by |
|---|---|---|---|
| [swmm1-lean](../entities/swmm1-lean.md) | SWMM 1, 1971 listing | 476 | Z3 and sympy restatements, 614 cards against the C, the whole program rebuilt and run [S454](../sources/S454-swmm1-lean-readme.md) |
| [extran3-lean](../entities/extran3-lean.md) | EXTRAN III, 1981 listing | 173 | harness values (51, none different), 164 decks beside SWMM 5.2.4 [S455](../sources/S455-extran3-lean-readme.md) |
| [swmm4-lean](../entities/swmm4-lean.md) | SWMM 4.4H, 2004 | 123 (build line) | a checker replaying instrumented Fortran routines [S456](../sources/S456-swmm4-lean-readme.md) |
| [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md) | EPA SWMM 5.2.4 cross-sections | 78 | an engine probe [S425](../sources/S425-swmm5-xsect-lean-readme.md) |
| [SwmmDynwave](../entities/swmmdynwave-lean.md) | EPA SWMM 5.2.4 routing and runoff | see Q144 | recorded engine calls [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| [swmm5-transport-lean](../entities/swmm5-transport-lean.md) | swmm5-transport | 60 | 3,756,781 logged conduit steps [S458](../sources/S458-swmm5-transport-lean-readme.md) |
| [swmm5-raspipe-lean](../entities/swmm5-raspipe-lean.md) | SWMM5 RASPIPE | 174 | four C functions extracted and run, 39,643 values [S461](../sources/S461-swmm5-raspipe-lean-readme.md) |
| [Swmm5Plus Lean](../entities/swmm5plus-lean.md) | SWMM5+ | 206 | gfortran runs [S449](../sources/S449-swmm5plus-lean-readme.md) |
| [swmm6-lean](../entities/swmm6-lean.md) | OpenSWMM 6.0.0-alpha.4 | 172 | 128,122 recorded node-update calls, corpus runs [S464](../sources/S464-swmm6-lean-readme.md) |
| [hecras1d-lean](../entities/hecras1d-lean.md) | HEC-RAS 1D pipe method, as published | 128 | hypotheses tested on HEC-RAS 7.0.2's own tables [S462](../sources/S462-hecras1d-lean-readme.md) |
| [epanet23-lean](../entities/epanet23-lean.md) | EPANET 2.3 | 170 | C harnesses on v2.3, v2.3.5 and dev [S463](../sources/S463-epanet23-lean-readme.md) |

**A different trust base.** [swmm5-xsect-rattle](../entities/swmm5-xsect-rattle.md) is not Lean. Its AnTT specification matches EPA's IEEE doubles bit for bit, where every Lean project above works in exact rationals; its Rattle port is not yet compiled [S460](../sources/S460-swmm5-xsect-rattle-readme.md).

**What reached the engines' owners**
- OpenSWMM fixed S6-3 and S6-7; issue #268 cites swmm6-lean [S464](../sources/S464-swmm6-lean-readme.md).
- RASPIPE's F2 and F3 fixes were merged by Bob on 15 December 2026 [S461](../sources/S461-swmm5-raspipe-lean-readme.md).
- EPANET's F2 had already been fixed by Lew Rossman in v2.3.3. F1, F5 and F6 have not been raised with the maintainers [S463](../sources/S463-epanet23-lean-readme.md).
- None of the HEC-RAS findings has been raised with HEC [S462](../sources/S462-hecras1d-lean-readme.md).

**Three findings that land on a rule, not a bug.** Some results show a printed number does not mean what it seems.
- SWMM 5's continuity line for a RASPIPE run is a booking term, not the solver's error [S461](../sources/S461-swmm5-raspipe-lean-readme.md).
- Transport's continuity error is the water its no-root rules make or lose, the same in SWMM 4.4H [S458](../sources/S458-swmm5-transport-lean-readme.md).
- EXTRAN III and SWMM 5.2.4 share a surcharge iteration whose answer depends on where the pass limit stops it [S455](../sources/S455-extran3-lean-readme.md).

See [Continuity is not validation](continuity-is-not-validation.md).

**What none of them shows.** All of them except the Rattle spec work in exact rationals, not the engines' floating point. All of them read the code, or HEC's manual, to write each Lean function [S454](../sources/S454-swmm1-lean-readme.md), [S462](../sources/S462-hecras1d-lean-readme.md), [S464](../sources/S464-swmm6-lean-readme.md). Of their findings documents, the SWMM5 one [S490](../sources/S490-swmm5-lean-findings-document.md) and the SWMM6 one [S491](../sources/S491-swmm6-lean-findings-document.md) are held here, at Bob's choice [S489](../sources/S489-note-pile-card-choices-round-two.md); the SWMM5+ one is in raw/ and not read. William Katzenmeyer's [floodproofs](../entities/floodproofs.md) is separate work with 29 SWMM theorems [S493](../sources/S493-floodproofs-swmm-readme.md).

See [Lean findings in EPA SWMM 5.2.4](lean-findings-swmm524.md), [The SWMM findings register](findings-register.md).
