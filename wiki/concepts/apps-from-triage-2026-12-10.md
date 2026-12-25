---
title: "Apps summarized on 10 December 2026: from the app triage"
type: concept
updated: 2026-12-23
sources: [S435, S436, S437, S438, S439, S440, S441, S442, S443, S444, S486]
tags: [apps, swmm5, swmm6, icm, meshing, verification]
reviewed: 2026-12-25
---
Ten app summaries added on 10 December 2026, from Bob's sort of 520 apps built in chats that had no summary here. Seven are the apps' own technical summaries; three were written by Claude from the published page, with nothing rerun (Q143). All ten report mechanical checks only; none says a person has reviewed its numbers.

| App | Version | Date | What it shows | Source |
|---|---|---|---|---|
| [Weirs & Transects](../entities/weirs-and-transects.md) | 1.0.0 | 2026-11-21 | 26 weir and transect cases agree with EPA 5.2.4 within 5.00e-7 ft | [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md) |
| [Flow Calculator Guide](../entities/flow-calculator-guide.md) | 1.0.0 | 2026-11-21 | the ICM Design Flow Calculator presets read people with thousands constants: Harmon 1.198 instead of 3.245 at 5,000 people | [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md) |
| [SWMM5 Rain Cast](../entities/swmm5-rain-cast.md) | 1.0.0 | 2026-12-09 | EPA 5.2.4 in a Farcaster mini app; WebAssembly and native reports agree line for line on six storms | [S437](../sources/S437-swmm5-rain-cast-app-md-v1-0-0.md) |
| [SWMM5 QA/QC Explorer](../entities/swmm5-qaqc-explorer.md) | 1.0.0 | 2026-11-20 | 130 solver variables written to the .out; standard values bit-identical on 103 of 103 models | [S438](../sources/S438-swmm5-qaqc-explorer-app-md-v1-0-0.md) |
| [Gaussian Splat Mesh](../entities/gaussian-splat-mesh.md) | 2.2.0 | 2026-11-19 | mesh density as Gaussians; grading the sum cut the loss 74.3% where per-splat grading cut 3.0% | [S439](../sources/S439-gaussian-splat-mesh-app-md-v2-2-0.md) |
| [How OpenSWMM Solves Finite Volume](../entities/openswmm-fv-explained.md) | 2.0.0 | 2026-11-18 | OpenSWMM 6's FV kernels in the browser: Ritter 1.180%, Stoker 0.446% against the engine's 3% gate | [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md) |
| [Mesh Bridge](../entities/mesh-bridge.md) | 1.1.0 | 2026-11-18 | ten mesh formats into OpenSWMM 6 2D; 20 of 20 files agree with pyramids-mesh; 12 of 12 engine runs | [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md) |
| [Streets to SWMM](../entities/streets-to-swmm.md) | 0.9.4 | 2026-12-05 | storm drains laid under OpenStreetMap streets; Astana and Singapore run with continuity within 0.074% | [S442](../sources/S442-streets-to-swmm-summary.md) |
| [How SWMM6 Works](../entities/how-swmm6-works.md) | 2026-10-20 | 2026-10-20 | eleven-scene film of the OpenSWMM Engine; 89 of 89 cited lines re-read | [S443](../sources/S443-how-swmm6-works-summary.md) |
| [Master SWMM PDF](../entities/master-swmm-pdf.md) | 2026-10-25 | 2026-10-25 | 38 documents, each tied to its citation by a SHA-256 fingerprint | [S444](../sources/S444-master-swmm-pdf-summary.md) |

**Findings about engines and scripts that these summaries record.** Each rests on the app's own AI-drafted summary and has not been checked by a person.
- EPA SWMM 5.2.4: transect.c uses 1.49 where the engine elsewhere uses 1.486 [S435](../sources/S435-weirs-and-transects-app-md-v1-0-0.md).
- InfoWorks ICM Design Flow Calculator script: wrong preset units, a trace that loses people at split-and-rejoin, square boxes treated as circles [S436](../sources/S436-flow-calculator-guide-app-md-v1-0-0.md).
- OpenSWMM 6: a mesh's units depend on a comment line; duplicated seams and cells pass without a warning [S441](../sources/S441-mesh-bridge-app-md-v1-1-0.md); the finite-volume chapter and CHANGELOG lag the code [S440](../sources/S440-openswmm-fv-explained-app-md-v2-0-0.md).

**Sources that disagree.** S441 says the LICENSE file at develop 8dd7387 is MIT; S440 gives Apache-2.0 for the same commit. S441 is right for 8dd7387; `swmm6_rel` is Apache 2.0 [S486](../sources/S486-note-openswmm-engine-lean-fixes.md).
