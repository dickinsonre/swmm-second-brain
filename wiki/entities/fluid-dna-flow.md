---
title: "Fluid DNA Flow (app)"
type: entity
updated: 2026-12-01
sources: [S400, S268]
tags: [apps, cfd, lattice-boltzmann, verification, replit]
reviewed: 12/1/2026
---
Bob's app Fluid DNA Flow is a 2D lattice-Boltzmann wind tunnel in one HTML file: flow past a cylinder, square, plate, airfoil, bridge pier, tandem pair, helix or painted cells, with drag, lift and shedding frequency measured every step. Version 2.0.1, 21 November 2026. It rebuilds his Replit app FluidDnaFlow. Artifact only; no Netlify address is recorded. Its one engine is its own lattice-Boltzmann code; it runs no SWMM engine [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md). Compare [Inside the Network (app)](inside-the-network-cfd.md), which runs a particle CFD solver that knows only walls, gravity and a friction rule beside EPA SWMM 5.2.4 [S268](../sources/S268-inside-the-network-cfd-app-md.md).

**What it measures** [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md)
- On the Schafer-Turek cylinder benchmark at Re 100, St 0.3001 against a reference band of 0.295 to 0.305.
- At 20 cells per diameter, peak drag runs 6.0 % high (Cd max 3.425 against 3.22 to 3.24) and peak lift 12.5 % high (Cl max 1.125 against 0.99 to 1.01). The file puts this down to bodies built of whole cells.
- Steady drag at Re 20 rises with lattice speed, Cd 5.679 to 6.164 for U 0.025 to 0.10, against 5.57 to 5.59; extrapolated to zero Mach it is 5.650.
- The channel-flow check is exact to round-off with the TRT collision (L2 error at most 1.7e-11). Mass holds to better than 1e-13 over 5,000 steps.
- Against Williamson's Strouhal fit, the error falls from 18.5 % at Re 50 to 1.3 % at Re 180 on a 10-cell cylinder.

**What was wrong in the Replit original.** Run unchanged in Node, its engine went to NaN at step 138 with its defaults and between steps 121 and 289 with each preset. The default inflow was Mach 3.46:

```
velocity: urlParams.velocity ?? 2.0,
```

The Reynolds slider changed nothing, because the relaxation rate read viscosity alone, so Re 10 and Re 1000 gave identical runs:

```
this.omega = 1.0 / (3.0 * this.viscosity + 0.5);
```

Its "drag coefficient" was an unsigned pressure difference, not a force. Its square was hollow, with 65 sealed cells of fluid inside 188 solid ones. Seven defects in all, LD-1 to LD-7, each quoted with its code [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md).

**The Ask tab** answers only from engine runs and, in Learn mode, asks the user to predict first. It uses the kernel of the [Socratic Engine Chat (app)](socratic-engine-chat.md) pattern, with an 88-check test suite [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md).

**What it does not show** [S400](../sources/S400-fluid-dna-flow-app-md-v2-0-1.md). Three-dimensional flow; Reynolds numbers above about 1000; curved walls; incompressible flow. "None is against a measured flume or river." No person has run the Verify tab in a browser other than the build machine's, or checked the essay's history against the papers.

**Open on this page.** A garbled check line with a blank mutant count (Q130), and whether the live warning "past 0.17" means Mach or lattice speed (Q131).

See [Closed balance, wrong answer: other models](../concepts/closed-balance-wrong-answer-other-models.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md), [Apps summarized on 18 November 2026: calculators, toys and apps that are not about water](../concepts/apps-from-pages-calculators-toys-and-not-water.md).
