---
title: 1729-SWMM5-Models-2030 (the corpus)
type: entity
updated: 2026-12-19
sources: [S23, S29, S30, S35, S41, S42, S43, S45, S52, S54, S74, S87, S89, S75, S79, S193, S195, S196, S197, S208, S211, S212, S215, S216, S230, S231, S260, S271, S290, S270, S274, S424, S434, S484, S485, S457, S474, S464]
tags: [corpus, verification, swmm5, swmm6]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (S424 ingest): a paragraph added after Size and the gate set, headed Added 1 December 2026 (S424); 2026-12-09 (S434 ingest): a paragraph added at the end, headed Added 9 December 2026 (S434); 2026-12-19 (S484 and S485 and S457 and S474 and S464 ingest): a paragraph headed Added 19 December 2026 (census fixes, folder rename, three engines on the corpus)"
---
Bob's public repository of SWMM5 models, https://github.com/SWMMBobSWMM6/1729-SWMM5-Models-2030 [S23](../sources/S23-swmm6-csharp-readme.md).

**Size and the gate set.** The corpus holds 4,540 .inp files. The SWMM5 gate set is 480 of the 518 distinct models (distinct by content) in six folders: EPA, Hydraulics, Hydrology, LID, OWA_EXTRAN and OWA_ROUTING. The other 38 were left out by an early timing survey with a 12-second limit, "whose records were not kept. The cut is rough" [S41](../sources/S41-swmm5-go-readme.md). 49 of the 480 stop on an input error [S41](../sources/S41-swmm5-go-readme.md). EPA 5.2.4 runs all 480 in 256 s [S43](../sources/S43-swmm5-pascal-readme.md).

**Added 1 December 2026 (S424).** The 38 have now been run through the same gate on five fast translations (C++, Rust, Fortran, Go, Zig), each identical to EPA SWMM 5.2.4 on 38 of 38; EPA took 1,471 s for all of them [S424](../sources/S424-note-gate38-fast-ports.md). With them, those five are checked on all 518 distinct models of the six folders [S424](../sources/S424-note-gate38-fast-ports.md).

**As a gate set.** 480 of its models are the gate set every SWMM6 translation is checked on, the same set "the SWMM5 ports were checked on" [S23](../sources/S23-swmm6-csharp-readme.md). The READMEs list what the 480 and the 452 extra decks span between them: EPA's examples, the OWA EXTRAN set, hydrology, hydraulics, water quality, LID, RDII, controls, hot start, input errors, the FV solver and SWMM6's own tests [S23](../sources/S23-swmm6-csharp-readme.md).

**Decks that depend on each other.** Three decks SAVE and USE one shared file, `cho.txt`. The later checks always include all three [S30](../sources/S30-swmm6-kotlin-readme.md).

**The slow ones.** `Hydrology/SCANLON.inp` and `EPA/72_H&H_Elements(2).inp` did not finish within 1,800 s in the Hy and Ruby ports [S35](../sources/S35-swmm6-ruby-readme.md). When Ruby's run of SCANLON was stopped it had written 42,334,342 of its 78,975,850 `.out` bytes (53.6 %) [S35](../sources/S35-swmm6-ruby-readme.md).

**Other uses.** swmm6-rust's `census/` compares OpenSWMM 6 with EPA SWMM 5.2.4 on a corpus of SWMM5 models [S29](../sources/S29-swmm6-rust-readme.md). Whether that corpus is this one, the source does not say.

**Heavy decks.** `Hydrology/sewer_rdii_problem.inp` allocates 3.38 GB of RDII rainfall history in EPA [S42](../sources/S42-swmm5-kotlin-readme.md): 613 unit hydrographs, a 9,900-hour base, a 60-second rain interval, 375 million values EPA almost never touches [S54](../sources/S54-swmm5-r-readme.md). EPA takes 34.8 s on `SCANLON.inp` and 38.6 s on `72_H&H_Elements(2).inp`, its two longest [S45](../sources/S45-swmm5-ruby-readme.md); the second routes a dry year at a 10 s step before its 36-hour storm [S52](../sources/S52-swmm5-hy-readme.md).

**The name.** The 2030 is for Bob's plans for SWMM in the year 2030, when he will be 75. The 1729 is for Ramanujan the mathematician [S89](../sources/S89-note-corpus-name.md). Bob gave this on 15 November 2026 in answer to this page, which had listed it as not in the sources.

**Inventory, from its README** [S87](../sources/S87-corpus-1729-readme.md). A local inventory of 23 October 2026 counts 22,208 files and 15,977 MB in 44 top-level folders: 4,540 `.inp`, 4,099 `.rpt`, 3,461 `.out` and 4,029 `.md` files. The largest folder by count is XPSWMM, 1,859 models converted from XPSWMM with the XPSWMM Card Reader. The README warns that `.inp` totals "are file counts, not counts of distinct networks or passing tests".

**Added 23 October 2026** [S87](../sources/S87-corpus-1729-readme.md). Three folders: 40 EPA, PySWMM and swmm-python test models found missing by comparing file content; the 351 reproducer decks of the HydroCouple swmm-code-review, of which 11 crash or hang EPA SWMM 5.2.4; and 335 input files from the OpenSWMM engine repository, of which 250 need OpenSWMM 6. Before them, 53 of the review's input-reachable findings had no model in the corpus. See [What the gate cannot see](../concepts/gate-blind-spots.md).

