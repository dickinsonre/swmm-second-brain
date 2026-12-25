---
title: "S476: Do the SWMM 5.2.4 faults carry into OpenSWMM 6? (17 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-swmm6-check-2026-12-17.md
kind: run-record
author: Robert Dickinson
published: 2026-12-17
ingested: 2026-12-19
tags: [swmm6, swmm5, findings, verification]
drafted_by: Claude (Anthropic), per its AI-use line
reviewed: 2026-12-25
---
**What it is.** `engine/swmm6/README.md` in dickinsonre/swmm5-xsect-lean (17 December 2026): each Lean finding and several USEPA issues run on stock SWMM 5.2.4, patched 5.2.4 and OpenSWMM 6.0.0-alpha.4 (`swmm6_rel` at 5ba6b2f, 12 December 2026), or checked by reading the SWMM6 source. Raw file: [raw/notes/swmm5-xsect-lean-swmm6-check-2026-12-17.md](../../raw/notes/swmm5-xsect-lean-swmm6-check-2026-12-17.md).

**How it was written.** "AI use: Claude (Anthropic) built SWMM6, ran the comparison and wrote this summary." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Carried over, SWMM6 gives the 5.2.4 answer: findings 6 and 32 (the Type 3 pump deck: −220.034% stock and SWMM6, −0.075% fixed), 8, 9, 12, 13 (= #248), 14, 17, 18, 20, 22, 24, 28, 29, 31 (−37.185% stock, −37.183% SWMM6), 33, 34 on the legacy `.hsf` path, and USEPA #210, #218, #240.
- Fixed or changed in SWMM6: 21 (Hargreaves NaN), 35 (= #144), 36 (= #206), #140, #242, #243, #244, #216, #247/#238 (SLOT with VARIABLE_STEP: −22.657% and 83.74% of steps not converging in 5.2.4; 0.000% and 0.16% in SWMM6), #207 and #230 (now warnings), and 5.
- Checked on 17 December by deck or by reading: 1 carried ("same code, XSectLookup.hpp 85-90"); 2, 7 (after the first step), 10, 11, 15, 16, 19 (by default), 25, 27 and 30 carried; 3 changed, "but not to the table peaks either" (1.06321, 1.07299, 1.06010 against 5.2.4's 1.065, 1.077, 1.045); 4 not present.
- Finding 34: SWMM6's own checkpoint restores both ends of the step, but its legacy `.hsf` reader copies 5.2.4 and "loses the same water".
- The finding titles the table gives: 24 CLOCKTIME at midnight skipped; 25 RTK ordinates do not sum to R; 26 RTK tBase truncated ("on purpose for parity" in SWMM6); 27 RTK accepts K ≤ 0; 30 concentration treatment reapplied each step.
- USEPA #160, #167, #227, #229 and #236 remain untested on SWMM6.

**Disagrees with another source.** Finding 1 is "Carried" here; [S447](S447-swmm5-xsect-lean-v6-fast-lookup.md) found all of OpenSWMM 6's tables pass the low-end slope test, and [S464](S464-swmm6-lean-readme.md) says the rebuilt egg table removes it (Q156).

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md).
