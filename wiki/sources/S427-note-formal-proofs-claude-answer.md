---
title: "S427: note, formal proofs for SWMM, an answer by Claude that Bob filed (4 December 2026)"
type: source
raw: raw/notes/formal-proofs-for-swmm-claude-answer-2026-12-04.md
kind: note
author: Robert Dickinson
published: 2026-12-04
ingested: 2026-12-05
tags: [formal-proofs, verification, ai, swmm5, swmm6]
drafted_by: Claude (Anthropic), in another chat; Bob's two messages typed in by Claude
reviewed: 2026-12-25
---
**What it is.** An answer Claude wrote in another chat, started from an X post Bob said he will delete, on how formal proofs could help SWMM: six ideas and three limits. Bob pasted it twice on 4 December 2026, the second time with "EXPAND THIS FOR MY SECOND BRAIN,". The post is not filed. Raw file: [raw/notes/formal-proofs-for-swmm-claude-answer-2026-12-04.md](../../raw/notes/formal-proofs-for-swmm-claude-answer-2026-12-04.md).

**How it was written.** All of the answer is AI-written text; only Bob's two short messages are his. Every claim below is an AI-written passage, not checked against the code, unless [S426](S426-note-formal-proofs-citations-checked.md) or [S425](S425-swmm5-xsect-lean-readme.md) backs it, as marked.

**Claims worth keeping**
1. A property written once ("area never decreases with depth") becomes something a checker confirms instead of something hunted for with runs. swmm5-xsect-lean is the proof of concept, "78 kernel-checked theorems ... with three defects that reproduce in the compiled 5.2.4 engine" (backed by [S425](S425-swmm5-xsect-lean-readme.md) and, for the engine reruns, [S426](S426-note-formal-proofs-citations-checked.md)). Next candidates it names: table interpolation, Preissmann slot width, node continuity.
2. Write the specification from hydraulics, not from the code: buggy code drags an LLM-written specification along with it, the pattern across 1,403 C programs checked with Frama-C (backed by [S426](S426-note-formal-proofs-citations-checked.md)). RECT_TRIANG is that kind of case: "nothing in the code objects to a triangle taller than its section; only the hydraulics does."
3. Proofs as oracles for the ports and the corpus. WarpX and Smilei had boundary and initialization errors that energy-balance checks missed, found once Lean-proved results gave reference values (backed by [S426](S426-note-formal-proofs-citations-checked.md)). "A .out diff only shows that engines agree, not that they are right."
4. Prefer descriptions where the property cannot fail: the `sMax` constants and the tables describe the same peak and disagree for egg, horseshoe and semi-elliptical (backed by [S425](S425-swmm5-xsect-lean-readme.md)); derive one from the other and that class of defect is gone.
5. The plain-English layer is already published: 98.3 % on 60 Astlingen queries; calibration by a supervisor and three agents (not confirmed); an MCP server for SWMM at HIC 2026; Agentic SWMM, where the numbers come from the engine. "These score how well the agent drives SWMM, not whether the engine is right."
6. A one-page claim template: function, input domain, property, tolerance, evidence. Recurring OpenSWMM forum failures as named, checkable claims.
- Limits: rationals in Lean against doubles in C (the README says so, [S425](S425-swmm5-xsect-lean-readme.md)); an MIT-licensed Lean 4 numerical-methods library with no shallow-water module (not confirmed); "no proof covers Manning's n".

**Feeds:** [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [AI agents that drive SWMM](../concepts/ai-agents-that-drive-swmm.md), [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Open questions](../open-questions.md) (Q133, Q135).
