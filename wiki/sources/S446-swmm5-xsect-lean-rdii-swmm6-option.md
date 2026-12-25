---
title: "S446: the OpenSWMM 6 RDII_UH_METHOD patch, README"
type: source
raw: raw/notes/swmm5-xsect-lean-rdii-swmm6-option-readme-2026-12-08.md
kind: note
author: Robert Dickinson
published: 2026-12-08
ingested: 2026-12-12
tags: [lean, rdii, swmm6, openswmm, patch]
drafted_by: Claude (Anthropic), Fable 5.2
reviewed: 2026-12-25
---
**What it is.** The short README beside `rdii-uh-method-conserving.patch` in dickinsonre/swmm5-xsect-lean (`rdii/swmm6-option/`, main, 8 December 2026). Raw file: [raw/notes/swmm5-xsect-lean-rdii-swmm6-option-readme-2026-12-08.md](../../raw/notes/swmm5-xsect-lean-rdii-swmm6-option-readme-2026-12-08.md).

**How it was written.** Its AI-use section says Claude (Fable 5.2) wrote the patch and its unit tests at Bob's request, tests first; Bob chose OpenSWMM 6, and an option off by default, as the place for the fix.

**Claims worth keeping** (copied from the file)
- The patch is a diff against HydroCouple/openswmm.engine, branch swmm6_rel, commit 03becde (2026-12-07, 6.0.0-alpha.4).
- Status: "A patch file only. It has not been proposed to the OpenSWMM maintainers."
- License: the changed files are OpenSWMM Engine, Copyright 2026 HydroCouple Developers and Caleb Buahin, Apache-2.0; added lines offered under the same license; a redistributed build must keep LICENSE and NOTICE and mark changed files (Apache-2.0 §4).

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md).
