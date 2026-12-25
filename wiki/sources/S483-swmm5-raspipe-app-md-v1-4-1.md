---
title: "S483: SWMM5 RASPIPE, technical summary v1.4.1, with the HEC-RAS 7.0.2 comparison"
type: source
raw: raw/apps/swmm5-raspipe-v1.4.1.md
kind: app-md
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [apps, swmm5, raspipe, hec-ras, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The app's own technical summary, `app/dist/SWMM5-RASPIPE.md` in SWMMBobSWMM6/swmm5-raspipe, version 1.4.1 (15 December 2026), engine 1.3.1, build f338daf59a52. Its `file:` line is `SWMM5-RASPIPE.html`; v1.3's summary said `swmm5-raspipe.html`. Raw file: [raw/apps/swmm5-raspipe-v1.4.1.md](../../raw/apps/swmm5-raspipe-v1.4.1.md).

**How it was written.** As [S482](S482-swmm5-raspipe-readme.md). "Apart from the two 1.4.1 fixes, which Bob merged, no person has reviewed the code, the figures or this text." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- HEC-RAS 7.0.2 rerun check: two runs of five plans on Bob's Windows machine "match to the last bit in all 1,075 result datasets"; against HEC's shipped files (7.0 and 7.0.1), heads within 0.044 ft on every plan.
- EXTRAN 1 against HEC-RAS 7.0.2, every minute for 6 h, mean head difference: RASPIPE 0.237 ft; rim at 80608 raised to RAS's ponded head 0.192 ft; with full-pipe storage and rim raised 0.111 ft; EPA 5.2.4 DYNWAVE 0.411 ft, rim raised 0.382 ft. Heads within 0.1 ft: 66% for RASPIPE with the rim raised, 33% for EPA.
- Other plans, rim matched, mean head difference RASPIPE / with storage / EPA: EXTRAN 2 0.187 / 0.113 / 0.374 ft; EXTRAN 4 (weir) 0.157 / 0.157 / 0.327 ft; EXTRAN 5 (orifice) 0.710 / 0.721 / 0.894 ft.
- "Every plan misses the pass band set beforehand (90% of nodes and pipes within 0.1 ft and 2% of peak at 90% of instants)."
- Full-pipe storage read from RAS's own cell tables: 10,862 ft³ beyond the tables in pipes 8040, 8060 and 1602 while full; 12.57 ft² per full cell per ft of head on EXTRAN 1, 12.39 on EXTRAN 2.
- U-tube, exact period 441.7 s: RASPIPE SWE 441.7 s, EPA 5.2.4 521.2 s. Stoker dam break, exact bore 17.01 ft/s: −3.3% at theta 1, +0.2% at theta 0.6.
- Open register items: RP-9, RP-16, EPA-1 (SLOT overstates pump flow into a full pipe, 11.8%; USEPA issue 231), EPA-2, EPA-3 (a full conduit still adds surface area to its end nodes; U-tube period 18.0% long while continuity reads 0.000%), RP-17, RP-18 (81009 sits 0.19 ft above RAS), RP-19 (EXTRAN 5, 0.7 ft, not traced), RP-22.
- Complexity index 65.4 (HydroCouple = 100).

**Disagrees with another source, slightly.** The volume beyond RAS's tables is 10,862 ft³ here and 10,864 ft³ at minute 133 in [S462](S462-hecras1d-lean-readme.md) (Q157).

**Supersedes** [S196](S196-swmm5-raspipe-summary.md) (v1.3, written from the page) as the current summary.

**Feeds:** [SWMM5 RASPIPE](../entities/swmm5-raspipe.md), [HEC-RAS](../entities/hec-ras.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md).
