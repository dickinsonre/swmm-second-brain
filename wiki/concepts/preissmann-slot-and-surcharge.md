---
title: Preissmann slot and surcharge
type: concept
updated: 2026-12-23
sources: [S01, S04, S05, S08, S20, S21, S22, S55, S60, S75, S79, S188, S209, S280, S281, S282, S377, S378, S379, S448, S455, S461, S462, S464, S486, S495]
tags: [hydraulics, swmm5, icm, surcharge]
reviewed: 12/1/2026
changed_after_review: "2026-12-12 (S448 ingest): Added paragraph: SLOT area finding (S448); 2026-12-19 (S455 and S461 and S462 and S464 ingest): Added paragraph: storage above the crown in four engines (S455, S461, S462, S464); 2026-12-23 (S486 ingest): Added paragraph: the MIN_SURFAREA floor replaced in OpenSWMM 6; 2026-12-23 (S495 ingest): a paragraph added at the end, headed Added 23 December 2026 (S495): Bob proposing a Preissmann slot for Transport on the list in 1997"
---
When a closed pipe fills, the free-surface equations stop applying. The Preissmann slot keeps them valid by putting a narrow virtual slot above the crown: the water level rises into the slot, and the slot width sets the wave speed. A narrower slot gives a faster wave, closer to real pressurized behavior, and needs a smaller time step [S20](../sources/S20-li-edition-54-two-solvers.md).

**Wave speeds, as the source gives them.** A pressure wave in a full pipe travels at roughly 3,300 ft/s (the source says 1,000 m/s; conversion ours), against 3 to 16 ft/s (1 to 5 m/s) for a gravity wave in a partly full pipe [S20](../sources/S20-li-edition-54-two-solvers.md).

**In the two programs**
- [InfoWorks ICM](../entities/infoworks-icm.md) has used the slot as its surcharge method from the beginning [S20](../sources/S20-li-edition-54-two-solvers.md).
- [EPA SWMM 5](../entities/swmm-5.md) inherited a separate surcharge algorithm from [EXTRAN](../entities/extran.md) that switches between open-channel and pressurized equations [S20](../sources/S20-li-edition-54-two-solvers.md). EXTRAN is still the default surcharge method in SWMM 5.2 [S01](../sources/S01-swmm1-engine-app-md.md).
- The SLOT option was added in build 5.1.013, which EPA's update notes date to 10 May 2018 [S22](../sources/S22-li-ten-problems.md).

**The two methods do not give the same steady state.** Register entry F-0001: a pump feeding a pressurized 1 ft pipe against a fixed 8 ft tailwater in EPA SWMM 5.2.4 settles at 5.0586 cfs under EXTRAN and 5.2475 cfs under SLOT, 3.7 % higher. The entry cites USEPA issue 231 and is marked unconfirmed until rerun [S04](../sources/S04-findings-register-seed.md). Bob's notes also record a SLOT-versus-EXTRAN difference between SWMM5 builds, found with the Four-Engine Pipe Comparator [S05](../sources/S05-swmm5org-article-facts.md).

**How the EXTRAN-method surcharge works in SWMM 5** [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md)
- A node is surcharged when every conduit connected to it is full, or its water level is above the crown of the highest connected conduit.
- A surcharged node has no free volume left, so its head cannot come from the ordinary surface-area formula. It is updated by a perturbation equation that drives the sum of flows at the node to zero.
- A blending factor eases the switch: by the time the water is 25 % above the highest conduit, the update is 98 % pure surcharge.
- Under-relaxation is not applied to the head of a surcharged node.
- The manual as read (May 2017) describes this method only; the SLOT option came a year later.

**Other approaches in Bob's work.** A Slot-Free Pressurization app, and a Preissmann box branch in his fork of EPA SWMM [S08](../sources/S08-swmm5org-topic-inside-swmm5.md). A planned fix: SWMM 5's slot has a fixed width of about 1 % of the pipe diameter, and the proposal is to narrow it as pressure stabilizes [S55](../sources/S55-swmm-brain-readme.md).

