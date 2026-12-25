---
title: "swmm5-transport (FLOW_ROUTING TRANSPORT in SWMM 5.2.4)"
type: entity
updated: 2026-12-24
sources: [S457, S458, S494]
tags: [swmm5, swmm4, transport, kinematic-wave, routing, engines, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5-transport is EPA SWMM 5.2.4 with a fourth routing method, `FLOW_ROUTING TRANSPORT`: the SWMM4 Transport block's conduit solution, with SWMM5's storage, regulators, pumps, controls, quality, LID, RDII and groundwater around it [S457](../sources/S457-swmm5-transport-readme.md). Version 0.1, 15 December 2026, built on [swmm5-kw](swmm5-kw.md) v1.3 [S457](../sources/S457-swmm5-transport-readme.md). The README says Claude wrote `tranrout.c` and its hooks and no person has reviewed the C line by line [S457](../sources/S457-swmm5-transport-readme.md).

**What it puts back.** SWMM5's kinematic wave kept Transport's continuity equation but dropped three things [S457](../sources/S457-swmm5-transport-readme.md):
- a full flow corrected each step by the slope of the total head;
- a conduit that runs to its maximum normal flow and then surcharges;
- surcharged water held at the upstream manhole until the pipe can take it.

**Results, as the README gives them** [S457](../sources/S457-swmm5-transport-readme.md)
- Against SWMM 4.4H Transport on eleven networks: NSE 1.0000 on every printed hydrograph, peaks within 0.28 %, volumes within 0.24 %. Stock KINWAVE on the same files: NSE 0.9087, peaks off by up to 11 %, 13 % of the volume lost on the surcharge case.
- With Transport off, 160 of 160 runs match swmm5-kw v1.3 byte for byte.
- 3,218 corpus DYNWAVE models forced to TRANSPORT. It finishes the same 1,782 the KW/SF extension finishes.
- Of the 1,009 models that finished in all three methods, TRANSPORT kept continuity within 1 % in 770, against 699 for KINWAVE and 618 for DYNWAVE. TRANSPORT flooded in 75, KINWAVE in 394.

**Where the continuity error comes from.** [swmm5-transport-lean](swmm5-transport-lean.md) checked 3,756,781 conduit steps against Lean and found the run's error is the water made or lost by Transport's no-root rules in 52 of 57 runs, rules SWMM 4.4H has too [S458](../sources/S458-swmm5-transport-lean-readme.md).

**Limits it states.** No water level: normal-flow depth stands in where SWMM5 needs a depth. No backwards or pressure flow. Nothing floods, because a surcharged junction keeps its water without limit. "Never where backwater or pressure decides the answer" [S457](../sources/S457-swmm5-transport-readme.md).

See [Kinematic wave and steady flow routing](../concepts/kinematic-wave-and-steady-flow.md), [SWMM 4 Twin Engines (app)](swmm4-twin-engines.md).

**Added 24 December 2026: the base is now swmm5-kw v1.3.1.** The new version changes one opt-in option, ENVELOPE. Under TRANSPORT, 0 of 146 `.out` files differ between the old engine and the new, so the results above stand [S494](../sources/S494-swmm5-transport-readme-2026-12-24.md). The corpus runs were not repeated [S494](../sources/S494-swmm5-transport-readme-2026-12-24.md). The WebAssembly file is `dc4f5523`; it matches a native musl build in 292 of 292 runs [S494](../sources/S494-swmm5-transport-readme-2026-12-24.md).
