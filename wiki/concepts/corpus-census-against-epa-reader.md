---
title: The 1729 corpus census against EPA SWMM 5.2.4's reader
type: concept
updated: 2026-12-19
sources: [S434, S485]
tags: [corpus, verification, swmm5, lean, units]
reviewed: 2026-12-25
---
A census reads every input file the way the engine does, resolves every reference, and counts what points nowhere, what is defined twice and what lies outside the engine's accepted domain. The idea follows the Lean formalisation of Canadian federal law; here it was applied to the 4,540 decks of the [1729 corpus](../entities/corpus-1729.md), with EPA SWMM 5.2.4 as the judge [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**Checked against EPA.** The rules were copied from the 5.2.4 source, then 619 decks were opened in EPA itself: every flagged deck and 200 drawn at random. EPA confirmed 3,485 undefined-object lines (ERROR 209), 751 duplicate-name lines (ERROR 207) and 454 refused cross-section lines, and refused every flagged line it reached [S434](../sources/S434-note-corpus-1729-census-epa524.md). 381,930 predicted 209 lines could not be confirmed one by one, because EPA stops after 100 errors or at a first-pass error [S434](../sources/S434-note-corpus-1729-census-epa524.md). Three of the checker's rules were wrong at first and were corrected because EPA disagreed: the asterisk, the outfall token counts and the reading of control rules [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**What it counted** [S434](../sources/S434-note-corpus-1729-census-epa524.md):

| Finding | Lines | Decks |
|---|---:|---:|
| References EPA reads that point at nothing | 618,462 | 114 |
| References that point at nothing only in map sections | 45,164 | 51 |
| Duplicate names (ERROR 207) | 1,053 | 29 |
| Cross-section lines refused | 15,503 | |
| Cross-section lines read as something else, no message | 774 | |
| Decks with sections EPA 5.2.4 does not know | | 192 |
| Decks with unknown [OPTIONS] keywords | | 62 |
| Used rain gages recording faster than their series step | 67 gages | 66 distinct |

Counting each distinct deck once, 10 decks hold 91.5 % of the dangling references, nearly all generated stress decks [S434](../sources/S434-note-corpus-1729-census-epa524.md). The readings EPA makes without a message are on their own page: [What EPA SWMM 5.2.4 reads differently from what a line says](epa-524-silent-readings.md).

**The twin-deck test.** Decks with the same links form 428 families, 1,719 decks in all [S434](../sources/S434-note-corpus-1729-census-epa524.md). 28 pairs in a family differ in unit system. In 16 of them every [JUNCTIONS] and [CONDUITS] line is identical, so only FLOW_UNITS changed and every length and elevation in feet is read as meters [S434](../sources/S434-note-corpus-1729-census-epa524.md). One is `Greenville_all_SWMM5_Features_SI_Units.inp` (LPS) against the CFS deck: conduit 1307 is 216.079577 long in both, storage 117 is 65.616800 deep in both [S434](../sources/S434-note-corpus-1729-census-epa524.md). Whether any was made that way on purpose is Q140.

**What it suggests for Lean.** Claude's view in the note (AI-written passage, not checked against the code): the reference and duplicate rules are table lookups that the run already settles, while `xsect_setParams` holds the silent cross-section readings and fits [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md); the outfall token rule and the gage interval are each one lemma [S434](../sources/S434-note-corpus-1729-census-epa524.md). See [Formal proofs for SWMM](formal-proofs-for-swmm.md).

**Limits.** It does not check every number, keywords inside data lines, control rule grammar beyond object names, or results. Counts are of decks, and the corpus holds stress decks and defect reproducers beside real models [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**Added 19 December 2026: what was fixed.** A fix pass on branch `census-fixes-2026-12-09`, now in master, changed 177 decks so that EPA 5.2.4 reads them as they say [S485](../sources/S485-corpus-1729-census-fixes.md). It left alone the three folders Bob asked to keep as they are: `OpenSWMM_Code_Review_2026/`, `OpenSWMM_Engine_Test_Decks/` and `EPA_PYSWMM_Additions/`.
- The ellipse and arch size codes were rewritten so the dimensions are explicit: 440 rows in 72 decks.
- 11 SI-labeled decks holding US numbers were converted.
- 17 rain gage intervals were set to their series' shortest step.
- 18 decks with leftover merge conflicts were mended.
- Map lines for undefined objects were dropped.

Results change in 30 decks, whose `.rpt` and `.out` need regenerating [S485](../sources/S485-corpus-1729-census-fixes.md). The rest needs "a modeler's answer, not a rule" and is listed: missing objects, refused cross sections, unknown keywords such as CROWN_CUTOFF in 16 decks, and five SI decks not converted [S485](../sources/S485-corpus-1729-census-fixes.md).

The pass found two more EPA 5.2.4 faults [S485](../sources/S485-corpus-1729-census-fixes.md):
- SI snowmelt coefficients are read 3.24 times too strong. `snow.c` 305-306 multiplies by the temperature factor, 1.8 in SI, where a per-degree conversion divides.
- A transect's full-depth geometry depends on the last bit of a 50-step sum. The same transect gives full flow 14,632.69 cfs in feet and 14,025 cfs (397,159.45 L/s) in meters.
