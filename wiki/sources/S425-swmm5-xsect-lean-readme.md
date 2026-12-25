---
title: "S425: swmm5-xsect-lean, SWMM5 cross-section geometry checked in Lean 4 (README, commit ae9349a)"
type: source
raw: raw/notes/swmm5-xsect-lean-readme-2026-11-25.md
kind: repo-readme
author: Robert Dickinson
published: 2026-11-25
ingested: 2026-12-05
tags: [swmm5, cross-sections, verification, formal-proofs]
drafted_by: Claude (Anthropic), Opus 5.5, which did the work end to end at Bob's request
reviewed: 2026-12-25
---
**What it is.** The README of Bob's public repository dickinsonre/swmm5-xsect-lean at commit ae9349a (2026-11-25 16:20:58 -0500): 78 machine-checked theorems in Lean 4 about EPA SWMM 5.2.4's cross-section geometry, `xsect.c` and `xsect.dat`. Filed at Bob's word "EXPAND THIS FOR MY SECOND BRAIN" [S427](S427-note-formal-proofs-claude-answer.md). Raw file: [raw/notes/swmm5-xsect-lean-readme-2026-11-25.md](../../raw/notes/swmm5-xsect-lean-readme-2026-11-25.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Opus 5.5) "did this work end to end" on 2026-11-25. It read the C, wrote the table generator, the Lean definitions and proofs, the engine probe and the test models, and drafted the README. "The Lean kernel checked every theorem. Bob chose the target (cross-section monotonicity) and is reviewing the findings." Every claim below rests on an AI-written text; [S426](S426-note-formal-proofs-citations-checked.md) reran the engine checks on the v5.2.4 tag but did not rebuild the proofs.

**Claims worth keeping**
- Engine source: USEPA commit `07c371f` (Build 5.2.4). Prover: Lean 4.24.0, core library only, no Mathlib. Every data theorem closes by `decide +kernel`, none uses `native_decide`, and `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. `lake build` takes about 15 s.
- Theorems: `Data.lean` 31, `Lookup.lean` 35, `Analytic.lean` 12. `Tables.lean` holds 41 tables from `xsect.dat` as exact rationals.
- All 15 area and depth tables that `lookup`, `invLookup` and `locate` invert are strictly increasing. Rectangular, triangular, trapezoidal and rect-triangular areas increase strictly with depth for every input `xsect_setParams` accepts.
- Finding 1, a real defect, small: the egg-shaped section-factor table is not monotone near empty. The quadratic correction in `lookup()` (`xsect.c` 1499 to 1504) starts negative on `S_Egg`; S/Sfull is about 6.01e-4 at A/Afull 0.004076 and below 1e-9 just past it; S/Sfull(0.004) = 5.9e-4 is greater than S/Sfull(0.005) = 4.28e-5. The compiled engine gave 6.01147e-4 at 0.0040755735 and 1.9e-12 at 0.0040755736. Every other A, Y, S and R table passes the slope test.
- Finding 2, a real defect: RECT_TRIANGULAR accepts a triangle taller than the section. Nothing checks yBot against yFull (`xsect.c` 392, 407), and aFull is then always too small. With full depth 1 ft, top width 2 ft and triangle height 1.5 ft, 5.2.4 runs with no warning, reports Full Area 0.50 ft2 against its own 0.667 ft2 at full depth, and gives Max/Full Flow 1.54 for 1 cfs. ERROR 119 appears only at heights of 2.0 and 3.0 ft. Suggested fix: reject or clamp yBot greater than yFull.
- Finding 3: the comment on `invLookup()` ("maximum entry is always third from the last") is wrong for semi-elliptical, which peaks at index 49, and for catenary, which has no strict peak; the code's actual test still holds for all eight section-factor tables. The `sMax` multipliers at `xsect.c` 300, 310 and 340 (1.065 egg, 1.077 horseshoe, 1.045 semi-elliptical) differ from their table peaks (1.06517, 1.07694, 1.05): maximum flow capped 0.016 % and 0.48 % low for egg and semi-elliptical, 0.006 % high for horseshoe.
- Finding 4, found while building: `swmm5.c` 1593 passes a 260-byte buffer to `realpath()`, and a Linux Release build with glibc `_FORTIFY_SOURCE` aborts with "buffer overflow detected" before reading the model.

**Limits it states.** Proofs are over exact rationals, the C runs in `double`; the probe shows the findings survive floating point. "`lookup` is monotone on [0,1]" is not yet a theorem. Circular and force-main closed forms, parabolic and power shapes, mod-basket, rect-round, irregular, custom and street sections are not covered; they need Mathlib, which could not be downloaded.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [Conduit cross-sections](../concepts/conduit-cross-sections.md), [The SWMM findings register](../concepts/findings-register.md).
