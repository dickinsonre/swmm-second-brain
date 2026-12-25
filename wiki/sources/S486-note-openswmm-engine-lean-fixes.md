---
title: "S486: OpenSWMM 6 fixes that name Bob's Lean findings, from the commit messages (swmm6_rel at fd15b3a5)"
type: source
raw: raw/notes/openswmm-engine-lean-fixes-2026-12-23.md
kind: note
author: Caleb Buahin and the OpenSWMM contributors (commit messages)
published: 2026-12-23
ingested: 2026-12-23
tags: [swmm6, openswmm, lean, findings, continuity]
drafted_by: Claude (Anthropic), Part 1; Part 2 is the project's own commit messages
reviewed: 2026-12-25
---
**What it is.** The messages of 32 commits to HydroCouple/openswmm.engine, branch `swmm6_rel`, read at fd15b3a5 (23 December 2026). Twenty-eight answer findings from Bob's Lean work; four are follow-ups. Raw file: [raw/notes/openswmm-engine-lean-fixes-2026-12-23.md](../../raw/notes/openswmm-engine-lean-fixes-2026-12-23.md).

**How it was written.** Part 1 is Claude's reading of the repository. Part 2 is the project's own text, copied unchanged: primary for what the project changed and what it measured. Nothing was built or run for this wiki.

**Claims worth keeping** (copied from the messages)
- Changed for numbered SWMM5 Lean findings: 2, 3, 6, 8, 10, 12, 14 to 20, 22, 23, 24, 27 to 31, and the groundwater booking that is finding 11 here (the commit calls it 30). That is 22.
- Finding 9: the commit corrects the bottom area of a metric storage unit, 10.76 times too small. It does not say the Newton test order changed.
- S6-10 and S6-11: a slot-sealed junction takes a Newton step in place of the MIN_SURFAREA floor. Under SLOT, EXPLICIT, Small_Pump_FM goes from 45.854 to 0.000 %, pump_exam from 59.292 to 0.429 %, the Hazen-Williams force mains from 49.135 to 0.000 %. The project's unrelaxed step did worse than a relaxed one on two decks: air_release_valve SLOT (6.206 against −5.244 %) and extran1_control_rules DYNAMIC_SLOT (−4.228 against −0.844 %).
- A follow-up on 21 December solves neighboring sealed junctions together: extran3-rtc had failed to converge in 47.57 % of steps after the first fix, 0.69 % now.
- Also changed: S6-7, S6-9, S6-12, S6-13 and S6-17.
- Finding 28: the kinematic wave inflow is capped at full flow before the solve. 252 of 1,327 distinct kinematic wave decks change, 219 of them parser mutants of one deck.
- Finding 31: the sag decks close to within 0.2 %, from −37 % and −41 %. Of 1,388 dynamic wave decks that run to the end in both builds, 74 change.
- Findings 10 and 23: RDII inflow goes from 250 to 500 m³ (hand 500), 513 to 428 (427.5) and 550 to 600 (600).
- 21 of the 28 messages say the change "departs from EPA SWMM 5.2.4". The bundled legacy engine carries most of them too.
- Commit 1fcd4026 credits Bob's "machine-checked assessment of 6.0.0-alpha.4" and says his 1729-model corpus is what the slot changes were measured on.
- Status: `[Unreleased]` in the CHANGELOG. No engine release tag holds the changes; the Python tag py-v6.0.0a4.dev5 (20 December 2026) does, and PyPI has that version.

**What it does not show.** The search found no message naming findings 1, 4, 5, 7, 13, 21, 25, 26 or 32 to 40. That does not prove nothing changed there. S6-17 describes the same defect as finding 40; Claude makes that link, not the commit.

**Bears on open questions** Q124 (FV at the alpha.3 tag), Q142 (LICENSE at 8dd7387c), Q156 (finding 1) and Q158 (finding 28 and F1).

**Feeds:** [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [swmm6-lean](../entities/swmm6-lean.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [RDII unit hydrographs](../concepts/rdii-unit-hydrographs.md).
