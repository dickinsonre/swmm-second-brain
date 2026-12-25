---
title: "S469: swmm6-lua, the OpenSWMM 6 1D engine in Lua (README)"
type: source
raw: raw/ports/2026-11-20-swmm6-lua-README.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-20
ingested: 2026-12-19
tags: [swmm6, translation, verification]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm6-lua, last commit 2026-11-20. A translation of the OpenSWMM 6 1D engine (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6), held to the same `.out` and `.rpt` as the C++ engine, apart from the three clock lines. "It is not SWMM6 and not a HydroCouple or EPA release; it is a translation checked against SWMM6." Like the other ports, it is translated from the gated C# engine through Roslyn, not from the C++. Raw file: [raw/ports/2026-11-20-swmm6-lua-README.md](../../raw/ports/2026-11-20-swmm6-lua-README.md).

**How it was written.** Its AI-use section: "the translators, the runtime, the gate and the notes are Claude's work, directed by Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 478 of 480 corpus models byte-identical; `SCANLON.inp` and `72_H&H_Elements(2).inp` stopped at 1,800 s. 450 of 452 extra decks; `legacy_small.inp` and `refactored_small.inp` stopped. The part of each `.out` written by then matches the reference (SCANLON 90.3%, `72_H&H_Elements(2).inp` 0.5%, the header).
- Rechecks: a clean-copy sample, 142 of 142 (the first gates took more than five hours of engine time); then 48 of 48 and 12 of 12 from a clean clone.
- The corpus runs were interrupted three times, each recorded; once by the out-of-memory killer of the memory cgroup the agents share, when another port's compiler filled it.
- A guard raises an error on any read of an undeclared global and on any new global after the engine loads; no run tripped it.
- Lua 5.4 run through lupa, as there was no stand-alone interpreter. Lua computes `x ^ 2` as `x * x`, `math.atan(x)` as `atan2(x, 1)`, binds glibc's oldest math symbols and lacks several functions, so atan, sinh, cosh, tanh, cbrt, expm1, log1p, hypot and pow with exponent 2 are glibc 2.39's routines translated into Lua from the GIMPLE GCC makes of glibc's source. "That is a test, not a proof."
- Median 1.68 s per model.

**Limits it states.** Agreement only on the 480 corpus models and 452 extra decks; every parallel loop runs on one thread; the 2D and other modules are not covered. Timings are from a shared two-core machine, "a rough guide, not a benchmark".

**Licence.** OpenSWMM Engine, Apache 2.0 (HydroCouple Developers); the translators, runtime, gate and notes, Apache 2.0, Robert Dickinson.

**Feeds:** [SWMM6 language translations (swmm6-*)](../entities/swmm6-language-ports.md), [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md).
