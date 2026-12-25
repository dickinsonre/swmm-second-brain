---
title: "Mesh Bridge (app)"
type: entity
updated: 2026-12-10
sources: [S441]
tags: [apps, swmm6, 2d-surface, meshing, file-formats, verification]
reviewed: 2026-12-25
---
Bob's app Mesh Bridge converts meshes from other 2D models into OpenSWMM 6 2D input: ten formats in the browser, forty more through a Python script built on pyramids-mesh. Version 1.1.0, 18 November 2026 [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md).

**What was checked** [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md)
- Its readers agree with pyramids-mesh 0.6.1 on 20 of 20 files. Its exports ran 12 of 12 times in the openswmm 6.0.0a4.dev1 wheel, largest continuity error 3.8e-13.
- The USACE Muncie mesh: 19,407 faces of 3 to 8 sides became 42,409 triangles over 1,098.16 acres, and the rain the engine counted equalled the page's area times the depth.
- An outside review of 1.0.0 named seven faults; all seven were reproduced, fixed and turned into a regression test.

**What it found about the engine** [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md)
- With US flow units the engine multiplies the mesh by 0.3048 unless a `;; UNITS: SI (m)` comment line is present.
- Faults the engine does not report: a duplicated seam left 546 ft³ on the surface where a welded mesh left 34 ft³; a cell listed twice took a third more rain. No warning either time.

**What it does not show.** No converted mesh has been compared with the flood its source model computed [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md).

See [Gaussian Splat Mesh (app)](gaussian-splat-mesh.md), [Meshing Field Guide (app)](meshing-field-guide.md), [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md).
