---
title: "S400: Fluid DNA Flow, app .md (v2.0.1)"
type: source
raw: raw/apps/fluid-dna-flow-v2.0.1.md
kind: app-md
author: Robert Dickinson
published: 2026-11-21
ingested: 2026-12-01
tags: [apps, cfd, lattice-boltzmann, verification, replit, engine-chat]
drafted_by: Claude (Anthropic), with the app
reviewed: 12/1/2026
---
**What it is.** The technical summary of Bob's app Fluid DNA Flow, version 2.0.1 of 21 November 2026: a single-file 2D lattice-Boltzmann wind tunnel that measures drag, lift and shedding frequency on an obstacle. It rebuilds his Replit app FluidDnaFlow (React, Express, Drizzle). Artifact: https://claude.ai/artifact/AGKtLdRtUMBBSWGk4yr4um; Netlify: "deploy URL not recorded"; repository: none. Raw file: [raw/apps/fluid-dna-flow-v2.0.1.md](../../raw/apps/fluid-dna-flow-v2.0.1.md).

**How it was written.** The app ships this file. Its AI-use section says the edition was built with Claude (Opus 5.5) in November 2026 under Bob's direction. Claude read the Replit source, ran its engine in Node to find the seven defects in the register, and wrote the new engine, the page, the Ask tab's tools and tests, the GIF encoder, the Doc essay, the .docx and this file. Bob wrote the original Replit app and asked for the rebuild. "The checks are mechanical, not the AI's judgment." No person has checked the essay's history against the original papers or run the Verify buttons in a browser other than the build machine's headless Chromium. The method credits (Frisch, Hasslacher and Pomeau 1986 to Ladd 1994) are AI-written and not checked against the papers.

**What it computes** (copied from the file)
- D2Q9 lattice, BGK collision by default or two-relaxation-time (TRT) with the product (tau+ - 1/2)(tau- - 1/2) = 3/16; optional Smagorinsky subgrid model, Cs = 0.10. Runs in a Web Worker. Engine version 2.0.0, MIT license.
- The user sets the Reynolds number; the app sets nu = U L / Re, with L the body's reference length in cells.
- Force by momentum exchange: the sum over fluid-to-solid links of 2 f_i c_i (Ladd 1994), averaged over two consecutive steps. Cd = 2 Fx / (rho U^2 L).
- Strouhal number from the peak of a Hann-windowed Fourier transform of the lift coefficient over the last 40 L/U, searched from 0.04 to 0.45. The side-wall acoustic tone and two harmonics are skipped.
- A run stops when density at sampled nodes leaves 0.2 to 5. Stability verdict: Mach = U sqrt(3) above 0.45 "mach"; tau below 0.505 "tau-low"; tau below 0.53 or Mach above 0.3 "marginal".
- Inputs: Re 10 to 1000 (typed 5 to 2000); lattice speed U 0.02 to 0.30, default 0.08; grids 200 x 80, 320 x 128 and 480 x 192 cells. Shapes: cylinder, square, flat plate, NACA 0012, round-nose bridge pier, tandem cylinders, a helix, or cells painted by the user.
- US customary output by dynamic similarity for water or air at 60 F: V = Re nu / L, f = St V / L, drag per foot = Cd q L.

