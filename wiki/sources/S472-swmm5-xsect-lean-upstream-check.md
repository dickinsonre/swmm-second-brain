---
title: "S472: Was it fixed upstream? The USEPA repository checked branch by branch (12 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-upstream-readme-2026-12-12.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-12
ingested: 2026-12-19
tags: [swmm5, findings, usepa, verification]
drafted_by: Claude (Anthropic), not named in the file; the repository's AI-use section covers it
reviewed: 2026-12-25
---
**What it is.** `engine/upstream/README.md` in dickinsonre/swmm5-xsect-lean, last changed 12 December 2026: every branch of USEPA/Stormwater-Management-Model fetched, and each finding and confirmed USEPA issue checked against it by code and by behaviour. Raw file: [raw/notes/swmm5-xsect-lean-upstream-readme-2026-12-12.md](../../raw/notes/swmm5-xsect-lean-upstream-readme-2026-12-12.md).

**How it was written.** The file has no AI-use line of its own; the repository README says Claude did "the USEPA and OpenSWMM 6 checks" ([S471](S471-swmm5-xsect-lean-readme-2026-12-14.md)). Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- "The latest release is still 5.2.4 (tag v5.2.4 = `master`, October 2023)."
- Branches that touch the engine: `develop` (default; last commit 2025-02-23, Caleb; the #140 hotstart fix, a report flow format, CMake); `bug_fixes` = `perf_imprv` (2025-04-10, Caleb; 56 solver files); three `dev-` branches of October 2024 (the #144 fix and small changes; seasonal CN adjustment); `inlet_improvement` (2023-09-02, Lew Rossman, "Build 5.2.5"); `owa_develop` (2018, not compared).
- Fixed on a branch, not released: #140, #144 (finding 35), #242 (behaviour fixed on `inlet_improvement` by a different change, never merged).
- Not fixed anywhere: findings 1 to 34 and 36, and USEPA #160, #167, #206, #207, #210, #216, #218, #227, #230, #236, #238, #240, #243, #244, #247, #248.
- New: a regression on `bug_fixes`. Commit b91f310 (2025-03-03) changed one comparison in `landuse_getWashoffQual` from `buildup == 0.0` to `buildup >= 0.0`, "so any land use with a buildup function washes off nothing": TSS surface runoff 681.685 kg on 5.2.4 and `develop`, 0.000 kg on `bug_fixes`. The file quotes both forms of `landuse.c` 632-634.
- Issue states are from the issue list read on 9 December 2026; the GitHub API could not be reached.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [EPA SWMM 5](../entities/swmm-5.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md).
