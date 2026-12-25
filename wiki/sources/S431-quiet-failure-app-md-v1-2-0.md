---
title: "S431: Quiet Failure, app .md (v1.2.0)"
type: source
raw: raw/apps/quiet-failure-v1.2.0.md
kind: app-md
author: Robert Dickinson
published: 2026-12-03
ingested: 2026-12-08
tags: [apps, verification, continuity, goodness-of-fit, kinematic-wave, swmm6, extran, bellinge]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app Quiet Failure, version 1.2.0. The front matter dates it 3 December 2026; its sections run to the evening of 6 December. It replaces [S399](S399-quiet-failure-app-md-v1-1-0.md) (v1.1.0) as the current source for the app. The app now has a Netlify address, https://quiet-failure.netlify.app/. Raw file: [raw/apps/quiet-failure-v1.2.0.md](../../raw/apps/quiet-failure-v1.2.0.md).

**How it was written.** The app ships this file. Its AI-use section says, in Bob's voice, that Claude wrote the model generator, the variants, the harness, the figures, the page and the first draft of the essay, and that "EPA SWMM 5.2.4 produced every `.rpt` and `.out` file". For 1.2.0 Claude also ran and scored the analytical channels, Greenville, Bellinge, six training decks and the Session 80 pair on EPA SWMM 5.2.4, swmm5-kw, OpenSWMM 6.0.0-alpha.4 and EXTRAN 4.4H, and wrote the analytical solution. The one-sentence verdicts in the "Worst element per run" table were written by Claude by rule (AI-written passage, not checked against the code). Five copies of 1.2.0 were supplied on 8 December 2026; this is the last build, and it holds every claim the four earlier copies make. Human review: "No person has reviewed this app's Doc tab, its figures or this file."

