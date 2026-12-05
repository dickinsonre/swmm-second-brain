# Formal proofs for SWMM: an answer by Claude that Bob asked to have expanded into the second brain

**Status:** AI-written answer; its citations checked in part on 5 December 2026 (see `formal-proofs-citations-checked-2026-12-05.md`)
**Date:** 2026-12-04

## Bob's words
Bob Dickinson pasted the same answer twice into a Claude session on 4 December 2026. His words before it, as he typed them:

First message: "some swmm ideas form a chat based on a X post that I will delete - here is the claude answers"

Second message: "EXPAND THIS FOR MY SECOND BRAIN,"

## How this note was made
The answer below was written by Claude (Anthropic) in another chat, which started from an X post that Bob said he will delete. The post is not filed here. The other chat's model and date are not stated; the answer reached this repository through Bob's paste of 4 December 2026. Claude (Anthropic, Opus 5.5) copied Bob's two messages and the pasted answer into this file unchanged, including the answer's links. Nothing in the answer has been rerun by it; the check of its citations is a separate note. Bob has not yet read this file.

What is Claude's reading and not Bob's words: that "EXPAND THIS FOR MY SECOND BRAIN" is Bob's say to add this answer to `raw/` and to add the README of his public repository dickinsonre/swmm5-xsect-lean beside it.

## The answer, as Bob pasted it

How it helps with SWMM

1. Give engine functions addresses. A property written down once ("area never decreases with depth") stops being something you hunt for with model runs and becomes something a checker confirms. Your swmm5-xsect-lean repo is the proof of concept: 78 kernel-checked theorems on xsect.c and xsect.dat, with three defects that reproduce in the compiled 5.2.4 engine. Next candidates I'd pick: table interpolation, Preissmann slot width, node continuity. [github.com](https://github.com/dickinsonre/swmm5-xsect-lean)
2. Write the spec from hydraulics, not from the code. Buggy code drags an LLM-written spec along with it, so the verifier passes anyway; that was the pattern across 1,403 C programs checked with Frama-C. RECT_TRIANG is that kind of case: nothing in the code objects to a triangle taller than its section; only the hydraulics does. Your 50 years are the addressing scheme. [arxiv](https://arxiv.org/abs/2610.32053)[github.com](https://github.com/dickinsonre/swmm5-xsect-lean)
3. Turn proofs into oracles for the ports and the corpus. Two production plasma codes, WarpX and Smilei, turned out to have boundary and initialization errors once Lean-proved lemmas supplied the reference values, errors that had slipped past energy-balance checking. One stated property can check your C++, Rust, Fortran, C#, Python, TypeScript and Java engines and the SWMM6 ports alike. A .out diff only shows that engines agree, not that they are right. [arxiv.org](https://arxiv.org/abs/2611.23319)
4. Prefer descriptions where the property cannot fail. The sMax finding is the cleanest illustration: a constant and a table describing the same peak, and disagreeing for egg, horseshoe and semi-elliptical. Derive one from the other and that defect class is gone. Search often exists only because of how a problem was first written down, a point even a skeptic of AI mathematics grants; your Ramanujan's Pipe series replacing a lookup is the same move. [github.com](https://github.com/dickinsonre/swmm5-xsect-lean)[Substack](https://singulargrit.substack.com/p/ai-is-not-doing-mathematics-it-is)
5. Don't rebuild the plain-English layer. It is already published:
   * One 2026 system hit up to 98.3% success on 60 Astlingen queries. [sciencedirect](https://www.sciencedirect.com/science/article/pii/S0301479726020797)
   * Another runs calibration through a supervisor and three specialist agents. [iwaponline](https://iwaponline.com/wst/article/doi/10.2166/wst.2026.365/113873/Call-my-agents-multi-agent-LLM-based-calibration)
   * An MCP server for SWMM was shown at HIC 2026. [kwrwater](https://www.kwrwater.nl/en/actueel/agentic-water-modelling-took-the-spotlight-at-hic-2026/)
   * In the Agentic SWMM paper the numbers still come from the engine, not the language model. [doi](https://doi.org/10.3390/aieng1010005)
From their abstracts, these score how well the agent drives SWMM, not whether the engine is right. That is your lane.
6. The meta-skill, concretely. "Describing describing a problem" for SWMM is a one-page claim template: function, input domain, property, tolerance, evidence. Your OpenSWMM threads are the raw material, since each recurring forum failure can become a named, checkable claim.

Where it doesn't carry over

* Reals versus doubles. Rationals in Lean against doubles in C is the gap your README already flags. [github.com](https://github.com/dickinsonre/swmm5-xsect-lean)
* You would be early. CFL limits, finite-volume stability and floating-point error analysis already exist as an MIT-licensed Lean 4 library formalized from LeVeque and Higham, but its page shows no shallow-water or Saint-Venant module (I read only part of that long page). [github](https://github.com/the-numerical-proving-ground/lean-computational-mathematics)
* "True by construction" stops at the engine. Whether a model matches a real sewer is still calibration and judgment; no proof covers Manning's n.