**License.** The repository-level dedication is The Unlicense, but the README says named or contributed folders "require provenance checks before redistribution" and that the two OpenSWMM folders are Apache-2.0 material [S87](../sources/S87-corpus-1729-readme.md).

**Other users of it.** The [EXTRAN III Workbench (app)](extran-iii-workbench.md) ran 257 models of a corpus it names SWMMEnablement/1729-SWMM5-Models [S74](../sources/S74-extran3-workbench-app-md.md); whether that repository and this one hold the same files is Q51. The Workbench's 164 SWMM 4 decks and the [St. Venant Solver Rosetta Stone (app)](st-venant-solver-rosetta-stone.md)'s Example 1 deck come from this repository's `january5_2003_examples` folder [S74](../sources/S74-extran3-workbench-app-md.md), [S75](../sources/S75-st-venant-rosetta-stone-app-md.md); [Teacher-Forced SWMM (app)](teacher-forced-swmm.md) takes its sample models from it [S79](../sources/S79-teacher-forced-swmm-summary.md).

See [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [SWMM6 language translations](swmm6-language-ports.md).

**Added 17 November 2026: four more uses.**
- [swmm5-kw](swmm5-kw.md)'s gate ran 3,759 models at commit 9ee63bd [S195](../sources/S195-swmm5-kw-summary.md).
- [SWMM5 Engine Race](swmm5-engine-race.md) swept 1,156 distinct .inp files from 23 folders [S197](../sources/S197-swmm5-engine-race-app-md.md).
- [SWMM5 RASPIPE](swmm5-raspipe.md) drew 1,600 models at random, stratified by file size [S196](../sources/S196-swmm5-raspipe-summary.md).
- [SWMM 3 Runoff & Transport](swmm3-runoff-transport-app.md) runs the January 5, 2003 set of SWMM 4 example decks kept in the corpus [S193](../sources/S193-swmm3-runoff-transport-summary.md).

**Added 17 November 2026.** Five more apps were tested on the corpus: canonical export of 160 short models [S208](../sources/S208-swmm-canon-summary.md), a 277-model regeneration sweep [S211](../sources/S211-swmm5-self-regeneration-summary.md), a census of 307 files for short links [S212](../sources/S212-swmm5-residual-walk-summary.md), 3,558 .inp and .rpt pairs read [S215](../sources/S215-swmm-trouble-graph-summary.md) and 138 runs searched for rhythms [S216](../sources/S216-swmm-rhythm-detector-summary.md). All are summaries Claude wrote from the pages (Q108).

**Added 17 November 2026, second batch.** From the second batch: 4,540 .inp files at commit 9ee63bd measured for their shapes, 1,311 unique [S230](../sources/S230-swmm5-network-shapes-app-md.md); 396 of 459 models under 300 KB run as they stand and round-trip identical through a block editor [S231](../sources/S231-swmmcraft-ultimate-app-md.md).

**Added 17 November 2026, fourth batch.** From the fourth batch: the importer of Pablo Martinez's UK Flood Sandbox, run on 4,530 corpus files, would stop 3,451 on US flow units alone [S260](../sources/S260-sandbox-companion-summary.md).

**Added 18 November 2026.** From the 18 November batch: the SWMM 4.4H Workbench translated 300 corpus models to SWMM4 [S271](../sources/S271-swmm44h-workbench-summary.md); the SWMM Evidence Board builds its planted-fault cases from corpus models [S290](../sources/S290-swmm-evidence-board-app-md.md); How Many Languages ran 440 models from six folders [S270](../sources/S270-how-many-languages-swmm5-summary.md). Tri-Pyramid says its parsers have not been run on the 3,813-model corpus the page can reach [S274](../sources/S274-tri-pyramid-summary.md).

**Added 9 December 2026 (S434).** A census read all 4,540 decks by EPA SWMM 5.2.4's own reader rules and had EPA check the result on 619 of them: 3,816 distinct contents, 22,604,257 references, 618,462 of them pointing at nothing in 114 decks, 1,053 duplicate names in 29 decks, and 15,503 cross-section lines EPA refuses [S434](../sources/S434-note-corpus-1729-census-epa524.md). In 16 pairs of the same network that differ in unit system, [JUNCTIONS] and [CONDUITS] are identical, so feet are read as meters; `Greenville/Greenville_all_SWMM5_Features_SI_Units.inp` is one (Q140) [S434](../sources/S434-note-corpus-1729-census-epa524.md). See [The 1729 corpus census against EPA SWMM 5.2.4's reader](../concepts/corpus-census-against-epa-reader.md).

**Added 19 December 2026: changes since 9 December.**
- The census fixes changed 177 decks; see [The 1729 corpus census against EPA SWMM 5.2.4's reader](../concepts/corpus-census-against-epa-reader.md) [S485](../sources/S485-corpus-1729-census-fixes.md).
- The folder of Bob's 276 January 2003 SWMM4 decks is now `SWMM4_january`, renamed from `january5_2003_examples` [S484](../sources/S484-corpus-1729-readme-2026-12-12.md).
- Three new engines ran on samples of this corpus, compared with stock EPA 5.2.4: [swmm5-transport](swmm5-transport.md) on 3,218 models [S457](../sources/S457-swmm5-transport-readme.md), the patched 5.2.4 of [swmm5-xsect-lean](swmm5-xsect-lean.md) on 3,052 [S474](../sources/S474-swmm5-xsect-lean-wider-corpus.md), and [swmm6-lean](swmm6-lean.md)'s five-way sample of 397 dynamic wave decks [S464](../sources/S464-swmm6-lean-readme.md).