**Disagreements**
- [S20](../sources/S20-li-edition-54-two-solvers.md) says 5.1.013 was "released around 2012". [S22](../sources/S22-li-ten-problems.md), which cites EPA's update notes, and [S21](../sources/S21-li-edition-56-swmm-history.md)'s table both say 2018. Open question Q01 in [Open questions](../open-questions.md).

**Added 15 November 2026.** Measurements from the [St. Venant Solver Rosetta Stone (app)](../entities/st-venant-solver-rosetta-stone.md), on Example 1 of the EXTRAN manual at a 20-second step [S75](../sources/S75-st-venant-rosetta-stone-app-md.md): EPA SWMM 5.2.4 loses 114,824 ft³ to flooding with SURCHARGE_METHOD EXTRAN and 78,582 ft³ with SLOT. The same input in OpenSWMM gives 114,824 and 89,559, because there the slot area does not convey flow. Formulas as the summary reads them: SWMM 5.2.4's slot width is 0.5423 wMax exp(-(y/yFull)^2.4), and 0.01 wMax above 1.78, at `dwflow.c:584-587`; the head spike of the EXTRAN method grows as the time step shrinks, to 153.61 ft at a 5-second step against 134.62 ft at 20 seconds. These add a second case to F-0001 above, on a different network. See [The crown cap at mid-pipe](crown-cap-at-mid-pipe.md) for why a pipe surcharged at one end is treated as partly full, [OpenSWMM 6 solvers, measured](openswmm6-solvers-measured.md), and [Teacher-Forced SWMM (app)](../entities/teacher-forced-swmm.md), which tests three slot momentum variants written from EPA issue 231 [S79](../sources/S79-teacher-forced-swmm-summary.md).

**Added 16 November 2026, from Bob's 2021 webinar** [S188](../sources/S188-talk-water-talks-icm-sim-vs-icm-swmm-2021.md). Spoken claims:
- SWMM 5's slot width is 1 %, with the Sjöberg formula as the pipe nears full. ICM sets its slot width from a celerity ratio: 14.4 gives 1 %, 20 gives 2 %, or the user enters a width.
- A SWMM 5 force main still uses the slot; an ICM force main does not.
- For a comparison with ICM, use SLOT in SWMM 5: it "matches better what ICM does". On his inverted siphon, SWMM 5 ran better with SLOT than with EXTRAN.
- He says Lew Rossman added the slot "two years ago". In a talk of 2021 that points to about 2019, a third date beside Q01's 2012 and 2018; EPA's update notes, cited by [S22](../sources/S22-li-ten-problems.md), give 10 May 2018.

**Added 17 November 2026.** [The Rigid Column Test (app)](../entities/rigid-column-test.md) puts a full pipe 3,281 ft (1,000 m) long between fixed heads, which has an exact answer, to 5.2.4 and OpenSWMM 6.0.0-alpha.4. EXTRAN lands on the exact curve within 1 % in both; the 5.2.4 SLOT measured a celerity of 87.6 to 93.5 ft/s (26.7 to 28.5 m/s) against its 91.2 ft/s (27.8 m/s) and carried +3.814 % on the steady velocity; the stock dynamic slot ran a factor of 1.414 fast [S209](../sources/S209-rigid-column-test-summary.md). The conversions are ours. A summary Claude wrote from the page (Q108).

**Added 18 November 2026.** Two app pages measure the slot in OpenSWMM 6 alpha 4. On a three-pipe model SLOT gives 5.31 ft at J1 and DYNAMIC_SLOT 5.40 ft, where EPA 5.2.4's SLOT gives 5.22 ft [S280](../sources/S280-run-swmm6-ten-minutes-summary.md). On a ponded chain the dynamic slot's 82 ft/s pressure wave (DPS_CELERITY 25 m/s) shrank the average step from 6.5 s to 1.3 s [S281](../sources/S281-swmm6-in-diagrams-summary.md), and on a still pool it books slot water as stored volume, +25.5% in one full pipe [S282](../sources/S282-forma-swmm6-summary.md).

