---
title: "S454: swmm1-lean, SWMM 1 (1971) in Lean 4 (README, commit b5e798e)"
type: source
raw: raw/notes/swmm1-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, swmm1, swmm-history, verification]
drafted_by: Claude (Anthropic), the work, checks and findings per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm1-lean at commit b5e798e (14 December 2026). Theorems about EPA SWMM Version 1 (October 1971, report 11024 DOC 10/71, the Volume IV program listing), block by block, with the Fortran cards and the C translation of the [SWMM 1 Engine (app)](../entities/swmm-1-engine-app.md) run beside them. Raw file: [raw/notes/swmm1-lean-readme-2026-12-14.md](../../raw/notes/swmm1-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section: Claude (Anthropic) did the work on 12 and 13 December 2026 at Robert E. Dickinson's direction. He asked for Lean proofs of the SWMM 1 code in both Fortran and C and supplied the engine source, the listing and the book. Claude read the cards, wrote the Lean files, the Python mirror and the checks, built the probe and one-trip engine variants, ran every check, wrote the findings, then installed Lean 4.24.0, compiled the files and repaired four proof steps that failed. "Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Status 14 December 2026: all thirty-five files compile under Lean 4.24.0; 476 theorems; no `sorry`; axioms limited to propext, Classical.choice and Quot.sound (`checks/axioms.txt`).
- House style of swmm5-xsect-lean: exact rationals, no Mathlib, each definition a card-by-card transcription with the card in a comment.
- Coverage: the Runoff Block (stages 1 to 9), the Transport Block (stages 10, 11, 15, 19, 20, 21, 22, 23, 24, 25), the Storage Block (12, 16, 17, 18, 26, 31), the Receiving Water Block (13, 14, 30), and stages 32 to 35 on the whole program: card blank rules, blocks joined by tape, the give-up exits of ROUTE and QUAL's clip.
- Every statement was also checked with Z3, sympy or exact evaluation (`checks/prove.py`), and ten experiments tie the statements to the C engine.
- `checks/cards.py` compares 614 Fortran cards with the C; `checks/doloops.py` censuses 58 Runoff DO loops, one-trip against zero-trip; `checks/allblocks.py` covers the 65-unit archive and all 402 DO loops.
- Stage 32 builds the whole program from all 67 C files of the archive's f2c translation, unchanged, on a stand-in FORTRAN runtime written for the repository (`checks/rt/rt.c`), and runs ten decks against the 1971 tables with the archive's scoring scripts.
- Stage 27: a deck with two gutters draining to each other stops the Runoff C engine on a memory fault, "that is the finding".
- `engine/make_qvariants.py` makes two copies of `sfqual.c`, each with one finding's cards changed (SFQU188; SFQU221 to 224), "to measure findings 86 and 87".
- Units: US customary, because the 1971 cards are.

**Limits it states.** `lake build` shows each theorem follows from the Lean definitions; that the definitions say what the cards say rests on reading them side by side, on `cards.py` and on the engine experiments. Exact rationals stand in for IBM 360 reals and C floats; `D**1.6666667` is an unknown non-decreasing function; Newton convergence is measured, not proved.

**Inside the file.** The table row for `checks/prove.py` says "12 false controls"; the Run it section says "110 false controls must be refused" (Q155). Its findings, numbered at least to 87, are in `FINDINGS.md`, which is not in raw (Q153).

**Feeds:** [swmm1-lean](../entities/swmm1-lean.md), [SWMM 1 (1971)](../entities/swmm-1.md), [SWMM 1 Engine (app)](../entities/swmm-1-engine-app.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md), [SWMM 1 listing faults](../concepts/swmm1-listing-faults.md).
