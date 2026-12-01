---
title: "SWMM versions in EPA's documents and manuals"
type: concept
updated: 2026-12-01
sources: [S60, S86, S185, S193, S194, S199]
tags: [swmm-history, timeline]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split): made from SWMM version history, 1969 to 2026, text moved word for word. New: the opening sentence. Everything else is as Bob read it."
---
What EPA's own documents say about SWMM's versions: the hydraulics manual's table, the user's manuals, the 2006 quality assurance report, Version III and the SWMM 4.4 releases. Part of [SWMM version history, 1969 to 2026](swmm-version-history.md).

**EPA's own summary** (Table 1-1 of the hydraulics reference manual) [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md)

| Version | Year | Contributors | What it added |
|---|---|---|---|
| SWMM I | 1971 | Metcalf & Eddy, Water Resources Engineers, University of Florida | First version; focus on combined sewer overflows |
| SWMM II | 1975 | University of Florida | First widely distributed version |
| SWMM 3 | 1981 | University of Florida, Camp Dresser & McKee | Full dynamic wave routine, Green-Ampt infiltration, snow melt, continuous simulation |
| SWMM 3.3 | 1983 | US EPA | First PC version |
| SWMM 4 | 1988 | Oregon State University, Camp Dresser & McKee | Groundwater, RDII, irregular channel cross-sections, over a series of updates through the 1990s |
| SWMM 5 | 2005 | US EPA, CDM-Smith | Complete rewrite in C, graphical interface, LID |

**Added 15 November 2026.** On the manuals themselves, from the [Master SWMM PDF (app)](../entities/master-swmm-pdf.md) essay [S86](../sources/S86-master-swmm-pdf-page-text.md): SWMM's EPA user's manuals are dated 1971, 1975, 1981 and 1988, each an edited descendant of the one before. The 1988 manual was printed twice; the October 1992 second printing changed the title page, the disclaimer, the preface and pages 23, 28 to 32, 124, 220 to 221 and 375 to 377a, and its new preface sends readers to `.DOC` files on the distribution disks for options the book never described. This is the first source here with something dated 1992, which bears on Q17. The essay is AI-written and its citations have not been checked by a person. On SWMM 4.4H's three hydraulic solvers see [EXTRAN's three solvers: XROUTE, YROUTE, ZROUTE](extran-solvers-xroute-yroute-zroute.md).

**Added 16 November 2026, from the EXTRAN and QA ingest.** EPA's 2006 quality assurance report: in 2002 EPA partnered with CDM to rewrite SWMM, with a C engine and a Delphi interface, and "the new SWMM 5 software was released to the public in October of 2004" [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). This bears on Q32. The report compared SWMM 4.4h of July 4, 2005 with SWMM 5.0.006 of September 2005; see [SWMM 4 against SWMM 5: the 2006 quality assurance tests](swmm4-versus-swmm5-qa-2006.md).

**Added 17 November 2026: Version III and the SWMM 4.4 sources the apps use.**
- SWMM Version III: the November 1981 release, documented in the User's Manual Version III by Huber, Heaney, Nix, Dickinson and Polmann (EPA-600/2-84-109a). The page that rebuilds it says it was distributed on magnetic tape, about 25,000 Fortran statements, and that no listing is known to survive [S193](../sources/S193-swmm3-runoff-transport-summary.md).
- The SWMM 4.4 Fortran in Bob's apps comes from three releases: swmm44gu, CDM and Oregon State, 20 February 2001 [S194](../sources/S194-swmm4-twin-engines-summary.md); the Oregon State and CDM source of July 2003 / 2004 [S193](../sources/S193-swmm3-runoff-transport-summary.md); and SWMM 4.4H, the 2004 CDM/OSU release [S199](../sources/S199-seven-swmm-engines-summary.md). EPA's 2006 report compared version 4.4h of July 4, 2005 [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). The sources do not say how the four differ.
