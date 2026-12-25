---
title: "S440: How OpenSWMM Solves Finite Volume, app .md (v2.0.0)"
type: source
raw: raw/apps/openswmm-finite-volume-explained-v2.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-18
ingested: 2026-12-10
tags: [apps, swmm6, openswmm, finite-volume, numerics, verification]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app How OpenSWMM Solves Finite Volume, version 2.0.0 of 18 November 2026. The page ports the kernels of OpenSWMM 6's finite-volume link solver (develop branch, commit 8dd7387c) to JavaScript line for line and runs them on a reach against closed-form dam-break solutions. First built 11 August 2026 on commit df8df28d, which was later force-pushed away. Raw file: [raw/apps/openswmm-finite-volume-explained-v2.0.0.md](../../raw/apps/openswmm-finite-volume-explained-v2.0.0.md).

**How it was written.** The app ships this file (the copy embedded in the page, taken unchanged on 10 December 2026). Its AI-use section says Claude cloned and measured the branch, ported the kernels, wrote the reach driver, page, figures, harnesses and text, and for the rebuild diffed the two trees; Bob chose the subject and reviewed the findings and framing. "The engine has not been compiled or run here ... the quoted cost figures are the engine authors' reporting."

**Claims worth keeping** (copied from the file)
- The scheme: hydrostatic reconstruction (Audusse 2004), Davis signal speeds, HLL flux; semi-implicit Manning friction; a Preissmann slot folded into the area and width functions, slot width g·A_full/c² from FV_SLOT_CELERITY, capped at 0.05 of the maximum width.
- 31 of 31 Node checks pass. Still water over a bump: 2.220e-15 ft. Ritter dam break, relative L1 inside the fan at n = 800: 1.180% against the engine's own 3% gate (1.884 / 1.180 / 0.717% at n = 400 / 800 / 1,600). Stoker: 0.446%, shock 0.41 cells from theory. Mass over 491 substeps: 6.985e-16 relative.
- Pressurized celerity at FV_SLOT_CELERITY 100: 100.1 ft/s, against 6.16 ft/s half full.
- The November rebuild: algebraic junctions are now the only junction model, so the node time-step bound the August page taught no longer applies. The physics core is unchanged since August by git blob hash (FvKernels.hpp is 38d5e6d1 in both trees).
- One August number did not reproduce: FV_ORDER 1 against 2 on Ritter was 3.295 / 1.765%, now 3.308 / 2.111%; the old pair is retired.
- Documentation gaps upstream: Chapter 8 of the hydraulics reference still teaches the MIN_SURFAREA junction reservoir and lists the retired FV_NODE_CELL_COUPLING; the CHANGELOG says seventeen FV_* keys while the parser handles twenty-two.
- License as the file gives it: engine Apache-2.0 (develop, 8dd7387c). Complexity index 54.5.

**Feeds:** [How OpenSWMM Solves Finite Volume (app)](../entities/openswmm-fv-explained.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
