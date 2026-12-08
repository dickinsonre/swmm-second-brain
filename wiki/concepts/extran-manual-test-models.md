---
title: The EXTRAN manual test models
type: concept
updated: 2026-12-08
sources: [S75, S180, S181, S182, S183, S185, S186, S192, S272, S273, S431]
tags: [extran, test-models, verification, swmm4, swmm5, swmm6, icm]
reviewed: 12/1/2026
changed_after_review: "2026-12-04 (lint): a citation to S183 added to the Example 7 row of the table; 2026-12-08 (S431 ingest): a paragraph headed Added 8 December 2026"
---
The example networks of the EXTRAN manual are the oldest test models still run against every new SWMM engine. Most are one small network, Example 1, with one device added, so a difference in results points at the device.

**Where they come from and where they run**
- Bob's articles trace them to the 1981 EXTRAN 3 manual of CDM, which printed the input files and the output [S180](../sources/S180-li-extran1-extran2-test-files.md). A caption calls them "Seven Classic SWMM5 Hydraulics Test Files" [S180](../sources/S180-li-extran1-extran2-test-files.md).
- EPA's 2006 quality assurance report used ten of them, the Extran examples of the last SWMM 4.4 Users Manual (Roesner and others, 1992) [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md).
- They ship in the SWMM5 download and in EPA's GitHub test suite, and Bob says they are part of ICM SWMM network daily build validation and are used in InfoDrainage [S180](../sources/S180-li-extran1-extran2-test-files.md).
- The [St. Venant Solver Rosetta Stone (app)](../entities/st-venant-solver-rosetta-stone.md) runs Examples 1 to 7 on six solvers [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md).

**The examples** [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md), [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md)

| Example | What it adds | What it tests |
|---|---|---|
| 1 | Seven circular conduits in two branches, two trapezoidal channels, free outfall; inflows of 45, 50 and 40 cfs | Surcharge in conduits 8040, 8060 and 1602 and flooding at node 80608 |
| 2 | Fixed outfall stage of 94.4 ft with a tide gate at node 10208 | Backwater from a fixed tailwater |
| 3 | Bottom (sump) orifice at junction 82309, 2.0 ft, coefficient 0.85 | Bottom orifices |
| 4 | Transverse weir at junction 82309, crest 3.0 ft, coefficient 0.80 | Weirs |
| 5 | Storage unit at 82309, 40.5 ft high, 800 sq ft, drained by a side orifice to a new node 82308 | Storage and side orifices |
| 6 | Off-line wet well 82310 and a Type 1 pump, 20 cfs at 1,200 ft3 | Pumping on wet-well volume |
| 7 | In-line Type 2 pump from 82309 to 15009 | Pumping on inlet depth [S183](../sources/S183-li-extran-example-7-type-2-pump.md) |
| 8 | Several cross-section shapes, two irregular channels, a hot start | Shapes and natural channels |
| 9 | Variable-area storage with a side orifice, peak inflow 42.4 cfs (1.2 m3/s; conversion ours) | Storage geometry |
| 10 | Five Type 3 pumps lifting water up a 50-foot hill between two storage units | Pump switching by depth |

Examples 3 and 4 are described from the Rosetta Stone's conversion, because their pages in the QA report are not in the raw file (Q92) [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md).

**What they have shown**
- 2006: SWMM 4.4h and SWMM 5.0.006 agree closely on the ten, with two differences of assumption (bottom orifices and Type 1 wet wells) and two places where the report doubts SWMM 4 (Example 7 pumping, Example 10 pump flows). See [SWMM 4 against SWMM 5: the 2006 quality assurance tests](swmm4-versus-swmm5-qa-2006.md) [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md).
- 2026: on Example 7, XROUTE's continuity error is -6.87 percent, the same figure as SWMM 4 in 2006; the cause traced is a pump drawing from a dry junction (Register 31). On Example 2, a fixed tailwater is booked as stored water at the end of a run but not at the start, which explains printed errors of -8.88 and -4.05 percent (Register 32) [S186](../sources/S186-st-venant-rosetta-stone-app-md-v2-6-2.md), [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md).
- On Example 1, flooding lost from the network runs from 0 ft3 (ZROUTE as distributed) to 114,824 ft3 (SWMM 5.2.4 with the EXTRAN surcharge rule), depending on the solver and its surcharge rule [S75](../sources/S75-st-venant-rosetta-stone-app-md.md).

