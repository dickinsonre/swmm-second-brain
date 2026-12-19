---
title: "HEC-RAS"
type: entity
updated: 2026-12-19
sources: [S378, S196, S462]
tags: [program, hec-ras, pipes, pressurization]
reviewed: 12/1/2026
changed_after_review: "2026-12-19 (S462 ingest): a paragraph headed Added 19 December 2026 (HEC-RAS 7.0.2 runs, hecras1d-lean)"
---
HEC-RAS is the US Army Corps of Engineers' Hydrologic Engineering Center program [S378](../sources/S378-four-engine-pipe-comparator-app-md.md). Its Pipe Networks, at version 7.0.1, is one of the four engines the [Four-Engine Pipe Comparator](four-engine-pipe-comparator.md) compares for pressurized flow in closed conduits [S378](../sources/S378-four-engine-pipe-comparator-app-md.md). The comparator never runs HEC-RAS; what it says of it is a reading of HEC-RAS 7.0 release notes and documentation [S378](../sources/S378-four-engine-pipe-comparator-app-md.md).

**In the comparator's numerics lab** [S378](../sources/S378-four-engine-pipe-comparator-app-md.md). On a 3 ft pipe, 330 ft long, at 3 ft/s and Cr 0.75, the HEC-RAS step is 82.5 s, against 2.75 s for SWMM5 SLOT and 14.72 s for SWMM5 EXTRAN.

**Bob's own engine from its manuals.** [SWMM5 RASPIPE](swmm5-raspipe.md) is EPA SWMM 5.2.4 with a semi-implicit finite-volume pipe solver written from HEC's public manuals; its summary says it contains no HEC-RAS code and has not been compared with a run of HEC-RAS [S196](../sources/S196-swmm5-raspipe-summary.md).

**Added 19 December 2026: HEC-RAS 7.0.2 runs, and proofs of the published method.** Bob ran HEC-RAS 7.0.2 on HEC's EXTRAN examples 1, 2, 4 and 5 [S462](../sources/S462-hecras1d-lean-readme.md). [hecras1d-lean](hecras1d-lean.md) proves 128 theorems and lemmas about the pipe network method as HEC's manuals describe it, and tests their hypotheses on RAS's own cell tables from those runs [S462](../sources/S462-hecras1d-lean-readme.md). Its finding F3: on EXTRAN 1, RAS's mass balance exceeds what its own tables hold by 12.57 ft² per full cell per ft of head, so RAS keeps some storage above full crowns that HEC does not document [S462](../sources/S462-hecras1d-lean-readme.md). None of the findings has been raised with HEC [S462](../sources/S462-hecras1d-lean-readme.md).
