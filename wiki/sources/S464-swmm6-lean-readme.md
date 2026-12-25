---
title: "S464: swmm6-lean, OpenSWMM 6.0.0-alpha.4 checked in Lean 4 (README, commit 6c6eba9)"
type: source
raw: raw/notes/swmm6-lean-readme-2026-12-17.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-17
ingested: 2026-12-19
tags: [lean, formal-proofs, swmm6, surcharge, continuity, verification]
drafted_by: Claude (Anthropic), Opus 5.5, per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/Swmm6-lean at commit 6c6eba9 (17 December 2026). 172 theorems about OpenSWMM 6.0.0-alpha.4 (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit `ec9f139f`, 2026-12-09): its dynamic wave options, its cross-section tables and the SWMM5 findings that carry into it, each tied to the C++ line it transcribes and to runs beside EPA SWMM 5.2.4. Raw file: [raw/notes/swmm6-lean-readme-2026-12-17.md](../../raw/notes/swmm6-lean-readme-2026-12-17.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Opus 5.5) read the OpenSWMM 6 and EPA 5.2.4 source, wrote the Lean, the engine scripts and the instrumented builds, ran them and wrote the README. "Bob Dickinson asked for Lean proofs for SWMM6 like those done for SWMM5, and to keep going. Bob is responsible for what is published." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Lean 4.24.0, core only; no `sorry`, no `native_decide`; all 172 theorems use only the three standard axioms. The two node updates (`semiNew`, `aaMix`) were run on 128,122 recorded engine calls (79,524 and 48,598), largest difference 5.3e-15 ft.
- Findings made at `ec9f139f`, rechecked at `94c5bb9e` (175 commits later) and `598b907f` (15 December 2026):

| Finding | At 598b907f, as the file gives it |
|---|---|
| S6-3: conduit started above its crown | fixed upstream (e686a129) |
| S6-1: EXPLICIT at long steps | fixed for variable step (PR #245); fixed steps unchanged |
| S6-7: virtual junctions under SEMI_IMPLICIT | fixed upstream (bd3be254, issue #268, "which cites this repo") |
| S6-11: SLOT hot start | mostly fixed upstream; 4 decks still restart with more water than was saved |
| S6-10: MIN_SURFAREA floor under SLOT | open (DynamicWave.cpp:4662) |
| S6-12/13: dynamic slot end credit | open (DynamicWave.cpp:361) |
| S6-9: unwritable SAVE HOTSTART path | open; exit 12, report lost |

- **S6-10.** Above the crown a SLOT junction's depth moves by `dV / max(As, Amin)` but only the slot books volume, so `(Amin − As)·dy` goes unbooked when the floor binds; the same code is in 5.2.4. Small_Pump_FM under `SURCHARGE_METHOD SLOT`: 44.091% (5.2.4) and 45.854% (SWMM6) continuity error; the junctions fill like 12.557 ft² standpipes. A Newton-step candidate gives 0.305%, 0.383% and −1.452% on the three force mains. It is not adopted upstream.
- **S6-12.** DYNAMIC_SLOT gives each end node `0.25 * Ts * L` of slot surface while the conduit books `Ts * L * (dy1 + dy2) / 2`; with a half-width patch and the S6-3 and S6-10 changes, Hazen-Williams goes from 46.353% to −0.067% and pump_exam from 62.951% to 0.039%.
- **S6-14 (note, both engines).** Node surface areas use the lengthened length and conduit volume the input length; over 87 lengthened decks, turning lengthening off makes continuity worse about two times in three. Lengthening stays.
- The rebuilt egg table (2026-11-27, `a19755b3`) removes SWMM5 finding 1 (`egg6_fixed`, `egg524_fails`). All 50 tables of `xsect_tables.hpp` pass the low-end slope test or increase.
- Corpus sample: 397 dynamic wave decks from the 1729 corpus run five ways, 259 gave a result every way; median routing continuity 5.2.4 0.143%, SWMM6 0.130%, SEMI_IMPLICIT 0.152%, DYNAMIC_SLOT 0.179%; SWMM6 matches 5.2.4 within 0.05 points on 228. The status section speaks of "the 258-deck corpus sample" (Q155).
- New at 598b907f: the ledger opens with the volume the first step holds. EXAM2_WITH_TIDE at 10 minutes goes from −87.934% (5.2.4 as well) to 1.015%; at 8 h the same deck reads 12.089% against 0.733% under 5.2.4, "where the two errors cancel".
- Thanks to Caleb Buahin and the OpenSWMM team "for fixing S6-3 on 11 December 2026".

**Inside the file.** The per-file theorem table sums to 151 (our count), not 172; `Lengthening.lean` is named in the text and not in the table (Q155).

**Limits it states.** Lean checks the transcription, not the C++; exact rationals; TPA, finite volume, 2D and transport not modelled; the new findings come from small decks.

**Feeds:** [swmm6-lean](../entities/swmm6-lean.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [The 1729 corpus](../entities/corpus-1729.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
