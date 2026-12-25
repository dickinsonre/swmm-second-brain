---
title: "S453: SWMM 1 full reconstruction, working notes (11 to 13 November 2026)"
type: source
raw: raw/notes/swmm1-engine-build-notes.md
kind: note
author: Robert Dickinson
published: 2026-11-13
ingested: 2026-12-19
tags: [swmm-history, swmm1, verification, findings, wasm]
drafted_by: Claude (Anthropic), its working notes while rebuilding SWMM 1 at Bob's request
reviewed: 2026-12-25
---
**What it is.** The state file Claude kept while typing in and running the whole October 1971 SWMM listing (Volume IV) for the [SWMM 1 Engine (app)](../entities/swmm-1-engine-app.md), from Bob's "do them all" of 11 November 2026 to version 3.6 on 13 November. It logs pages typed, tools, checks, findings and what was not done. Raw file: [raw/notes/swmm1-engine-build-notes.md](../../raw/notes/swmm1-engine-build-notes.md).

**How it was written.** Claude's own notes, written for itself to "re-read after any context reset". Every run, count and finding in it is Claude's; none was rerun by a person. The app summaries [S01](S01-swmm1-engine-app-md.md), [S73](S73-swmm1-engine-app-md-v3-13.md) and [S391](S391-swmm1-engine-app-md-v3-15.md) were written from the same work; the notes carry details they leave out.

**Claims worth keeping**
- Card totals: Executive 389, Runoff 1,311, Transport 4,114, Storage 3,918, Receiving Water 2,468; 12,200 in all.
- Method from page 128 on: a character classifier trained on 154,000 labelled character images from verified pages 9 to 125, about 95 % right on its own and 98 to 99.5 % with a character-trigram language model; 6 to 17 cards a page still needed a fix. An ink check compares each typed card with the scan's row count and column occupancy.
- Sources read: Volume IV in full and about 150 of the 359 pages of Volume III by version 3.0; Volume II read for version 3.1; Volume I not read.
- Three builds: the WebAssembly and native f2c builds print byte-identical output on all five test decks (21,804 numbers). GNU Fortran against f2c: Transport 48 of 6,346 numbers differ by more than 0.1 % (largest 0.5 %), Storage 114 of 9,213 (largest 3 %, on small values), Receiving Water 152 of 3,159 (largest 7.7 %, on small channel flows, in a run whose time step is over the printed limit).
- Volume III Transport example: the element table matches manual Table 4-11 to the printed digit; outflow hydrographs at six elements match to 0.001; four differ by up to 0.4 % in the first steps, traced to `INIT 55`. The manual's circular-pipe table (Table 4-9) matches all 51 rows read from the listing.
- Receiving Water example, day 2: the six printed junction stages agree to 0.001 ft; channel flows agree to about 0.1 %, except channel 11-14 in hours 3 to 5 (1,553 against 682 cfs), where the manual's run had a storm tape at node 14 and this one had none.
- Baker Street, San Francisco: 95 flow and cost numbers, 88 identical to the printed digit and all within 1 %. Quality does not agree: 1971 BOD 70,998.1 lb, listing 2,164.2 lb. A build with the divide by 60 at `TRAN346` removed (and the `TRCH 58` refusal lifted) gives 74,642 lb and reproduces the percent removed at 1:25, 2:35 and 3:45; hours 0:15, 4:55 and 6:05 are not reproduced.
- Wingohocking, Philadelphia: dry-weather flows 51 of 51; July storm peak 2,599.1 cfs at step 27 and a second crest of 1,705 cfs, against about 2,600 and 1,700 read by eye from Figure 5-4. The August storm was not reproduced (first crest 1,294 against 1,264.67; storage input 84.823 MG against 78.091).
- Cincinnati, Bloody Run: outfall dry-weather flow 13.940 cfs, the table's "Reported" value; peak 1,821.2 cfs at step 14, against about 1,770 at 8:45 read from Figure 3-9.
- Kingman Lake, Washington: storage design 55 numbers, 53 identical to Table 4-3. Totals 403,815 lb SS and 38,507 lb BOD against 581,000 and 46,500.
- Findings the summaries do not list: `DPSI 67` divides by 0.01 for a central difference of plus and minus 0.0005 (SWMM 4 has 0.001); pi is typed 3.1415965 at `DEPT 73` (also in SWMM 4.4H) and 3.1417 and 3.141597 in RADH; the 1971 depth table `DNORM` for the circular pipe is not monotonic in rows 0.02 to 0.34 (0.05273, 0.08574, 0.24194, 0.41581, 0.15280, ...) and differs from SWMM 4.4H, and the manual's Table 4-9 prints the same values; `TSTC 45` has a computed GO TO of 8 labels, so ISTOUT = 9 falls into the pump section and divides by QPUMP*DT; `TRTD566` and `STRD402` test KFLAG, which TRTDAT never sets; `TREA776` uses 28.3 where three other cards use 28.32.
- Messages on the cards: GRAPH prints "THIS ERROR RESULTED IN A SYSTEM BLOW-UP AT STANFORD ON FORTRAN H, JUNE 1970. DAS"; comment cards name EJF, AJB and G.T., and HIGHRF says it is "ONLY VALID FOR DT = 10 MIN."
- Not done: the Volume III Storage example (it needs a "Smithville" Transport tape that is not printed), Kingman Tables 4-4 and 4-5, Receiving Water with the Kingman tape, and Cincinnati's April storm.

**Checked at ingest.** 389 + 1,311 + 4,114 + 3,918 + 2,468 = 12,200. 95 - 88 = 7 Baker Street numbers off the printed digit, the "88 of 95" of [S01](S01-swmm1-engine-app-md.md).

**Feeds:** [SWMM 1 listing faults](../concepts/swmm1-listing-faults.md), [Verification against printed runs](../concepts/verification-against-printed-runs.md), [SWMM 1 Engine (app)](../entities/swmm-1-engine-app.md), [SWMM 1 (1971)](../entities/swmm-1.md).
