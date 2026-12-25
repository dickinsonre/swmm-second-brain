---
title: "S463: epanet23-lean, the EPANET 2.3 hydraulic core in Lean 4 (README, commit f6088ef)"
type: source
raw: raw/notes/epanet23-lean-readme-2026-12-14.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-14
ingested: 2026-12-19
tags: [lean, formal-proofs, epanet, findings, verification]
drafted_by: Claude (Anthropic), per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/epanet23-lean at commit f6088ef (14 December 2026). Lean 4 proofs about the hydraulic core of EPANET 2.3 (OpenWaterAnalytics/EPANET, tag `v2.3`), "the first one for the drinking-water engine" in the SWMM-in-Lean set. Raw file: [raw/notes/epanet23-lean-readme-2026-12-14.md](../../raw/notes/epanet23-lean-readme-2026-12-14.md).

**How it was written.** Its AI-use section: built with Claude in December 2026 at Bob's direction; he chose the target. Claude chose the theorems, read the source, wrote the Lean, the numeric cross-check, the C harnesses and the test networks, checked every finding against the 2.3.x release tags, the dev branch and the epanet-js code review, and wrote the text. "No person has yet checked those correspondences line by line. F1, F5 and F6 have not been raised with the EPANET maintainers." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- 23 files, 170 theorems and lemmas, about 3,050 lines; core Lean; GitHub Actions rebuild every stage.
- 22 stages, among them: the Dunlop cubic meets Hagen-Poiseuille at Re 2000 and Swamee-Jain at Re 4000 in value and slope; flows are unique whenever every link's head loss strictly increases; custom pump curves meet that hypothesis and stock power-function pumps do not; tank mixing conserves mass; first-order decay never raises a concentration; the GGA matrix is positive definite when every junction reaches a tank or reservoir through open links.
- Checked against every 2.3 release tag (v2.3 to v2.3.5, Feb 2026), the `dev` branch (57d8bd8, 26 Oct 2026) and the 109-item epanet-js Claude code review in issue #942.

| # | Finding | Upstream status, as the file gives it |
|---|---|---|
| F1 | Pump low-flow branch (`hydcoeffs.c` 890-898) drops the `/ n` that pipes and emitters use: a step and a non-monotone window. On Net1 the step is 3.3e-16 ft at default RQtol. "A consistency defect, not a practical one." | still in dev; new |
| F2 | Leakage convergence passes at negative pressure (NaN) | fixed by Lew Rossman, d345541, 10 Sep 2025, released in v2.3.3; Lean found it independently |
| F3 | PCV curve extrapolation aims at (1, 1), not (100, 100) | fixed in dev, unreleased; review SIM-13 |
| F4 | Tank "empty" snap tests `V − q` | fixed in dev, unreleased; review SIM-01 |
| F5 | No rule is evaluated at the start time; `SYSTEM TIME = 0` never fires | still in dev; new; "may be by design" |
| F6 | Rule comparisons: the `<`/`<=` and `>`/`>=` tolerances are swapped (`rules.c` checkvalue), unchanged since the 2014 first commit | still in dev; new |
| F7 | A tank volume curve whose volume falls is accepted | fixed in dev by Nathan Suttie's PR #941, unreleased; issue #883 |

- F6, compiled v2.3.5 and dev, junction demand exactly 10 L/s (0.353 cfs; conversion ours): `< 10` and `> 10` both fire while `<= 10` and `>= 10` do not. The repair is proved in stage 16; "Lean caught a gap in the first draft of this repair". The seven networks in the EPANET repository have no rules.
- F3 compiled in SI: a curve ending at (80 %, 50 %), 60 L/s; v2.3.5 gives 0.581, 0.472 and 0.184 m of valve head loss at 90 %, 99.9 % and 100 % open (1.91, 1.55, 0.60 ft; conversions ours); dev gives 0.326, 0.184 and 0.184 m. The 2.57 ratio is (100/62.4)² (our check: 2.568).

**Limits it states.** `log`, `pow` and `sqrt` are abstract; rationals, not doubles; uniqueness covers strictly increasing links only, not valves, check valves or tank and rule dynamics; the factorization, quality source types, energy, parser, toolkit API and output file are not modelled.

**Feeds:** [epanet23-lean](../entities/epanet23-lean.md), [EPANET](../entities/epanet.md), [Lew Rossman](../entities/lew-rossman.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md), [The SWMM findings register](../concepts/findings-register.md).
