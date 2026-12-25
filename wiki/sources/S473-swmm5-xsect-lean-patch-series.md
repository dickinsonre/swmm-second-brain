---
title: "S473: Test fixes as a patch series, 25 patches against EPA SWMM 5.2.4 (14 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-patches-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [swmm5, findings, patches, verification]
drafted_by: Claude (Anthropic), per the repository's AI-use section
reviewed: 2026-12-25
---
**What it is.** `patches/README.md` in dickinsonre/swmm5-xsect-lean (14 December 2026): each test fix as a unified diff against EPA SWMM 5.2.4 `src/solver`, applied in order. Raw file: [raw/notes/swmm5-xsect-lean-patches-readme-2026-12-14.md](../../raw/notes/swmm5-xsect-lean-patches-readme-2026-12-14.md).

**How it was written.** The repository README says Claude (Opus 5.5) wrote the patch series ([S471](S471-swmm5-xsect-lean-readme-2026-12-14.md)). Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 25 numbered patches in the default series, for findings 5, 6 (the conserving part), 8, 9, 12, 14, 16, 17, 18, 19, 23, 28, 29, 31, 32, 33, 34, 35, 36, 37, 38 and 39, Caleb Buahin's IO-34, and USEPA #140 and #242. Every one applies to 5.2.4 and to `develop`; on `bug_fixes` some need a hand edit and two are already fixed there.
- The patch table names each finding: 23 RDII month of the rain period; 28 kinematic wave capacity counted twice; 29 plowed snow scaled by area fractions only; 31 on-sag inlet under dynamic wave; 32 rising Type 3 pump curve, negative dq/dh; 33 swale outflow not tied to storage change; 34 hotstart loses groundwater inflow; 35 = USEPA #144 custom ellipse area; 36 = USEPA #206 CN inter-event time; 37 Type 1 pump on a junction with no full volume is never limited; 38 starting conduit volume booked differently from the solver; 39 = Caleb Buahin's NUM-09, outlet-only junction frozen, "his fix, ported".
- Two patches stay out: proportional pump sharing (finding 6), whose one remaining real cost is LONGDA3 (+3.1 points, pumps start more often), and the outfall-end booking (finding 40), "a bookkeeping choice": 315 models with stage outfalls, 94 change, 8 better, none worse.
- Combined engine on 3,052 further corpus models: "169 better and 12 worse in the wider run with 23 patches, each explained; patches 25 and 26 add 7 better". The swale, Green-Ampt and slot fixes came back into the series after their regressions were traced.
- An earlier 21-patch run on 288 models: the changes are exactly the union of the single fixes' changes, byte-identical where one fix applies.
- Spot checks of the combined engine: the 2.0 m custom ellipse carries 6.16 m³/s (stock 4.44); the CN 90 second storm infiltrates 28.22 mm (stock 0.00); a hotstart restart loses 0.00 m³ (stock 43.29). In US units (conversion ours): 217.5 cfs against 156.8 cfs; 1.111 in against 0; 0 ft³ against 1,529 ft³.

**Inside the file.** "The commit before this one said 19; that count was wrong": the 17 earlier patches give 16 better, none worse.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [The 1729 corpus](../entities/corpus-1729.md).
