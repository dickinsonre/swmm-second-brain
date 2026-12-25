---
title: "S434: note, the 1729 corpus read by EPA SWMM 5.2.4's own reader rules (run, 9 December 2026)"
type: source
raw: raw/notes/corpus-1729-census-epa524-2026-12-09.md
kind: note
author: Robert Dickinson
published: 2026-12-09
ingested: 2026-12-09
tags: [corpus, swmm5, verification, run, cross-sections, rainfall, units, lean]
drafted_by: Claude (Anthropic), from runs it made at Bob's request
reviewed: 2026-12-25
---
**What it is.** The record of a census of all 4,540 `.inp` files in the [1729 corpus](../entities/corpus-1729.md) at commit eb6e08d, read by rules copied from the EPA SWMM 5.2.4 source and then checked against EPA 5.2.4 itself. Bob asked for it ("Go ahead") after an offer modelled on the Lean formalisation of Canadian federal law. Raw file: [raw/notes/corpus-1729-census-epa524-2026-12-09.md](../../raw/notes/corpus-1729-census-epa524-2026-12-09.md).

**How it was written.** By Claude, from its own runs: every number is copied from the run's output files or EPA's report files. The engine is swmm-toolkit 0.17.0 (report header "Build 5.2.4"); the source quoted is the v5.2.4 tag. The section "What is worth putting in Lean" is Claude's view, not a run: an AI-written passage.

**Claims worth keeping** (from the run)
- The corpus: 4,540 decks, 3,816 distinct by SHA-256; 1,810,964 nodes, 1,787,568 links, 538,017 subcatchments; 22,604,257 references resolved.
- 619 decks opened in EPA 5.2.4 (`swmm_open`, no routing): the flagged ones and 200 drawn at random (seed 1729). EPA confirmed 3,485 ERROR 209 lines, 751 ERROR 207 lines and 454 refused cross-section lines; 0 lines the census flagged went unrefused where EPA reached them. 381,930 predicted 209 lines and 15,041 cross-section lines were masked (EPA stops at 100 errors or at a first-pass error). One deck disagrees: IO-20, where EPA prints "undefined object" for a bad number, the defect that deck was written to show.
- 787 distinct cross-section cases in one-conduit decks: 693 refused, 68 given the standard size, 26 accepted, all as predicted.
- 618,462 engine-read references point at nothing, in 114 decks; counting distinct decks (551,020 in 107), 10 decks hold 91.5 %. 45,164 more point at nothing only in map sections.
- 10,728 of the dangling names are `*`. EPA reads `*` as "none" only for a divider's diverted link, a pump curve, a co-pollutant and an LID drain-to or report file (node.c:1147 against subcatch.c:166).
- Duplicates: 1,053 lines of duplicate names (ERROR 207) in 29 decks; with no message, 196 split curve or series blocks, 824 second rows for one object, and 4,747 nodes with more than one row read as FLOW in [DWF] or [INFLOWS].
- Cross sections: 15,503 lines refused (12,540 with Geom1 0 or less), reported as ERROR 211 "invalid number" with no number shown (link.c:247); 774 read as something else with no message, among them 450 ellipse or arch lines whose Geom2 = 0 turns Geom1 into a standard size code (xsect.c:553, 581, 609).
- An outfall line with both a YES flap gate and a route-to loses the gate (node.c:1392 to 1401). Measured: with the gate alone, minimum flow 0.000 cfs and J1 depth 2.000 ft; with gate and route-to, -0.253 cfs and 4.685 ft, the same as with no gate.
- A [DWF] or [INFLOWS] constituent that starts with FLOW and names no pollutant is read as FLOW (inflow.c:264); 8 FLOW_EXPANSION rows in one deck and its copy.
- 192 decks carry sections EPA 5.2.4 does not know (mostly SWMM6 2D sections) and 62 carry unknown [OPTIONS] keywords; both stop EPA in the first pass.
- 67 used rain gages record faster than their series step; EPA warns (WARNING 09) and, for the 49 with intensity data, applies each value for one gage interval. Measured on an OpenSWMM test deck: 1.000 in of 4.0 in, 25 %. 44 of the 49 are in the OpenSWMM review and engine test folders.
- Twins: 428 families of decks with the same links, 1,719 decks. In 16 of 28 pairs that differ in unit system, [JUNCTIONS] and [CONDUITS] are identical line for line, so feet are read as meters. Greenville SI is one: conduit 1307 is 216.079577 long in both decks.

**Limits it states.** No check of every number, of keywords inside data lines, of control rule grammar beyond object names, or of results. Masked lines rest on rules confirmed elsewhere in the run. The silent readings come from the source; two were measured. Twin families are compared with their most common member. Counts are of decks, many of them generated stress decks and defect reproducers.

**Feeds.** [The 1729 corpus census](../concepts/corpus-census-against-epa-reader.md), [What EPA SWMM 5.2.4 reads differently from what a line says](../concepts/epa-524-silent-readings.md), [1729 corpus](../entities/corpus-1729.md), [Conduit cross-sections](../concepts/conduit-cross-sections.md), [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [How far each routing method gets you](../concepts/routing-methods-how-far-each-gets-you.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Open questions](../open-questions.md).
