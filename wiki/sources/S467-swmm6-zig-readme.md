---
title: "S467: swmm6-zig, the OpenSWMM 6 1D engine in Zig (README)"
type: source
raw: raw/ports/2026-11-18-swmm6-zig-README.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-18
ingested: 2026-12-19
tags: [swmm6, translation, verification]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm6-zig, last commit 2026-11-18. A translation of the OpenSWMM 6 1D engine (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6), held to the same `.out` and `.rpt` as the C++ engine, apart from the three clock lines. "It is not SWMM6 and not a HydroCouple or EPA release; it is a translation checked against SWMM6." Like the other ports, it is translated from the gated C# engine through Roslyn, not from the C++. Raw file: [raw/ports/2026-11-18-swmm6-zig-README.md](../../raw/ports/2026-11-18-swmm6-zig-README.md).

**How it was written.** Its AI-use section: "the translators, the runtime, the gate and the notes are Claude's work, directed by Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 480 of 480 corpus models and 452 of 452 extra decks byte-identical; a clean-copy rerun of all of them, 932 of 932; then 48 of 48 and 12 of 12 from a clean clone, with `objdump -d` finding no fused multiply-add instruction.
- "The extra decks found two bugs that the corpus did not." The first extra run passed 447 of 452. The translator, which drops code after a jump because Zig rejects unreachable code, took `breakdown = ...;` for a `break` and left 46 lines of the finite-volume GMRES loop out; the runtime sized a read buffer from `lseek`, which on ext4 is 2^63 − 1 for a directory. Both were fixed before the published result.
- A checked build (`-O ReleaseSafe`: bounds, null, overflow and cast checks) also gives 480 of 480 and 452 of 452, no trap.
- C# classes become structs with a type id; exceptions become Zig error unions; every allocation goes to the Boehm collector. Every libm call is glibc's, built so that neither LLVM nor Zig's own math can stand in for it.
- Median 0.12 s per model.

**Limits it states.** Agreement only on the 480 corpus models and 452 extra decks; every parallel loop runs on one thread; the 2D and other modules are not covered. Timings are from a shared two-core machine, "a rough guide, not a benchmark".

**Licence.** OpenSWMM Engine, Apache 2.0 (HydroCouple Developers); the translators, runtime, gate and notes, Apache 2.0, Robert Dickinson.

**Feeds:** [SWMM6 language translations (swmm6-*)](../entities/swmm6-language-ports.md), [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md).
