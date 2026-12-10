---
name: Gaussian Splat Mesh
file: gaussian-splat-2d-mesh.html
version: 2.2.0
date: 2026-11-19
author: Robert Dickinson
links: {netlify: pending, artifact: see conversation, repo: none}
engines: none (no SWMM or EPANET engine runs in this app)
units: px on a 400 x 400 model domain; the loss and target are dimensionless [0,1]
ai_use: built with Claude (Anthropic); see AI use
---

# Gaussian Splat Mesh: 2D mesh density as differentiable Gaussians, optimized against terrain slope

In one sentence: A browser lab that treats 2D mesh density as a sum of differentiable Gaussians and optimizes it against terrain slope by gradient descent, cutting the loss 74.3% where the first build's broken loss managed 3.0%.

In one paragraph: Meshing has never had a loss function, so meshers optimize what they can measure, which is element geometry, not whether the mesh serves the physics. This app borrows the 2023 Gaussian splatting move from computer graphics: represent the mesh density field as a sum of anisotropic 2D Gaussians, six differentiable parameters each, and descend on L = mean((ΣGᵢ − t)²) against a smoothed terrain slope target. A quadtree then cuts the optimized field into triangles, small on steep ground, large on flats. Every number was measured before the interface was written: 67% to 82% loss reduction across three synthetic surfaces, 1.9 ms per optimizer step, and a 20-splat ridge run yielding 3,284 triangles. The main limit: the target is slope, not simulation error, and no SWMM engine runs here.

## What it does
Answers "what are we optimizing" for 2D meshing by making mesh density differentiable. The density field is a sum of anisotropic 2D Gaussians (position, two scales, rotation, weight). Gradient descent fits the summed field to a smoothed, normalized terrain-slope target; a quadtree then cuts the field into triangles, small where the field is strong. The user picks one of three synthetic surfaces, runs the optimizer live, and exports the mesh and the loss history as CSV.

## How it computes
- Target: slope magnitude by central differences on an 80 x 80 grid (RES = 5 px), 6 passes of a 3 x 3 box blur, normalized to [0,1].
- Splat: G(x,y) = w * exp(-0.5 * ((r_x/sx)^2 + (r_y/sy)^2)), r rotated by the splat angle.
- Loss: L = mean_k over 220 samples of (sum_i G_i(x_k) - t_k)^2. The sum is the point; see Checks.
- Descent: per-parameter finite differences (eps 0.5 px position and scale, 0.02 rad angle, 0.01 weight), learning rates 1200 / 800 / 40 / 16, clamped, step scaled by 1/(1 + 0.015 t).
- Densification every 30 iterations: split when weight > 0.5 and major axis > 30 px (children at +-0.6 sigma along the major axis, scales / 1.6, weight / 2); prune when weight < 0.03; cap 40 splats.
- Mesh: quadtree to depth 7, refine on the max of a 3 x 3 in-cell sample when it exceeds threshold * (0.35 * depth + 1), depths 0 and 1 always refine; each leaf = 2 triangles.

## Inputs and outputs
Reads nothing. Writes gaussian-splat-mesh-leaves.csv (x_px, y_px, size_px, density), gaussian-splat-mesh-loss.csv (iteration, mean_squared_loss), this .md, and a captioned WebM demo. No .inp is read or written.

## Checks
All mechanical, run in Node (measure.js) on 2026-11-19 with fixed seeds; the figures in the Doc tab are drawn from this run.
- Gaussian primitive: exact at the peak, at 1 sigma (w * e^-0.5), and under 90-degree rotation.
- v1 bug, controlled pair (valley, 12 splats, seed 42, 150 it, identical start): per-splat independent loss 3.0% reduction; collective loss 74.3% (0.2555 to 0.0658).
- Convergence with LR decay (random init, seed 7, 150 it): valley 81.7%, ridge 76.7%, bowl 67.4%.
- Densified ridge run (gradient init, seed 99, 180 it): 8 to 20 splats in 5 split events, none pruned; loss 0.0781 to 0.0211 (73.0%); mesh 3284 triangles, min cell 6.25 px.
- Quadtree refinement follows density: smallest cells on the splats, 100 px cells in empty corners.
- Null-effect control: a floor-weight splat parked at (-5000, -5000) contributes exactly 0 at every sample (max contribution 0.0); the loss with it present is bit-identical. Reported as identical, per the control.
- Determinism: the optimizer run twice from the same 12 splats (seed 42) is bit-identical in every parameter and loss after 30 steps.
- Timing: 1.9 ms per optimizer step at 24 splats, 220 samples; median of 5 repeated blocks, spread 3% (a per-call microbenchmark, not whole-run wall time; no speed ratio is claimed).
Human review: Bob directed the build and reviewed the behavior; no person has independently re-run the suite.
Complexity (SWMM App Complexity Meter, HydroCouple = 100, analyzer meter-core.js 1.7.0, baseline HC-2026-11-10-h): index 34.4; Size 32.9, Structure 52.2, Test evidence 0, SWMM vocabulary 0.

