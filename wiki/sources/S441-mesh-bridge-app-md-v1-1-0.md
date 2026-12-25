---
title: "S441: Mesh Bridge, app .md (v1.1.0)"
type: source
raw: raw/apps/mesh-bridge-v1.1.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-18
ingested: 2026-12-10
tags: [apps, swmm6, 2d-surface, meshing, file-formats, verification]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app Mesh Bridge, version 1.1.0 of 18 November 2026. It turns meshes from ten 2D-model formats (SMS 2DM, TELEMAC Selafin, ADCIRC, SCHISM, Gmsh, PLY, OBJ, OFF, SU2, SRH-2D) into the [2D_VERTICES], [2D_TRIANGLES] and [2D_QUADS] sections of OpenSWMM 6; a Python script does the same for forty more formats through pyramids-mesh. Raw file: [raw/apps/mesh-bridge-v1.1.0.md](../../raw/apps/mesh-bridge-v1.1.0.md).

**How it was written.** The app ships this file (the copy embedded in the page, taken unchanged on 10 December 2026). Its AI-use section says Claude read the pyramids repositories and the OpenSWMM source, wrote the readers, conversion, checks, script, tests, page and text, and for 1.1.0 reproduced and fixed seven faults from an outside review Bob supplied. "Bob had not reviewed the code, the numbers or the essay when this was written."

**Claims worth keeping** (copied from the file)
- Readers and conversion against pyramids-mesh 0.6.1: 20 of 20 files identical (14 of 19 before the winding rule was added). Engine runs on openswmm 6.0.0a4.dev1 (CPU): 12 of 12 finished, largest continuity error 3.8e-13.
- Muncie (the USACE HEC-RAS example in SRH-2D form): 21,520 nodes and 19,407 faces of 3 to 8 sides became 42,409 triangles over 1,098.16 acres; 2 in/hr for 1 h gave rainfall of 7,972,669 ft³, equal to the page's area times 2 in; 17.89 s wall clock.
- The engine's unit rule (SurfaceRouter2D.cpp): with US FLOW_UNITS the mesh is multiplied by 0.3048 unless a `;; UNITS: SI (m)` comment line is present.
- The quad edge rule: with the wrong rule continuity error was 5.3e-3 (street) and 1.8e-3 (Muncie); with edge e joining vertices e+1 and e+2 it is 6.2e-15 and 2.8e-13.
- Silent faults the engine does not report: a 130-cell mesh with a 9-node duplicated seam left 546 ft³ on the surface against 34 ft³ when welded, of 1,071 ft³ of rain; three triangles with the third listed twice took 3,333 ft³ of rain instead of 2,500 ft³. No engine warning in either case.
- Outside review of 1.0.0 (author not named; links carry a chatgpt.com referral tag): seven faults, all reproduced on 1.0.0 and fixed in 1.1.0 (0 of 7 caught on 1.0.0, 7 of 7 on 1.1.0).
- Observations not followed up: `examples/2d_complete_example.inp` from develop 8dd7387 stopped in the wheel with ERROR 141; the engine's `n_triangles` returned the total cell count on a mixed mesh.
- License as the file gives it: openswmm.engine at develop 8dd7387 has an MIT LICENSE file, while the engine documentation and the wheel's metadata say Apache 2.0.
- Not shown: no converted mesh has been compared with the flood its source model computed.

**Feeds:** [Mesh Bridge (app)](../entities/mesh-bridge.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
