---
title: "S470: swmm6-mojo, the OpenSWMM 6 1D engine in Mojo (README)"
type: source
raw: raw/ports/2026-11-20-swmm6-mojo-README.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-20
ingested: 2026-12-19
tags: [swmm6, translation, verification]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm6-mojo, last commit 2026-11-20. A translation of the OpenSWMM 6 1D engine (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6), held to the same `.out` and `.rpt` as the C++ engine, apart from the three clock lines. "It is not SWMM6 and not a HydroCouple or EPA release; it is a translation checked against SWMM6." Like the other ports, it is translated from the gated C# engine through Roslyn, not from the C++. Raw file: [raw/ports/2026-11-20-swmm6-mojo-README.md](../../raw/ports/2026-11-20-swmm6-mojo-README.md).

**How it was written.** Its AI-use section: "the translators, the runtime, the gate and the notes are Claude's work, directed by Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 480 of 480 corpus models and 452 of 452 extra decks byte-identical; clean-copy rerun 932 of 932; then 48 of 48 and 12 of 12 from a clean clone, with no fused multiply-add instruction.
- One extra deck, `et_SIGMA_dry.inp`, first stopped 0.047 s in with "cannot map the runtime's state block": Mojo's runtime reserves 1 GB of address space at a random place before `main`, and once it covered one of the two fixed addresses the port uses. The runtime now restarts the program when that happens, and the deck passed.
- A checked build (every C# array index checked) gives 480 of 480 and 452 of 452. No build checks raw pointers.
- Built and gated at `-O2`, because `-O3` needs about 2.7 times the memory, more than the machine's 6 GB; "It was not tested at `-O3`."
- Mojo 1.2 has no classes, globals, function values in fields, `switch` or `goto`; a class becomes a struct reached through a raw pointer, static fields one struct at a fixed address. glibc's libm through `external_call`, built with `--fp-mode contract=off`.
- Median 0.11 s per model.

**Limits it states.** Agreement only on the 480 corpus models and 452 extra decks; every parallel loop runs on one thread; the 2D and other modules are not covered. Timings are from a shared two-core machine, "a rough guide, not a benchmark".

**Licence.** OpenSWMM Engine, Apache 2.0 (HydroCouple Developers); the translators, runtime, gate and notes, Apache 2.0, Robert Dickinson.

**Feeds:** [SWMM6 language translations (swmm6-*)](../entities/swmm6-language-ports.md), [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md).
