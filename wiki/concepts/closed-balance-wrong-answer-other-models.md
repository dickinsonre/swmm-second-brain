---
title: "Closed balance, wrong answer: other models"
type: concept
updated: 2026-12-01
sources: [S65, S318, S380, S400]
tags: [verification, method, continuity]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split, after Bob's review that day): made from Continuity is not validation, text moved word for word. New: the opening sentence, and the last paragraph, headed Added 1 December 2026, from the S400 ingest (Fluid DNA Flow), which Bob has not read."
---
Cases outside SWMM: rainfall patterns, EPANET, a flood raster and a lattice-Boltzmann solver. Part of [Continuity is not validation](continuity-is-not-validation.md).

**The rainfall form of the same point.** All 339 patterns of the [World Rainfall Pattern Painter (app)](../entities/world-rainfall-pattern-painter.md) return their depth to within 1.776e-15 in, yet only 3 are benchmarked against published ordinates and 279 are graded Low confidence [S65](../sources/S65-world-rainfall-pattern-painter-app-md.md). See [Design storms and temporal patterns](design-storm-patterns.md).

**Added 18 November 2026.** In WNTR Toolkit, EPANET 2.2's tanks are off by 119%, 122% and 53% of their working volume while the run completes [S318](../sources/S318-wntr-toolkit-summary.md).

**Added 19 November 2026.** The [Flood Pipeline Audit Bench](../entities/flood-audit-bench.md) re-ran an open-source flood model on a clipped raster: 92.223 % of its stored volume ended in nodata voids, and the reported peak depth was 97.5 ft against 15.1 ft, while the paragraph summary says its continuity error stayed at zero [S380](../sources/S380-flood-audit-bench-app-md.md).

**Added 1 December 2026.** The Replit original of [Fluid DNA Flow (app)](../entities/fluid-dna-flow.md), a lattice-Boltzmann flow solver, conserved mass to 1.6e-13 over 5,000 steps with its wall rule. The same engine gave identical runs at Re 10 and Re 1000 (both NaN at step 138), because its Reynolds slider was not connected, and its drag coefficient was an unsigned pressure difference rather than a force [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md). The rebuild also holds mass to better than 1e-13, and is checked instead against an exact channel solution and the Schafer-Turek benchmark [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md). Setting the two facts side by side is ours.

