---
title: "Lean findings in EPA SWMM 5.2.4"
type: concept
updated: 2026-12-12
sources: [S425, S426, S445, S447, S448]
tags: [lean, formal-proofs, swmm5, findings, verification]
reviewed: no
---
One list of the defects that Bob's Lean work reports in EPA SWMM 5.2.4, by number. Findings 1 to 4 come from the cross-section work [S425](../sources/S425-swmm5-xsect-lean-readme.md), 5 to 22 from [SwmmDynwave](../entities/swmmdynwave-lean.md) [S448](../sources/S448-swmmdynwave-lean-readme.md), and R1 to R3 from the RTK work [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md). Every item rests on Lean proofs and engine runs made by Claude and described in AI-drafted READMEs. Only findings 1 to 3 have been rerun on the v5.2.4 tag for this wiki [S426](../sources/S426-note-formal-proofs-citations-checked.md). Status for the rest: as the source states it, not confirmed here.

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

**Overlaps with other pages.**
- Finding 9 is the defect already on [Green-Ampt Newton test order](green-ampt-newton-test-order.md), from a separate Claude run [S67](../sources/S67-note-green-ampt-newton-test-order.md); S448 adds storage seepage, which S67 had not tested [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Finding 10 and R1 are two views of one sampling scheme: S448 reproduces R1's midpoint-sum formula with its whole-loop model [S448](../sources/S448-swmmdynwave-lean-readme.md).
- Finding 1 is gone in OpenSWMM 6: all 41 of its tables pass the low-end slope test [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md).

**Later findings.** The SwmmDynwave README names findings 23 to 31 in its review-test section without describing them [S448](../sources/S448-swmmdynwave-lean-readme.md). They are in the queued findings document. Q144.

See [The SWMM findings register](findings-register.md), [Formal proofs for SWMM](formal-proofs-for-swmm.md), [Swmm5Plus Lean](../entities/swmm5plus-lean.md) for the SWMM5+ list.