**Claims worth keeping** (copied from the file)
- The v1.1.0 bench is unchanged: continuity -0.052 % correct, -0.062, -0.027, -0.062, -0.057 for the four quiet faults, 0.897 % for the loud control; three runs byte-identical at 2,420,387 bytes.
- Fit statistics on the bench, against the correct model, over 2,880 reporting periods: the roughness fault (n × 1.25) scores conduit flow NSE 0.931 or better in 17 of 17 conduits, median 0.9630, while node depth NSE falls to -7.03 and B1-MH01 floods 8.81 h against 2.82 h.
- Kinematic wave on the bench: flow NSE 0.956 or better everywhere; B1-MH02 and B1-MH03 flood 6.48 and 5.41 h against 0.02 and 0.01 h.
- KGE separates bias from shape: on conduit INT_B3 the missing-inflow fault gives beta 0.446 with r 0.982 (NSE -9.56, KGE 0.443).
- Four variables, median NSE: on the bench, roughness × 1.25 gives link flow 0.963, link depth 0.465, node depth 0.454, link velocity -0.699. On user4, roughness gives flow 1.000 and velocity 0.815; OpenSWMM 6 FV gives flow 1.000 and node depth 0.272. Null controls read 1.000 on all four variables on all six networks. "A modeller who checks flow alone, by either statistic, will pass every one of these runs."
- The five OWA user models (swmm-nrtestsuite commit e609fdbb): null controls byte-identical on all five. Roughness × 1.25 floods user1 at 16 nodes against 13. Routing step × 4 on user4 gives continuity -468.072 %.
- Stock EPA 5.2.4 refuses kinematic wave on user2, user4 and user5 (ERROR 133). swmm5-kw v1.2 (074276c) runs them; with conduits reversed, user2 has a 15.415 % continuity error, and user5 has 63 split junctions and 7 of 28,798 loop steps unconverged (max residual 0.0205 cfs).
- OpenSWMM 6.0.0-alpha.4 (swmm6_rel 57ca597) dynamic wave scores 0.99 or better on every element and all four variables on the bench, user1, user2 and user4. Finite volume reports zero depth at headwater manholes and lets heads rise above the rim (user1 node 05yD77: 76.1 ft under FV, 16.3 ft under EPA).
- Solver tradeoffs, against EPA 5.2.4 dynamic wave on six networks: kinematic wave removes none of steady flow's flooding error on four of the six. On user3, EPA floods 36 nodes, steady flow 88, kinematic wave 81, OpenSWMM 6 dynamic wave 34 and finite volume 48.
- Run time: kinematic wave 3.56 s against EPA dynamic wave 1.25 s on user2, and 21.25 s against 8.69 s on user5. Finite volume ran 5 to 159 times longer than EPA dynamic wave.
- A second reference: EXTRAN 4.4H, built with gfortran 13.3 from WCH_2004_SWMM44H, agrees with EPA 5.2.4 on 8 of 11 OWA EXTRAN examples (median link-flow NSE 0.985 to 0.999). The two part on pumps: example 6, 6 of 11 links; example 10, 3 of 6, median 0.477.
- EXTRAN 4.4H rerun on Example 1 reproduces the 1988 manual's maximum depths within 0.15 ft at ten junctions and maximum flows within 5 % at eight of nine conduits. Conduit 8060: 67.6 cfs (4.4H), 44.2 (manual, a doubtful OCR reading), 43.7 (EPA 5.2.4).
- Analytical channel, 6 km, 5 m wide, n 0.03, slope 0.001, 10 m³/s, 60 reaches. Uniform flow, normal depth 1.8293 m: every engine within 0.2 mm, except FV at 19 mm. M1 backwater with 3.0 m held downstream: EPA and OpenSWMM 6 dynamic wave within 0.4 mm, diffusion wave 14.7 mm, FV 21 mm. Kinematic wave and steady flow are 1.097 m low at the downstream end and miss at 30 of 60 stations, with continuity -0.591 % and 0.000 % and no warnings.
- Greenville SI (172 nodes, 235 links): the EPA dynamic wave reference loses 5.71 %, so it is flagged. OpenSWMM 6 refuses the file (ERROR 119: link 1307, a vertical ellipse, has a zero second dimension). Diffusion wave matches 95.9 % of links, kinematic wave 43.3 %, steady flow 22.7 %.
- Bellinge, storm of 31 August 2015: EPA dynamic wave, 99 s, +0.584 % continuity, 20 flooded nodes. Kinematic wave and steady flow are refused, because two pumps leave one wet well. OpenSWMM 6 FV: 2,130 s, 29 flooded nodes.
- Bellinge gauges: best fit G71F68Y, NSE 0.83, peak 0.27 m low; worst G80F13P, peak 2.00 m below the gauge. Pump G71F68Yp1 moves 4,010 m³ in the model against 2,572 m³ measured. EPA DW, diffusion and OpenSWMM 6 DW are within 0.11 NSE and 4 mm of peak of each other on all seven instruments. "The choice among dynamic solvers is not what limits the answer; the model is."
- Session 80, an InfoWorks ICM export: it runs with +0.133 % continuity and no error, receives 0.257 in of rain against 1.283 in, and peaks at 30.25 cfs against 172.10. GAGE1's interval was written as 1 minute against a 5-minute series; EPA SWMM 5.2.4 says so once, as WARNING 09. With 00:05 the export gives 1.283 in, 172.11 cfs, +0.056 %.
- The QA report tab writes a report in the format of Rossman's 2006 EPA QA report (EPA/600/R-06/097) for any two runs, with three separate tests. Before a check was added, stock kinematic wave on EXTRAN example 7 (ERROR 133, no paired times) produced "Water depths agree". The .out reader matched swmm-toolkit 0.17.0, and the rerun kit reproduced 288 of 288 new-case numbers.

**Inconsistencies in the file.** user4 is called "the 209-conduit network" while every table scores 204 links. user5 roughness × 1.25 scores 185 of 257 links at 0.9 or better in one table, and "73 of 258 links fall below 0.9" in another (Q137).

**Feeds:** [Quiet Failure (app)](../entities/quiet-failure.md), [Flow is the forgiving variable: fit scores on SWMM runs](../concepts/flow-is-the-forgiving-variable.md), [How far each routing method gets you](../concepts/routing-methods-how-far-each-gets-you.md), [Closed balance, wrong answer: SWMM cases](../concepts/closed-balance-wrong-answer-swmm.md), [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [swmm5-kw](../entities/swmm5-kw.md), [OpenSWMM 6 solvers, measured](../concepts/openswmm6-solvers-measured.md), [The EXTRAN manual test models](../concepts/extran-manual-test-models.md), [Bellinge (app)](../entities/bellinge-app.md), [Comparing models: what the comparison assumes](../concepts/comparing-models-assumptions.md), [Overview](../overview.md), [Open questions](../open-questions.md) (Q137 to Q139).
