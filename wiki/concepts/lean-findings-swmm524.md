---
title: "Lean findings in EPA SWMM 5.2.4"
type: concept
updated: 2026-12-23
sources: [S425, S426, S445, S447, S448, S471, S472, S473, S474, S476, S477, S478, S486, S489, S490, S491]
tags: [lean, formal-proofs, swmm5, findings, verification]
reviewed: 2026-12-25
---
One list of the defects that Bob's Lean work reports in EPA SWMM 5.2.4, by number. Findings 1 to 4 come from the cross-section work [S425](../sources/S425-swmm5-xsect-lean-readme.md), 5 to 22 from [SwmmDynwave](../entities/swmmdynwave-lean.md) [S448](../sources/S448-swmmdynwave-lean-readme.md), and R1 to R3 from the RTK work [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md); 23 to 40 are named in the December patch series and OpenSWMM 6 check [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md). Every item rests on Lean proofs and engine runs made by Claude and described in AI-drafted READMEs. Only findings 1 to 3 have been rerun on the v5.2.4 tag for this wiki [S426](../sources/S426-note-formal-proofs-citations-checked.md). Status for the rest: as the source states it, not confirmed here.

| # | Where | Defect | Source |
|---|---|---|---|
| 1 | `xsect.c` lookup | egg section factor jumps near empty | [S425](../sources/S425-swmm5-xsect-lean-readme.md) |
| 2 | `xsect.c` | RECT_TRIANGULAR accepts a triangle taller than the section | [S425](../sources/S425-swmm5-xsect-lean-readme.md) |
| 3 | `xsect.c` | `sMax` multipliers differ from table peaks | [S425](../sources/S425-swmm5-xsect-lean-readme.md) |
| 4 | `swmm5.c` 1593 | 260-byte `realpath()` buffer aborts fortified builds | [S425](../sources/S425-swmm5-xsect-lean-readme.md) |
| R1 | `rdii.c` 1393-1398, 1024 | RTK ordinates sum to R × S, not R, unless the interval divides tPeak and tBase; the RDII Ratio prints the biased value | [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md) |
| R2 | `rdii.c` | tBase truncated to the second | [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md) |
| R3 | `rdii.c` | K = 0 and K < 0 accepted with no warning | [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md) |
| 5 | `dwflow.c` 575-619 | SLOT area above the crown falls as head rises | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 6 | `dynwave.c` 487-493 | pumps on a shared wet well depend on order, can take twice the inflow | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 7 | `dynwave.c` 213-226 | first variable step below `MINIMUM_STEP` | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 8 | `subcatch.c` 938-962 | ponded water booked to evaporation and infiltration both | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 9 | `infil.c` 846-856 | Green-Ampt Newton test before the step | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 10 | `rdii.c` 982-996, 1200 | rain resampled on the shortest-limb grid; ratio hides it | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 11 | `gwater.c` 566-624 | groundwater books end-of-step fluxes | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 12 | `lidproc.c` 481-485 | roof disconnection with roughness 0 never drains | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 13 | `link.c` 1928-1932, 2157-2161 | orifices and surcharging weirs drop Villemonte at the crown | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 14 | `culvert.c` 207-210 | mitered culverts use ten times HDS-5's slope term | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 15 | `routing.c` 279-283, `controls.c` 1273 | `TIME =` premise between rule evaluations never fires | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 16 | `inlet.c` 1462-1468 | grate inlet captures negative flow on steep streets | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 17 | `controls.c` 1146-1150 | PID uses the routing step when RULE_STEP is set | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 18 | `link.c` 2309, 2360-2361 | partly open V-notch uses the triangle's exponent | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 19 | `link.c` 1859-1867 | submerged bottom orifice counts the tailwater twice | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 20 | `climate.c` 910 | monthly adjustment makes evaporation negative | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 21 | `climate.c` 998 | Hargreaves NaN above the Arctic Circle | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 22 | `massbal.c` 888-892 | any imbalance under 1 ft³ prints as 0.000% (a 7.2% imbalance on a lab flume) | [S448](../sources/S448-swmmdynwave-lean-readme.md) |
| 23 | `rdii.c` | RDII month of the rain period | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md) |
| 24 | `controls.c` 511, 1273, 1405-1411 | CLOCKTIME at midnight skipped | [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md), [S490](../sources/S490-swmm5-lean-findings-document.md) |
| 25 | `rdii.c` | RTK ordinates do not sum to R | [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md) |
| 26 | `rdii.c` | RTK tBase truncated | [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md) |
| 27 | `rdii.c` | RTK accepts K ≤ 0 | [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md) |
| 28 | `kinwave.c` | kinematic wave capacity counted twice, about −2 % once a conduit reaches capacity | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md) |
| 29 | `snow.c` | plowed snow scaled by area fractions only | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 30 | `treatmnt.c`, `qualrout.c` 137 | concentration treatment reapplied each step | [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md), [S490](../sources/S490-swmm5-lean-findings-document.md) |
| 31 | `inlet.c` | on-sag inlet under dynamic wave captures water that is not there | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md) |
| 32 | `link.c` | rising Type 3 pump curve gives a negative dq/dh; −220.034 % → −0.106 % on an OWA deck | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md) |
| 33 | `lidproc.c` | swale outflow not tied to storage change | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 34 | `gwater.c` | hotstart loses groundwater inflow | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 35 | `xsect.c` | custom ellipse area (USEPA #144) | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 36 | `infil.c` | CN inter-event time (USEPA #206) | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 37 | `dynwave.c` | Type 1 pump on a junction with no full volume is never limited | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S474](../sources/S474-swmm5-xsect-lean-wider-corpus.md) |
| 38 | `dwflow.c`, `flowrout.c` | starting conduit volume booked differently from the solver, so the first step creates water | [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S474](../sources/S474-swmm5-xsect-lean-wider-corpus.md) |
| 39 | `dynwave.c` | junction drained only by outlets freezes and loses its inflow (Caleb Buahin's NUM-09) | [S471](../sources/S471-swmm5-xsect-lean-readme-2026-12-14.md), [S473](../sources/S473-swmm5-xsect-lean-patch-series.md) |
| 40 | not given | water a conduit books at its outfall end moves with the outfall stage with no booked flow | [S471](../sources/S471-swmm5-xsect-lean-readme-2026-12-14.md), [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md) |

**Overlaps with other pages.**
- Finding 9 is the defect already on [Green-Ampt Newton test order](green-ampt-newton-test-order.md), from a separate Claude run [S67](../sources/S67-note-green-ampt-newton-test-order.md); S448 adds storage seepage, which S67 had not tested [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Finding 10 and R1 are two views of one sampling scheme: S448 reproduces R1's midpoint-sum formula with its whole-loop model [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Finding 1 in OpenSWMM 6: all 41 of its tables pass the low-end slope test [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md), but the 17 December check calls it "Carried", the same code in `XSectLookup.hpp` 85-90 [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md). Both hold: the code is there, and the tables rebuilt on 27 November no longer trigger it [S491](../sources/S491-swmm6-lean-findings-document.md), [S489](../sources/S489-note-pile-card-choices-round-two.md).
- Findings 25, 26 and 27 carry the descriptions R1, R2 and R3 had [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md), [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md).

**Later findings.** By 14 December 2026 the list had 40 findings, kept in the repository's findings document [S471](../sources/S471-swmm5-xsect-lean-readme-2026-12-14.md). The titles above for 23 to 40 come from the patch series and the OpenSWMM 6 check, not from that document. Its 9 December text, findings 1 to 36, is now partly read [S490](../sources/S490-swmm5-lean-findings-document.md).

**Upstream.** On 14 December, 39 of the 40 were in every branch of the USEPA repository; only 35 (#144) was fixed, on unreleased branches [S471](../sources/S471-swmm5-xsect-lean-readme-2026-12-14.md). On 17 December four issues were filed, #249 (a washoff regression on `bug_fixes`), #250 (37), #251 (6, pump caps) and #252 (38), and 39 was added as a comment on #235 [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md). Patches for 22 findings, IO-34, #140 and #242 make a fixed 5.2.4, also built for Windows [S478](../sources/S478-swmm5-xsect-lean-windows-build.md).

**Fixed in OpenSWMM 6 (23 December 2026).** Between 14 and 17 December the OpenSWMM project changed `swmm6_rel` for 22 of these findings: 2, 3, 6, 8, 10, 11, 12, 14 to 20, 22, 23, 24 and 27 to 31 [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). Most of the changes are in its bundled legacy engine too [S486](../sources/S486-note-openswmm-engine-lean-fixes.md). They come after commit 5ba6b2f, where the 17 December check called most findings carried [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md). The messages are the project's own; nothing was rerun here.
- 21 of the 28 messages say the change departs from EPA SWMM 5.2.4, so the two engines now differ on decks that meet these conditions [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- For 9 the project corrected a metric storage bottom area, not the Newton test order [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- The search found no message naming 1, 4, 5, 7, 13, 21, 25, 26 or 32 to 40 [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
- The changes are unreleased; the Python tag py-v6.0.0a4.dev5 holds them [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).

See [The SWMM findings register](findings-register.md), [Formal proofs for SWMM](formal-proofs-for-swmm.md), [Swmm5Plus Lean](../entities/swmm5plus-lean.md) for the SWMM5+ list.
