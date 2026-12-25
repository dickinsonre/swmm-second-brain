---
title: "epanet23-lean (the EPANET 2.3 hydraulic core in Lean 4)"
type: entity
updated: 2026-12-19
sources: [S463]
tags: [lean, formal-proofs, epanet, findings, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/epanet23-lean proves properties of the hydraulic core of [EPANET](epanet.md) 2.3 (OpenWaterAnalytics/EPANET, tag v2.3) in Lean 4: 170 theorems and lemmas in 22 stages, 14 December 2026 [S463](../sources/S463-epanet23-lean-readme.md). The README calls it the first of Bob's Lean projects for the drinking-water engine and says Claude did the work at his direction; no person has checked the Lean against the C line by line [S463](../sources/S463-epanet23-lean-readme.md).

**What it proves.** Among the stages: the friction factor is smooth through the laminar-turbulent transition; flows are unique whenever every link's head loss strictly increases, which custom pump curves satisfy and stock power-function pumps do not; tank mixing conserves mass; the GGA matrix is positive definite when every junction reaches a tank or reservoir [S463](../sources/S463-epanet23-lean-readme.md).

**Findings, checked against every 2.3 release, the dev branch and the epanet-js code review (issue #942)** [S463](../sources/S463-epanet23-lean-readme.md)

| # | Finding | Status |
|---|---|---|
| F1 | Pump low-flow branch lacks the `/ n` the pipe branch has; "a consistency defect, not a practical one" | new; still in dev |
| F2 | Leakage convergence passes at negative pressure | fixed by [Lew Rossman](lew-rossman.md) in v2.3.3; found independently |
| F3 | PCV curve extrapolation aims at (1, 1), not (100, 100) | fixed in dev, unreleased |
| F4 | Tank "empty" snap tests `V − q` | fixed in dev, unreleased |
| F5 | No rule is evaluated at the start time | new; still in dev; may be by design |
| F6 | Rule comparisons have the `<`/`<=` and `>`/`>=` tolerances swapped, since the 2014 first commit | new; still in dev |
| F7 | A tank volume curve whose volume falls is accepted | fixed in dev (PR #941), unreleased |

F6 in one line: at a demand of exactly 10 L/s (0.353 cfs; conversion ours), `< 10` and `> 10` both fire while `<= 10` and `>= 10` do not [S463](../sources/S463-epanet23-lean-readme.md). The README proves a repair and notes Lean caught a gap in its first draft [S463](../sources/S463-epanet23-lean-readme.md). F1, F5 and F6 have not been raised with the EPANET maintainers [S463](../sources/S463-epanet23-lean-readme.md).

See [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md), [The SWMM findings register](../concepts/findings-register.md).
