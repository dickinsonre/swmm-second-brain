---
title: "Gaussian Splat Mesh (app)"
type: entity
updated: 2026-12-10
sources: [S439]
tags: [apps, 2d-surface, meshing, optimization]
reviewed: 2026-12-25
---
Bob's app Gaussian Splat Mesh asks what a 2D mesher should optimize. It writes mesh density as a sum of anisotropic 2D Gaussians, borrowed from 3D Gaussian splatting (Kerbl and others, SIGGRAPH 2023, idea only), fits the sum to a smoothed terrain-slope target by gradient descent, and cuts the result into triangles with a quadtree. Version 2.2.0, 19 November 2026. No SWMM engine runs [S439](../sources/S439-gaussian-splat-mesh-app-md-v2-2-0.md).

**What was measured** [S439](../sources/S439-gaussian-splat-mesh-app-md-v2-2-0.md)
- The first build graded each splat against the whole target alone and cut the loss 3.0% in 150 iterations; grading the sum of all splats cut it 74.3% from the same start (defect GSM-01).
- With learning-rate decay: 81.7% (valley), 76.7% (ridge), 67.4% (bowl).
- A densified ridge run grew from 8 to 20 splats and gave 3,284 triangles.

**What it does not show.** The target is slope, not simulation error; the surfaces are three synthetics; the quadtree mesh has hanging nodes and is not a conforming solver mesh [S439](../sources/S439-gaussian-splat-mesh-app-md-v2-2-0.md).

See [Mesh Bridge (app)](mesh-bridge.md), [Meshing Field Guide (app)](meshing-field-guide.md).