**Added 19 November 2026.** Three more apps put numbers on the slot. In [swmm524-fvlink](../entities/swmm524-fvlink.md)'s finite-volume links the slot is static, with a celerity of 100 ft/s and a width capped at 5 % of the maximum width, and its area is left out of friction [S377](../sources/S377-fv-link-lab-app-md.md). The [Four-Engine Pipe Comparator](../entities/four-engine-pipe-comparator.md) uses c_slot = sqrt(g*A_full/(f*D)) for a slot of width f*D. On a 3 ft pipe a 1 percent slot gives 87.07 ft/s, against a half-full open-channel celerity of 6.16 ft/s; on a 330 ft pipe at 3 ft/s and Cr 0.75 that is a SWMM5 SLOT step of 2.75 s, against 14.72 s under EXTRAN [S378](../sources/S378-four-engine-pipe-comparator-app-md.md). On OpenSWMM 6.0.0-alpha.3, SURCHARGE_METHOD DYNAMIC_SLOT alone raised the peak of the [EXTRAN Features Upgrader](../entities/swmm5-to-swmm6-extran-upgrader.md)'s demo chain from 14.38 to 16.32 cfs [S379](../sources/S379-swmm5-to-swmm6-extran-upgrader-app-md.md).

**Added 12 December 2026: the slot's area falls as the head rises.** In EPA SWMM 5.2.4 the area above the crown under SLOT is the slot width at the current depth times the height above the crown (`dwflow.c` 575-590, 618-619), not the integral of the width. The Sjoberg width falls fast, so the area falls from 1.29 to 1.78 full depths; stored conduit volume falls by about 2% of a full pipe as surcharge rises from 0.3 to 0.8 pipe depths [S448](../sources/S448-swmmdynwave-lean-readme.md). How much this moves results is not measured. A Lean proof and engine runs by Claude (AI-written passage, not checked here). See [Lean findings in EPA SWMM 5.2.4](lean-findings-swmm524.md).

**Added 19 December 2026: storage above the crown, in four engines.** Four December sources turn on the plan area a junction or cell is given once it is full.
- SWMM 5.2.4 and OpenSWMM 6, SLOT. A junction above its crown rises on the MIN_SURFAREA floor, but only the slot books the water. Small_Pump_FM loses 44.091 % and 45.854 % [S464](../sources/S464-swmm6-lean-readme.md).
- EXTRAN III and SWMM 5.2.4. A trial 12.566 ft² manhole at surcharged junctions settles EXAM59 at every step and trial limit tried. The README says a release "would need the manhole as its own option, not MIN_SURFAREA" [S455](../sources/S455-extran3-lean-readme.md).
- HEC-RAS 7.0.2. The mass balance implies 12.57 ft² per full cell per ft of head above the crown on EXTRAN 1, "close to 4π ft² (12.566 ft²)", but nothing shows RAS sets it that way [S462](../sources/S462-hecras1d-lean-readme.md).
- RASPIPE. `RASPIPE_PRESSURE_AREA 12.566` was the test value for a ponding fault that is now fixed [S461](../sources/S461-swmm5-raspipe-lean-readme.md).

**Added 23 December 2026: the floor replaced in OpenSWMM 6.** A plain junction that stays above its crown under SLOT or DYNAMIC_SLOT now takes a Newton step on the slot's own area [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). Small_Pump_FM goes from 45.854 to 0.000 % under SLOT and from 49.742 to 0.836 % under DYNAMIC_SLOT, both with EXPLICIT node continuity [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). Junctions with an orifice, weir or outlet keep the old rule [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). EPA 5.2.4 has the old lines (`dynwave.c` 669-698) [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). The project's numbers, not rerun here.

**Added 23 December 2026 (S495): a slot proposed for Transport in 1997.** On 24 November 1997 (the thread's date) Bob wrote on the SWMM-USERS list that a Preissmann slot could be added to the Transport block: Transport describes a conduit shape with 51 numbers, and "an extra 3 or 4 numbers" would add a slot at the top, letting Transport carry pressure and surcharged flow as a screening model for Extran [S495](../sources/S495-openswmm-full-text-export.md). A proposal in a forum post, 21 years before SLOT arrived in SWMM 5.1.013 as an option; whether it was built is not in the threads read so far.