**The AI summaries in the 2025 articles.** Each article carries a summary of the .inp "created with AI Help". Where checked, the storage and orifice of Example 5 agree with the QA report and the Rosetta Stone; the Example 6 summary calls the pump curve's volumes "ft head" [S181](../sources/S181-li-extran5-storage-side-orifice.md), [S182](../sources/S182-li-extran-example-6-type-1-pump.md).

**Related.** [EXTRAN](../entities/extran.md); [Pumps and pump curves](pumps-and-pump-curves.md); [Orifices](orifices.md).

**Added 17 November 2026: the ten examples on SWMM 5.2.4.** The [SWMM QA Report Bench (app)](../entities/swmm-qa-report-bench.md) ran EXTRAN1 to EXTRAN10, as the 2006 report set them up, on EPA SWMM 5.2.4 [S192](../sources/S192-swmm-qa-report-bench-app-md.md).
- EXTRAN10, five pumps lifting water up a hill [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md): link 90002 peaks at 56.69 cfs against the 2006 SWMM 5 figure of 40.26 (+40.8 %), the largest difference of the 111 locations; link 90004 at 22.66 against 25.64 cfs (-11.6 %) [S192](../sources/S192-swmm-qa-report-bench-app-md.md).
- EXTRAN4: node 82309 peaks at 12.03 ft with the weir's surcharge flag YES, the default, and 20.28 ft with NO; the 2006 figure shows 14.21 ft [S192](../sources/S192-swmm-qa-report-bench-app-md.md). See [Weirs and outlets](../concepts/weirs-and-outlets.md).
- EXTRAN2's routing continuity error is -4.085 % with the report's options; every other example is within 0.72 % [S192](../sources/S192-swmm-qa-report-bench-app-md.md).
- EXTRAN1: link 1602 peaks at 71.991 cfs read from the .out and 71.99 in the report file; node 82309's maximum depth 21.834 against 21.83 ft [S192](../sources/S192-swmm-qa-report-bench-app-md.md).

**Added 18 November 2026.** Two more apps use the OpenWaterAnalytics copies of the EXTRAN examples. SWMM5 Walks Downhill embeds extran1 to 7, 9 and 10 verbatim from swmm-nrtestsuite commit e609fdbb and fits an inflow factor and a roughness factor on each [S272](../sources/S272-swmm5-walks-downhill-app-md.md). Agreement Is the Null runs examples 1 to 10 without 8b and prices each option difference on example 1 in Manning's n [S273](../sources/S273-agreement-is-the-null-summary.md).

**Added 8 December 2026: EXTRAN 4.4H as a second reference.** [Quiet Failure (app)](../entities/quiet-failure.md) built EXTRAN 4.4H with gfortran 13.3 from WCH_2004_SWMM44H and ran it on the original decks [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). It agrees with EPA SWMM 5.2.4 on 8 of the 11 OWA examples, median link-flow NSE 0.985 to 0.999. The two part on the pumps: example 6, the off-line pump station, 6 of 11 links, with heads upstream of the wet well up to 13 ft apart; example 10, three-point pump curves, 3 of 6, median 0.477 [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). The 2006 QA report also put its doubts about SWMM 4 at the pumps, Example 7 pumping and Example 10 pump flows [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). Rerun on Example 1, 4.4H reproduces the 1988 manual's maximum depths within 0.15 ft at ten junctions and its maximum flows within 5 % at eight of nine conduits; EPA 5.2.4 is within 0.64 ft and 12 % [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). The exception is conduit 8060: 67.6 cfs from 4.4H, 44.2 in the manual, a reading the source marks as doubtful, and 43.7 from EPA 5.2.4 (Q138).
