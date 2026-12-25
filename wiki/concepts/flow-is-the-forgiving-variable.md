---
title: "Flow is the forgiving variable: fit scores on SWMM runs"
type: concept
updated: 2026-12-08
sources: [S431]
tags: [verification, goodness-of-fit, nse, kge, model-comparison]
reviewed: 2026-12-25
---
A Nash-Sutcliffe (NSE) or Kling-Gupta (KGE) score on conduit flow can pass a SWMM run that is wrong in depth, velocity and flooding. [Quiet Failure (app)](../entities/quiet-failure.md) measured this on its bench and on five OWA networks [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**The scores.** NSE = 1 - Σ(test - ref)² / Σ(ref - mean ref)². KGE = 1 - √((r - 1)² + (α - 1)² + (β - 1)²), with r the correlation, α the ratio of standard deviations and β the ratio of means (Gupta et al., 2009). Every element was scored at every reporting period against a reference run of the same file. Elements under a floor of 1 L/s of flow or 0.001 ft of depth were skipped [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**What passes on flow** [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md)
- Manning's n raised 25 % on the bench: flow NSE 0.931 or better in 17 of 17 conduits, median 0.963. Median link depth NSE 0.465, node depth 0.454, link velocity -0.699. Manhole B1-MH01 floods 8.81 h instead of 2.82.
- Kinematic wave against dynamic wave on the bench: flow NSE 0.956 or better everywhere. Two manholes flood 6.48 and 5.41 h instead of about a minute.
- On user4, roughness × 1.25 keeps median flow NSE at 1.000 while velocity falls to 0.815. OpenSWMM 6 finite volume keeps flow at 1.000 while node depth falls to 0.272.
- The source's verdict: "A modeller who checks flow alone, by either statistic, will pass every one of these runs."

**The controls.** A rerun of the same file and a copy with one comment changed score 1.000 on all four variables on all six networks. The gaps above are the runs, not the instrument [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Where KGE helps.** KGE splits a miss into correlation, spread and bias. With the `[INFLOWS]` section missing, conduit INT_B3 keeps r at 0.982 while β falls to 0.446: right shape, half the water. NSE puts the same run at -9.56 and KGE at 0.443 [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). KGE is gentler than NSE on a large bias at an element with little variation, so its worst element is usually a different one and scores higher [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Where the error goes.** In the source's words, the roughness error "is in depth ... and in flooding" [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**What follows for a check.** Score depth at nodes and velocity in links as well as flow, count flooded nodes and hours, and run a null control first. The app's QA report tab gives its overall agreement only when three separate tests pass, on peak flows, on the largest depth difference at the same reporting time, and on flooding, "because matching peaks can hide a node that is metres apart at the same instant" [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md).

**Not in the sources.** A likely reason flow forgives: the flow in a conduit is held to what arrives from upstream, so a change of roughness or solver moves the stage more than the discharge. The 0.9 threshold here is the app's choice for agreement between two runs. It is not the calibration threshold that [Calibration, validation and uncertainty](calibration-validation-uncertainty.md) reports (NSE 0.7), which compares a model with measured data.

See also [Continuity is not validation](continuity-is-not-validation.md), [Closed balance, wrong answer: SWMM cases](closed-balance-wrong-answer-swmm.md), [How far each routing method gets you](routing-methods-how-far-each-gets-you.md), [Comparing models: what the comparison assumes](comparing-models-assumptions.md).
