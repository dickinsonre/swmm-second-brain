---
title: "Dynamic wave in SWMM 5.2.4, measured"
type: concept
updated: 2026-12-01
sources: [S18, S75, S77, S80, S79, S212, S308]
tags: [hydraulics, swmm5, routing]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split): made from Dynamic wave routing, text moved word for word. New: the opening sentence. The 17 November paragraph keeps its Residual Walk half and lost its opening, Two apps test the iteration; its closing sentence, Both summaries Claude wrote from the pages (Q108), became Claude wrote its summary from the page (Q108). The 18 November paragraph keeps its GRAVITY sentence and lost its opening sentence. Everything else is as Bob read it."
---
SWMM 5.2.4's dynamic wave as the apps and a poster measured it: the inertial terms, the relaxation factor, control sections, restarts, the trials and gravity. Part of [Dynamic wave routing](dynamic-wave-routing.md).

**The equation has four terms.** Bob's 2007 poster with Khalid Khan and Jim Smullen plotted flow against them as dq1 to dq4 and compared SWMM 4 with SWMM 5; per the AI reading of the poster, SWMM 5 checks negative as well as positive flows, where SWMM 4 checked only positive ones [S18](../sources/S18-li-invalid-hydraulic-solutions-poster.md).

**Added 15 November 2026.** Four app summaries now measure parts of this page. (1) Lineage: SWMM 5.2.4's inertial terms `dq3` and `dq4` at `dwflow.c:213-240` are XROUTE's, from SWMM 4.4H [S75](../sources/S75-st-venant-rosetta-stone-app-md.md); see [EXTRAN's three solvers: XROUTE, YROUTE, ZROUTE](extran-solvers-xroute-yroute-zroute.md) and [The crown cap at mid-pipe](crown-cap-at-mid-pipe.md). (2) The under-relaxation factor: `dynwave.c` fixes it at 0.5; with it made settable, one test network gives 0 ft³ of flooding at 0.5, 87 ft³ at 0.1 and 40,424 ft³ at 1.5, and results agree from 0.3 to 0.9 [S77](../sources/S77-under-load-app-md.md). (3) Control sections: on a steady channel SWMM 5 carries normal depth, 1.6232 ft, at a slope break where a reference profile has critical depth, 2.3160 ft, and misses a choke at a contraction by up to 1.8964 ft [S80](../sources/S80-control-section-lab-summary.md); see [Control Section Lab (app)](../entities/control-section-lab.md). (4) Restarts: a run restarted from its own hot start does not reproduce itself [S79](../sources/S79-teacher-forced-swmm-summary.md); see [Hot start: what a restart loses](hot-start-restart-state.md). None of the four has been reviewed by a person, and (3) and (4) rest on summaries written from the app pages (Q52).

**Added 17 November 2026.** [SWMM5 Residual Walk (app)](../entities/swmm5-residual-walk.md) traces the trials of 5.2.4 (OMEGA = 0.5 at dynwave.c line 61) and finds a chain whose last link at a free outfall is 0.073 ft long ending at -11,199 % continuity with no error [S212](../sources/S212-swmm5-residual-walk-summary.md). Claude wrote its summary from the page (Q108).

**Added 18 November 2026.** In SWMM5 GRAVITY appears in both the friction term (roughFactor = GRAVITY * SQR(roughness/PHI)) and the slope term, so changing GRAVITY from 32.2 to 12.2 alone left the depth at mile one at 2.38 ft at base flow [S308](../sources/S308-thaw-on-the-thoth-summary.md).
