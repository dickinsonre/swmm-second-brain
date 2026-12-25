---
title: "S465: swmm6-perl, the OpenSWMM 6 1D engine in Perl (README)"
type: source
raw: raw/ports/2026-11-15-swmm6-perl-README.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-15
ingested: 2026-12-19
tags: [swmm6, translation, verification]
drafted_by: Claude (Anthropic), at Bob's direction
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm6-perl, last commit 2026-11-15. A translation of the OpenSWMM 6 1D engine (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6), held to the same `.out` and `.rpt` as the C++ engine, apart from the three clock lines. "It is not SWMM6 and not a HydroCouple or EPA release; it is a translation checked against SWMM6." Like the other ports, it is translated from the gated C# engine through Roslyn, not from the C++. Raw file: [raw/ports/2026-11-15-swmm6-perl-README.md](../../raw/ports/2026-11-15-swmm6-perl-README.md).

**How it was written.** Its AI-use section: "the translators, the runtime, the gate and the notes are Claude's work, directed by Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 471 of 480 corpus models byte-identical; the other 9 stopped at the gate's 1,800 s limit, "untested, not failed": `27_Subs_Horton.inp`, `SCANLON.inp`, `292_Storage_Nodes_200_Subs.inp`, `17_Sub_90_Link_USA_Units.inp`, `short_trap_SW5.inp`, `72_H&H_Elements(2).inp`, `10000FootSurchargeDepth.inp`, `attenuation_DW_High_CE.inp`, `CN_Horton.inp`. Every byte each had written by then matches the reference, from 0 of 440,275 bytes for `72_H&H_Elements(2).inp` to 92.8% for `27_Subs_Horton.inp`.
- 450 of 452 extra decks; `legacy_small.inp` and `refactored_small.inp` did not finish.
- Rechecks: a clean-copy rerun of a sample, 142 of 142, "a sample, not the full set, because the corpus gate took more than five hours of engine time"; then 47 of 48 corpus and 12 of 12 extra from a clean clone (`10000FootSurchargeDepth.inp` stopped at the limit again).
- This engine runs about three to five and a half times slower than the Python port. Median 7.40 s per model.
- How: `tools/cs2x/Cs2Pl.cs`, begun as a copy of the Ruby back end. Perl's whole-number arithmetic has no negative zero, so every double `+`, `-` and `*` whose result can be zero carries a repair of the zero's sign. Math is glibc's own through Perl's built-ins and `POSIX`.
- `save_rtk_long.inp` was run twice because another port's clean-up deleted the backup of `cho.txt`; PASS both times.

**Limits it states.** Agreement only on the 480 corpus models and 452 extra decks; every parallel loop runs on one thread; the 2D and other modules are not covered. Timings are from a shared two-core machine, "a rough guide, not a benchmark".

**Licence.** OpenSWMM Engine, Apache 2.0 (HydroCouple Developers); the translators, runtime, gate and notes, Apache 2.0, Robert Dickinson.

**Feeds:** [SWMM6 language translations (swmm6-*)](../entities/swmm6-language-ports.md), [Byte-for-byte gate](../concepts/byte-for-byte-gate.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md).
