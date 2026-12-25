---
title: "S466: swmm6-php, the OpenSWMM 6 1D engine in PHP (README)"
type: source
raw: raw/ports/2026-11-15-swmm6-php-README.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-15
ingested: 2026-12-19
tags: [swmm6, translation, verification]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm6-php, last commit 2026-11-15. A translation of the OpenSWMM 6 1D engine (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6), held to the same `.out` and `.rpt` as the C++ engine, apart from the three clock lines. "It is not SWMM6 and not a HydroCouple or EPA release; it is a translation checked against SWMM6." Like the other ports, it is translated from the gated C# engine through Roslyn, not from the C++. Raw file: [raw/ports/2026-11-15-swmm6-php-README.md](../../raw/ports/2026-11-15-swmm6-php-README.md).

**How it was written.** Its AI-use section: "the translators, the runtime, the gate and the notes are Claude's work, directed by Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 480 of 480 corpus models byte-identical; 450 of 452 extra decks (`legacy_small.inp` and `refactored_small.inp` stopped at 1,800 s with 68.3% and 68.4% of their `.out` written, all of it matching).
- `SCANLON.inp` finished in 531 s and `72_H&H_Elements(2).inp` in 1,207 s, the two corpus models the Ruby port could not finish.
- Rechecks: all 480 corpus models plus 40 extra decks from a clean copy, 520 of 520; then 48 of 48 and 12 of 12 from a clean clone.
- Two of PHP's optimizations are off. With the tracing JIT's register allocator on, a reaction integrator's loop on `initq_rxlid_nodes.inp` never ended. With OPcache's CFG block pass on, `ppr_custom_nan.inp` crashed, "because the pass turned `!($x > 0.0)` into `$x <= 0.0`, which is wrong for a NaN."
- Median 1.99 s per model. Math is glibc's own through PHP built-ins and, for `cbrt`, `nextafter` and `remainder`, FFI.

**Limits it states.** Agreement only on the 480 corpus models and 452 extra decks; every parallel loop runs on one thread; the 2D and other modules are not covered. Timings are from a shared two-core machine, "a rough guide, not a benchmark".

**Licence.** OpenSWMM Engine, Apache 2.0 (HydroCouple Developers); the translators, runtime, gate and notes, Apache 2.0, Robert Dickinson.

**Feeds:** [SWMM6 language translations (swmm6-*)](../entities/swmm6-language-ports.md), [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md).
