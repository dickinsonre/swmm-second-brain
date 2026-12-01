---
title: Dynamic wave routing
type: concept
updated: 2026-12-01
sources: [S17, S20, S08, S60]
tags: [hydraulics, swmm5, routing]
reviewed: 12/1/2026
changed_after_review: "2026-12-01 (split): the stability devices, the measurements and the other schemes moved word for word to three new pages. New here: the paragraph pointing to them. The Compared with ICM line now follows Settled. Everything else is as Bob read it."
---
Dynamic wave routing solves the full one-dimensional St. Venant equations: continuity and momentum in the conduits and a volume balance at the nodes [S17](../sources/S17-li-routing-options.md). It is the only SWMM5 routing method that handles backwater, entrance and exit losses, flow reversal, pressurized flow, loops and multiple downstream diversions [S17](../sources/S17-li-routing-options.md).

Three more pages: [Dynamic wave stability: devices, defaults and planned fixes](dynamic-wave-stability-devices.md); [Dynamic wave in SWMM 5.2.4, measured](dynamic-wave-measured.md); and [Other schemes inside SWMM 5's dynamic wave](dynamic-wave-other-schemes.md).

**How SWMM 5 does it**
- Each conduit is one computational element. Head is computed at the nodes and flow in the link; a 400 ft conduit has two points where anything is computed [S20](../sources/S20-li-edition-54-two-solvers.md).
- The lineage is EXTRAN: a node-link formulation [S20](../sources/S20-li-edition-54-two-solvers.md). See [EXTRAN](../entities/extran.md).
- Every time step is iterated. Bob's oldest posts on the subject (2013) are on successive under-relaxation inside each dynamic wave step [S08](../sources/S08-swmm5org-topic-inside-swmm5.md).
- It needs time steps of about thirty seconds or less, and SWMM can cut the user's maximum step to stay stable [S17](../sources/S17-li-routing-options.md).

**The solution procedure, from the engine's author** [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md)
1. Start from the flows and heads of the last time step.
2. Solve the link equation for a new flow in every conduit.
3. Blend new and old flow with a relaxation factor of 0.5.
4. Compute a new head at every node from the new flows.
5. Blend new and old head with the same factor.
6. Stop when every head has moved less than the tolerance (default 0.005 ft) or after the maximum number of trials (default 8); otherwise repeat from step 2.

The method is implicit in time (backward Euler, solved by Picard iteration); earlier SWMM versions used an explicit Modified Euler method [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). Flows and heads are updated one conduit and one node at a time, with no spatial coupling, so the Courant condition still applies, though less strictly [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). A 2,000 ft conduit split into 10 sections of 200 ft has a stable step near 25 s; run at a fixed 120 s it goes completely unstable, and with 120 s as the cap of a variable step it is stable [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**Settled**
- Q12, implicit or explicit: both words have a basis. The time integration is implicit backward Euler, as [S20](../sources/S20-li-edition-54-two-solvers.md) says, but it is solved element by element without spatial coupling, so it keeps the time-step limit of an explicit scheme [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md). The predecessors of SWMM 5 were explicit [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).

**Compared with ICM.** See [SWMM 5 versus ICM InfoWorks](swmm5-versus-icm-infoworks.md).

**Added 15 November 2026, second ingest of the day.** What pumps, orifices and weirs contribute to a node under dynamic wave (surface area, flow derivative, relaxation) is on [Pumps and pump curves](pumps-and-pump-curves.md), [Orifices](orifices.md) and [Weirs and outlets](weirs-and-outlets.md), and the initial and boundary conditions are on [SWMM 5 network objects, boundary and initial conditions](swmm5-network-objects.md), all from Chapters 2 and 6 of the EPA manual [S60](../sources/S60-epa-swmm5-reference-manual-vol2-hydraulics.md).
