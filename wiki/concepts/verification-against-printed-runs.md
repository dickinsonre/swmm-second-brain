---
title: Verification against printed runs
type: concept
updated: 2026-12-19
sources: [S01, S05, S07, S73, S74, S453]
tags: [verification, method, swmm-history]
reviewed: 2026-11-15
changed_after_review: "2026-12-19 (S453 ingest): a paragraph headed Added 19 December 2026 (the build notes, S453)"
---
How Bob's rebuilt historical engines are checked: type the printed program listing back in, compile it, feed it the decks printed in the old manuals, and score the output number by number against the old printouts [S01](../sources/S01-swmm1-engine-app-md.md). SWMM 1 and EXTRAN III were rebuilt this way from printed listings; SWMM 4.4H came from its Fortran source [S07](../sources/S07-swmm5org-topic-swmm-history.md).

**The steps, as done for SWMM 1** [S01](../sources/S01-swmm1-engine-app-md.md)
1. Transcribe every card, with the identification field in columns 73 to 80.
2. Compare each typed card with its page image (done by the AI, not by a person), and run an ink-per-column check of the typed text against the scan.
3. Compile with two unrelated compilers (GNU Fortran, and f2c then C).
4. Build three ways (WebAssembly, native f2c, GNU Fortran) and compare the printouts.
5. Punch the decks from the manual's tables and score against the printed output.
6. Keep the listing as printed. Repairs go in a separate, optional engine.

**What agreement looked like** [S01](../sources/S01-swmm1-engine-app-md.md)

| 1971 run | Agreement |
|---|---|
| Estuary example | 52 stage values, largest difference 0.0041 ft |
| Sewer example | Capacity table to the last digit; 6 of 10 hydrographs to 0.001 cfs |
| Baker Street, San Francisco | 88 of 95 flow and cost numbers to the digit |
| Wingohocking, Philadelphia | 51 of 51 subarea dry-weather flows |
| Bloody Run, Cincinnati | Outfall dry-weather flow 13.940 against 13.94 cfs |
| Kingman Lake, Washington, D.C. | 53 of 55 storage design numbers |

**What disagreement taught.** Each mismatch was traced to a card: `INIT 55` for the sewer example, `TRAN346` for the Baker Street loads, `HYDR137` for Cincinnati's continuity error [S01](../sources/S01-swmm1-engine-app-md.md).

**Limits that always apply** [S01](../sources/S01-swmm1-engine-app-md.md)
- Modern arithmetic is IEEE single precision; the IBM System/360 was base 16 and truncated. Expect three to four digits of agreement.
- Decks written in 2026 have no 1971 printout. Their numbers are checked against a second compiler and nothing else.
- For SWMM 1, no person has compared 10,889 of the cards with the page images.

**EXTRAN III.** Bob's notes say each run of the workbench is scored value by value against the printed 1981 output, the SWMM5-to-EXTRAN converter was run against SWMM 5.2.4 on 259 models, and 139 doubtful listing lines are not yet confirmed against page images [S05](../sources/S05-swmm5org-article-facts.md). These figures were copied from his notes and not re-verified.

**Added 15 November 2026.** Two newer summaries update this page. The SWMM 1 Engine is now at version 3.13 with the same six scores; its current source is [S73](../sources/S73-swmm1-engine-app-md-v3-13.md). The EXTRAN III figures no longer rest on Bob's notes alone: the [EXTRAN III Workbench (app)](../entities/extran-iii-workbench.md) summary reports 2,253 of 2,424 printed 1981 values exact with the browser engine (92.9 %), 98.4 % counting last-digit and OCR-confusion differences, and 2,260 exact with a native gfortran build [S74](../sources/S74-extran3-workbench-app-md.md). It gives the converter's corpus as 257 models where the notes above say 259 (Q51), and repeats that the 139 doubtful listing lines are unchecked by any person [S74](../sources/S74-extran3-workbench-app-md.md). Running modern models on these old engines is on [Converting SWMM 5 models for older engines](converting-swmm5-models-for-older-engines.md).

See [SWMM 1 (1971)](../entities/swmm-1.md), [SWMM 1 Engine (app)](../entities/swmm-1-engine-app.md), [EXTRAN](../entities/extran.md), [Continuity is not validation](continuity-is-not-validation.md).

**Added 19 December 2026: the build notes.** Claude's working notes from the rebuild give the runs behind the table above, and what was not reproduced [S453](../sources/S453-note-swmm1-engine-build-notes.md).
- Wingohocking: July storm peak 2,599.1 cfs at step 27 and a second crest of 1,705 cfs, against about 2,600 and 1,700 read by eye from the 1971 figure. The August storm was not reproduced: first crest 1,294 against 1,264.67 cfs, storage input 84.823 against 78.091 MG.
- Cincinnati: peak 1,821.2 cfs at step 14, against about 1,770 cfs at 8:45 read from the figure.
- Kingman Lake: totals of 403,815 lb SS and 38,507 lb BOD, against 581,000 and 46,500 printed.
- Baker Street quality: 2,164.2 lb BOD from the listing against 70,998.1 lb printed; in a build with the divide by 60 at `TRAN346` removed (and the `TRCH 58` refusal lifted), 74,642 lb, and the percent removed at three of six printed times matches.
- Receiving Water example: six junction stages agree to 0.001 ft; channel 11-14 in hours 3 to 5 does not (1,553 against 682 cfs), because the 1971 run had a storm tape at node 14.
- GNU Fortran against f2c on the same cards: 48 of 6,346 Transport numbers differ by more than 0.1 % (largest 0.5 %), 114 of 9,213 Storage numbers (largest 3 %), 152 of 3,159 Receiving Water numbers (largest 7.7 %).
These are Claude's runs; no person reran them [S453](../sources/S453-note-swmm1-engine-build-notes.md).
