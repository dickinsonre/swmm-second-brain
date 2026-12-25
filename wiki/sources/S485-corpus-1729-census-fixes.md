---
title: "S485: Census fixes, 9 December 2026: 177 corpus decks changed so EPA 5.2.4 reads them as they say"
type: source
raw: raw/notes/corpus-1729-census-fixes-2026-12-09.md
kind: repo-doc
author: Robert Dickinson
published: 2026-12-09
ingested: 2026-12-19
tags: [corpus, swmm5, input-format, findings]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** `CENSUS_FIXES.md` of SWMMBobSWMM6/1729-SWMM5-Models-2030, written on branch `census-fixes-2026-12-09` and now in master (the branch is an ancestor of master 4792699; our check). It fixes decks the census ([S434](S434-note-corpus-1729-census-epa524.md)) found EPA reads differently from what they say, where there is one clear answer, and lists the rest. Raw file: [raw/notes/corpus-1729-census-fixes-2026-12-09.md](../../raw/notes/corpus-1729-census-fixes-2026-12-09.md).

**How it was written.** "Claude (Anthropic) wrote the census and fix scripts, ran every check in EPA SWMM 5.2.4, made the edits and wrote this file, at Bob Dickinson's request." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Left untouched, "as Bob asked": `OpenSWMM_Code_Review_2026/`, `OpenSWMM_Engine_Test_Decks/`, `EPA_PYSWMM_Additions/`.
- 177 decks changed; results change in 30 of them, which need their `.rpt` and `.out` regenerated (Greenville SI among them). In the other 147, EPA 5.2.4 gives the same results or the same refusal.
- Passes: M, 18 leftover merge conflicts in `LEW_update_v5113/` (EPA had refused all 18); G, 17 rain gage intervals set to their series' shortest step in 16 decks; B1 to B3, broken references and 43,907 map lines for undefined objects; A1, 440 ellipse and arch rows with Geom2 = 0 rewritten with the size code in Geom3 and its dimensions in Geom1 and Geom2 (72 decks); A2, A3, A5 to A7; S, 11 SI-labeled decks holding US numbers converted field by field.
- Checks: the 108 same-run cleanups give byte-identical `.out` and `.rpt` on 78 decks that run; the 11 SI conversions match their US twins to 4.1e-8 to 1.5e-7 relative.
- Rain gages: `Hydrology/SubArea_Routing.inp` now receives 4.000 in, not 1.000.
- Not converted: five SI-labeled decks, each with a reason. Not fixed: references to missing objects, refused cross sections, unknown keywords (CROWN_CUTOFF in 16 decks), each needing "a modeler's answer, not a rule".
- Choices Bob may want to reverse: the LEW merge side kept; Greenville SI snowmelt coefficients written as US × 25.4 / 1.8; gage interval = shortest series step.
- Two EPA SWMM 5.2.4 findings. (1) SI snowmelt coefficients are read 3.24 times too strong: `snow.c` 305-306 multiply by UCF(TEMPERATURE), 1.8 in SI, where a per-degree conversion divides. (2) A transect's full-depth geometry depends on the last bit of a 50-step sum (`transect.c` 278-282, 443): transect RCV-2 gives full flow 14,632.69 cfs in US units and 397,159.45 L/s (14,025 cfs, 4.1% lower) in meters.

**Feeds:** [The 1729 corpus census against EPA SWMM 5.2.4's reader](../concepts/corpus-census-against-epa-reader.md), [The 1729 corpus](../entities/corpus-1729.md).