**Checks** (run on the shipped engine in Node 22.23 before release; the Verify tab reruns them)
- Poiseuille channel, 20 cells: TRT L2 relative error 1.8e-12 to 1.7e-11 at six values of tau from 0.600 to 2.000. BGK is exact only at tau 0.933 (2.7e-11) and otherwise errs by 1.1e-3 to 3.8e-2.
- Mass in a closed channel with a cylinder, 5,000 steps: relative change below 1e-13 with no-slip, slip and periodic walls.
- Null control: no obstacle gives 0 body links and a force of exactly 0. Two identical 2,000-step runs give bit-identical force series.
- Schafer-Turek 2D-1, Re 20, D 20 cells, TRT: Cd 5.679 at U 0.025, 5.766 at U 0.05, 6.164 at U 0.10, against a reference of 5.57 to 5.59. Extrapolated to zero Mach: 5.650.
- Schafer-Turek 2D-2, Re 100: at D 20 cells, U 0.06, TRT, Cd max 3.425, Cl max 1.125, St 0.3001. The reference is Cd max 3.22 to 3.24, Cl max 0.99 to 1.01, St 0.295 to 0.305. Two other runs give St 0.2988 and 0.2984.
- Against Williamson's Strouhal fit, with slip walls 8 D apart: 18.5 % high at Re 50 falling to 1.3 % at Re 180 for D = 10 cells; 15.7 % to 7.4 % for D = 16 cells.
- The Replit engine, run unchanged in Node: NaN at step 138 with its defaults and at steps 289, 172 and 121 with its three presets. Runs at Re 10 and Re 1000 gave identical results. At u = 0.1 it ran 600 steps cleanly, and its wall rule conserved mass to 1.6e-13 over 5,000 steps.
- Speed on one core, 320 x 128 grid: BGK 25 million cell updates per second (611 steps/s), TRT 19.
- The Ask tab's kernel passes an 88-check test suite that four deliberately broken copies each fail (AI-use section).

**Defect register: the Replit version** (each with the code as it was, in the raw file)
- LD-1: inflow speed far above the lattice speed of sound. The default `velocity: urlParams.velocity ?? 2.0` is Mach 3.46; NaN fell through the colour map with no message.
- LD-2: the Reynolds slider was not connected. The relaxation rate came from viscosity alone: `this.omega = 1.0 / (3.0 * this.viscosity + 0.5);`.
- LD-3: Compare mode compared a run with itself, because of LD-2.
- LD-4: the Time Step box was read nowhere.
- LD-5: the "drag coefficient" was an unsigned pressure difference five cells either side of the body, not a force; the shape labels (cylinder "Cd ~1.0-1.2") were values for Reynolds numbers in the tens of thousands.
- LD-6: shapes built from circles. The medium square was 188 solid cells around 65 sealed cells of fluid.
- LD-7: physical units were fixed SI scale factors, `{ length: 0.001, velocity: 0.01, pressure: 1000 }`, tied to no Reynolds number, fluid or body size.

**Limits it states.** Two dimensions: above about Re 190 a real cylinder wake has spanwise structure a 2D model cannot have. Re to about 1000, qualitative near and above that. Bodies are whole cells, so peak drag on the benchmark runs 6.0 % high and peak lift 12.5 % high at 20 cells per diameter. The lattice fluid is slightly compressible. "None is against a measured flume or river." Known defects: TRT unstable with the open boundaries below tau about 0.53, so BGK is the default; no curved-boundary correction; the 2D-2 peaks run high.

**Checked at ingest.** Our arithmetic: 2.0 x sqrt(3) = 3.46. Taking 3.23 and 1.00 as the band centres (ours), 3.425 is 6.0 % above and 1.125 is 12.5 % above. Extrapolating 5.679 and 5.766 linearly in U^2 to U = 0 gives 5.650. 611 steps/s on 40,960 cells is 25.0 million cell updates per second. The Williamson fit reproduces all thirteen percentages from the printed St values, except D = 16 at Re 60, which comes out 15.6 % against the printed 15.7 %, within the rounding of St. The side-wall tone, 2 x 128 x sqrt(3), comes out 443.4 steps against the printed 443.6. The check line that holds it ends in a leftover code fragment, `")[0]}; mutants caught: .`, with the count blank (Q130). What "a warning past 0.17" is measured in is open (Q131).

**Feeds:** [Fluid DNA Flow (app)](../entities/fluid-dna-flow.md), [Socratic Engine Chat (app)](../entities/socratic-engine-chat.md), [Closed balance, wrong answer: other models](../concepts/closed-balance-wrong-answer-other-models.md).
