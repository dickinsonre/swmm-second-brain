---
title: "S480: Four behaviours of stock EPA SWMM 5.2.4 kinematic wave, F1 to F4, with causes (swmm5-kw docs/FINDINGS.md, 15 December 2026)"
type: source
raw: raw/notes/swmm5-kw-findings-2026-12-15.md
kind: repo-doc
author: Robert Dickinson
published: 2026-12-15
ingested: 2026-12-19
tags: [swmm5, kinematic-wave, continuity, findings]
drafted_by: Claude (Anthropic), per the repository's AI-use section
reviewed: 2026-12-25
---
**What it is.** `docs/FINDINGS.md` of SWMMBobSWMM6/swmm5-kw (15 December 2026): four behaviours of unmodified EPA SWMM 5.2.4 kinematic wave found while building the extension, with the causes found on 4 December and the F4 trace of 15 December. Raw file: [raw/notes/swmm5-kw-findings-2026-12-15.md](../../raw/notes/swmm5-kw-findings-2026-12-15.md).

**How it was written.** By Claude, per the repository's AI-use section ([S479](S479-swmm5-kw-readme-2026-12-15.md)). Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Sign: a negative routing continuity error means water made. F1 to F3 make water; F4 loses it.
- **F1.** Three 3 ft pipes, capacity 33.35 cfs: continuity 0.155% at 33.0 cfs, −10.180% at 37.5 cfs, −0.479% at 38 cfs. On a corpus model made into a tree, stock reports −10,069%. Cause: `kinwave_execute` solves with the whole inflow offered and only afterwards credits the conduit with full flow (`if ( qin > 1.0 ) qin = 1.0;`). STRICT_KW gives 0.000% from 20 to 46 cfs. F1 accounts for 18 of the 30 largest what-if errors.
- **F2.** glibc and musl builds agree for the first 241 of 360 report periods of `chain30.inp`, then differ by up to 1.9%; dynamic wave and steady flow are identical under both.
- **F3.** A flat 1,000 ft trapezoidal channel at 0.03 cfs: −11.01% in a day. Cause: on a conduit's first wet step the inlet area A(qin) holds more water than one step brings; `solveContinuity` returns −3 and the outflow is set to zero with the area left. "285.4 ft³ in one step, which is the whole −11.01%."
- **F4.** One 43.56 ft² storage unit draining by one 4 ft pipe: +25.04% at 50 cfs, +1.87% at 300 cfs. OWA user2 under stock KINWAVE as a tree: +19.45%. "Traced, 15 December 2026" by swmm5-transport-lean: the unit loses half the summed difference between the outflow its volume update used and the outflow its links took.
- Two smaller leaks: the root found only to 0.001 of full area, and a reported volume `0.5·(a1 + a2)` against the conserved `0.6·a2 + 0.4·a1`.
- The price of STRICT_KW: on a 20,000 ft pipe the outflow passes half the inflow at 230 minutes, against 145 under stock kinematic wave and 160 under dynamic wave.

**Feeds:** [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [swmm5-kw](../entities/swmm5-kw.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md).
