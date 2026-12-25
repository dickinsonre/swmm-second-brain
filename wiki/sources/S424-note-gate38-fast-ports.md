---
title: "S424: note, the 38 left-out models are identical to EPA SWMM 5.2.4 on five fast translations (run, 1 December 2026)"
type: source
raw: raw/notes/gate38-fast-ports-2026-12-01.md
kind: note
author: Robert Dickinson
published: 2026-12-01
ingested: 2026-12-01
tags: [swmm5, translation, verification, run]
drafted_by: Claude (Anthropic), from runs it made at Bob's request
reviewed: 2026-12-25
---
**What it is.** The record of a run: the 38 models an early timing survey left out of the SWMM5 gate set, put through the same gate on the five fast translations that build in the sandbox, at Bob's word ("q26 and q28 redo" [S407](S407-note-q26-q28-redo-skipped-gate-runs.md); "only fast ones" [S423](S423-note-t0008-fast-ports-only.md)). Raw file: [raw/notes/gate38-fast-ports-2026-12-01.md](../../raw/notes/gate38-fast-ports-2026-12-01.md).

**How it was written.** By Claude, from the gate's JSON verdicts and logs; the MD5 fingerprints were computed from the reference outputs before they were deleted. The gate scripts are swmm5-go's, copied unchanged; only the order (one model at a time, to fit the disk) differs from the published runs.

**Claims worth keeping** (from the run)
- On x86-64 Linux, glibc 2.39, gcc 13.3: C++ (swmm5-cplus 9121a53e31), Rust (c2af2d321a), Fortran (cda06e985c), Go (318c8ba588) and Zig (5d5c405654) are each identical to EPA SWMM 5.2.4 on 38 of 38 models: `.out` byte for byte, `.rpt` line for line apart from the clock lines. No timeout (1,800 s), crash or difference.
- EPA took 1,471 s for all 38, the longest 152.5 s (`Hydrology/2002_Nodes_19_RDII_Nodes.inp`); every model ran to its end and wrote a results file, 2,967,984,140 bytes in all.
- The 38 files match their gate ids (MD5 prefixes), none is among the 480, none repeats.
- Control: EPA twice and the five translations agree on one of the 480 (`Hydraulics/swmm5_shapes.inp`).
- A mistake corrected in the run: `Duke West Campus Watershed B.inp` first stopped on ERROR 317 for want of `rdu.dat` in every engine alike; rerun with the file, EPA wrote 47,712,243 bytes and all five matched.

**Limits it states.** Free Pascal, Kotlin and Mojo were not run (no compiler in the sandbox). No positive control was run on the 38. The times were taken with two engines at once on two cores and are not a benchmark.

**Feeds:** [SWMM5 language translations](../entities/swmm5-language-ports.md), [1729-SWMM5-Models-2030 (the corpus)](../entities/corpus-1729.md), [Open questions](../open-questions.md) (Q26).
