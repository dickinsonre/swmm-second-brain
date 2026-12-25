---
title: "S478: EPA SWMM 5.2.4 with the 25 default fixes, for Windows x64 (17 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-windows-readme-2026-12-17.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-17
ingested: 2026-12-19
tags: [swmm5, patches, windows]
drafted_by: Claude (Anthropic), per its AI-use line
reviewed: 2026-12-25
---
**What it is.** `windows/README.md` in dickinsonre/swmm5-xsect-lean (17 December 2026): `swmm5.dll` and `runswmm.exe`, EPA SWMM 5.2.4 with the 25 default patches, cross-compiled with zig 0.13.0 for Windows 10 or 11. Raw file: [raw/notes/swmm5-xsect-lean-windows-readme-2026-12-17.md](../../raw/notes/swmm5-xsect-lean-windows-readme-2026-12-17.md).

**How it was written.** "AI use: Claude (Anthropic) wrote the patches, built these files and wrote this readme." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- "Built 17 December 2026; not yet run on a Windows machine by the author." No OpenMP, so routing runs on one thread.
- The DLL can replace the EPA SWMM 5.2.4 GUI's own `swmm5.dll`; putting the original back returns the GUI to stock.
- Fixed: findings 5, 6 (pump caps), 8, 9, 12, 14, 16, 17, 18, 19, 23, 28, 29, 31, 32, 33, 34, 35, 36, 37, 38 and 39, IO-34, #140 and #242. Not fixed: 1, 2, 3, 7, 10, 11, 13, 15, 20, 21, 22, 24, 25, 26, 27 and 30; the two experimental fixes are left out.
- "USEPA issues filed from this work: #249, #250, #251, #252, and a comment on #235."

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md).
