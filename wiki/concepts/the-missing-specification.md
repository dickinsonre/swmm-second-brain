---
title: The missing specification
type: concept
updated: 2026-12-25
sources: [S04, S10, S11, S22, S427, S425, S496]
tags: [documentation, swmm5, swmm6]
reviewed: 2026-11-15
changed_after_review: "2026-12-05 (S427 ingest): a paragraph added at the end, headed Added 5 December 2026; 2026-12-25 (S496, second batch): a paragraph added at the end, headed Added 25 December 2026 (S496): a 1998 list thread on approved test files, and how SWMM 4.4 detected data set versions"
---
Four of the ten problems in [S22](../sources/S22-li-ten-problems.md) are one problem: there has never been a written, testable statement of what the engine does and how to read what it prints [S22](../sources/S22-li-ten-problems.md).

| Problem in [S22](../sources/S22-li-ten-problems.md) | What it says |
|---|---|
| 1. The code was the specification | For most of SWMM5's life the only exact statement of what it computed was the C source. The reference manuals came out between 2015 and 2017, more than ten years after SWMM 5.0 |
| 2. Results moved between releases with no public yardstick | Release notes said what changed in the code, not how much results changed. Public regression testing came late in the 5.1 line |
| 8. Reports invite the wrong comparison | See [Reading SWMM output](reading-swmm-output.md) |
| 9. The real teaching lived in forums and people's heads | Between the source and the GUI help sat the useful middle, held on SWMM-USERS, OpenSWMM.org and SWMM5.org, searchable but not organized |

**Evidence from the forum.** "Where is the theory?" tags 86 of Bob's 2,879 thread titles and "Version churn and release bugs" 152 [S10](../sources/S10-openswmm-top25-problems.md).

**Bob's qualification.** He has "always said" that the EPA manuals by Lew Rossman were "fantastic and almost a work of engineering art" [S22](../sources/S22-li-ten-problems.md), and in 2017 called them the best software documentation in the world [S11](../sources/S11-li-my-history-with-swmm.md).

**What would close it, per [S22](../sources/S22-li-ten-problems.md).** A specification; a shared model set; a certify step. "A specification, a shared model set like your 1,729-model corpus, and a certify step would fix more of this list than any new solver." Bob's comment: "One can hope."

**Shared model sets have their own defects.** In the OWA corpus, 20 of 151 files failed on shape spellings that hid two further layers of errors (F-0002), and one benchmark harness silently skipped 57 uppercase `.INP` files (F-0004); both are unconfirmed until rerun [S04](../sources/S04-findings-register-seed.md).

**Relation to this wiki.** Problem 9 describes the forum and blog material as "searchable but not organized" [S22](../sources/S22-li-ten-problems.md). Organizing it is what this repository is for.

See [The top 25 problems in 31 years of forum threads](forum-problems-top-25.md), [Lewis A. (Lew) Rossman](../entities/lew-rossman.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md).

**Added 5 December 2026.** A Claude answer Bob filed proposes the smallest unit of such a specification: a one-page claim with five fields, function, input domain, property, tolerance and evidence, written from hydraulics rather than from the code, with recurring forum failures as the raw material (AI-written passage) [S427](../sources/S427-note-formal-proofs-claude-answer.md). One part of the engine now has properties written down and machine-checked: the cross-section tables [S425](../sources/S425-swmm5-xsect-lean-readme.md). See [Formal proofs for SWMM](formal-proofs-for-swmm.md).

**Added 25 December 2026 (S496): the same gap, stated in 1998.** In March 1998 Rob James asked the SWMM-USERS list whether approved pairs of input and output files existed for checking a SWMM installation. Wayne Huber answered that he did not routinely check a new release against anything but the example .doc files and a few other data files, and that the printouts in the EXTRAN manual were "out of date in many ways" [S496](../sources/S496-openswmm-full-text-export.md). Sam Shamsi wrote that he often could not reproduce an old output with a new release and kept several versions installed for that reason [S496](../sources/S496-openswmm-full-text-export.md). Bob's answer: "we test each new release but the total number of possible intercomparisons are enormous", with a version stamp in the data set as his remedy [S496](../sources/S496-openswmm-full-text-export.md). A month earlier Charles Moore had described how SWMM 4.4 told old data sets from new ones: read the most values a line could hold, and on an error back up and read fewer [S496](../sources/S496-openswmm-full-text-export.md). Forum posts, each linked from the source page.