## Defect register
Found during the build, each gated by the suite afterward. All fixed.
- GSM-01: v1 loss fit each splat to the whole target alone, so the population could not specialize. Offending line: `const splatVal = evalSplatField(pt.x, pt.y, [s]);  // graded against pt.grad, per splat`. Fix: collective residual: L = mean((ΣᵢGᵢ − t)²), one shared residual per step. Evidence: controlled pair, seed 42: 3.0% vs 74.3% loss reduction in 150 iterations.
- GSM-02: fixed step size oscillated once the descent neared the valley floor. Offending line: `optimizeStep(s, samples, 1.0)  // same step scale every iteration`. Fix: decay: lrScale = 1.0 / (1 + 0.015 · t). Evidence: pre-fix trace climbed 0.0512 → 0.1104 between iterations 100 and 125; bowl surface read −8% at a bad stop.
- GSM-03: quadtree root test averaged five sparse points and missed every splat. Offending line: `const d = (fieldAt(cx,cy)+fieldAt(x,y)+fieldAt(x+s,y)+fieldAt(x,y+s)+fieldAt(x+s,y+s))/5;`. Fix: maximum over a 3×3 in-cell grid, with depths 0 and 1 always refined. Evidence: two-splat fixture went from 1 leaf to 394 leaves; smallest cells landed on the splats.

## What this does not show
- The target is terrain slope, a stand-in; optimizing against SWMM simulation error is enabled by the design but not demonstrated here. No engine runs; no .out was compared.
- Surfaces are three closed-form synthetics, not DEMs; no noise, no breaklines.
- The quadtree mesh has hanging nodes; it is not a conforming solver mesh.
- Finite-difference gradients, not analytic; 220 sample points grade the fit, so structure between samples goes ungraded.
- The LR schedule and thresholds were tuned on these three surfaces only.
- No parity contract: no engine is embedded, so there is no reference to match byte for byte.

## How to reproduce
measure.js (ships beside the source of this app in the build archive) regenerates every number above: node measure.js writes measured.json; build.js injects it here and into the Doc tab. Seeds: 42 (v1 vs v2), 7 (three surfaces), 99 (densified ridge run). The in-app RUN uses Math.random seeding, so live runs vary around these measured values.

## Credits and licenses
Concept: Kerbl, Kopanas, Leimkuhler, Drettakis, "3D Gaussian Splatting for Real-Time Radiance Field Rendering," SIGGRAPH 2023 (idea only; no code reused). App, essay, and figures: Robert Dickinson, swmm5.org. License: free to use with attribution.

## AI use
This app was built with Claude, Anthropic's AI model, in November 2026, under the direction of Robert Dickinson. He posed the question, chose to pursue the Gaussian splatting analogy, set the standards the build had to meet, and reviewed the results. Responsibility for the work is his.

What Claude did: wrote the optimizer, the densification rules, the quadtree extraction, and every line of this page; wrote and ran the Node verification suite before the interface existed; found and fixed the v1 per-splat loss bug that suite exposed; tuned the learning rates by sweep; generated the figures from the measured runs; and wrote this essay, the .docx, and the technical .md.

How the results were checked: the checks are mechanical, not the AI's judgment. Six tests ran in Node on fixed seeds, and every number in this document is read from that run's output, dated 2026-11-19. No person has independently re-derived the gradients or re-run the suite; the seeds and the measurement script ship with the app's .md so anyone can.

## Changes
2.2.0 (2026-11-19): skills-conformance pass; dark-mode-default verified token kit with a Dark/Light/Auto toggle and a one-source JS chart table; Corinne controls (null effect, determinism, median-of-5 timing) and this defect register; worked-example first paint; prediction prompt.
2.1.0 (2026-11-19): standalone Netlify edition; App/About/Doc tabs, welcome + 7-step tour, WebM recorder, CSV export, measured complexity box.
2.0 (2026-11-19): math verified in Node; collective loss replaces the v1 per-splat fit; LR decay; densification; quadtree extraction.
1.0 (2026-11-19): first React sketch; per-splat loss (the bug).
