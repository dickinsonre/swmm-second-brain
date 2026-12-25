---
title: "S439: Gaussian Splat Mesh, app .md (v2.2.0)"
type: source
raw: raw/apps/gaussian-splat-2d-mesh-v2.2.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-19
ingested: 2026-12-10
tags: [apps, 2d-surface, meshing, optimization]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app Gaussian Splat Mesh, version 2.2.0 of 19 November 2026. The app treats 2D mesh density as a sum of differentiable Gaussians and fits it to a terrain-slope target by gradient descent; a quadtree then cuts the field into triangles. No SWMM engine runs. Raw file: [raw/apps/gaussian-splat-2d-mesh-v2.2.0.md](../../raw/apps/gaussian-splat-2d-mesh-v2.2.0.md).

**How it was written.** The app ships this file (the copy embedded in the page, taken unchanged on 10 December 2026). Its AI-use section says Claude wrote the optimizer, densification, quadtree and page, wrote and ran the Node suite before the interface existed, and found the v1 loss bug; Bob posed the question, chose the Gaussian splatting analogy and reviewed the results. "No person has independently re-derived the gradients or re-run the suite."

**Claims worth keeping** (copied from the file)
- Loss: L = mean over 220 samples of (sum of all splats minus target)². GSM-01: v1 graded each splat against the whole target alone; on a controlled pair (valley, 12 splats, seed 42, 150 iterations) v1 cut the loss 3.0% and the collective loss 74.3% (0.2555 to 0.0658).
- With learning-rate decay (seed 7, 150 iterations): valley 81.7%, ridge 76.7%, bowl 67.4% loss reduction.
- Densified ridge run (seed 99, 180 iterations): 8 to 20 splats, loss 0.0781 to 0.0211 (73.0%), 3,284 triangles, smallest cell 6.25 px.
- Null-effect control: a parked splat contributes exactly 0 and the loss is bit-identical; two runs from one seed are bit-identical; 1.9 ms per optimizer step at 24 splats (median of 5, spread 3%; no speed ratio claimed).
- Concept from Kerbl, Kopanas, Leimkuhler and Drettakis, "3D Gaussian Splatting for Real-Time Radiance Field Rendering", SIGGRAPH 2023 (idea only).
- Not shown: the target is slope, not simulation error; three synthetic surfaces, no DEMs; the quadtree mesh has hanging nodes and is not a conforming solver mesh. Complexity index 34.4.

**Feeds:** [Gaussian Splat Mesh (app)](../entities/gaussian-splat-mesh.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
