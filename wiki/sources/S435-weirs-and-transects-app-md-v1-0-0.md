---
title: "S435: Weirs & Transects, app .md (v1.0.0)"
type: source
raw: raw/apps/weirs-and-transects-v1.0.0.md
kind: app-md
author: Robert Dickinson
published: 2026-11-21
ingested: 2026-12-10
tags: [apps, swmm5, weirs, transects, wasm, verification]
drafted_by: Claude (Anthropic), with the app
reviewed: 2026-12-25
---
**What it is.** The technical summary of Bob's app Weirs & Transects, version 1.0.0 of 21 November 2026. The app computes SWMM5 weir and transect hydraulics with JavaScript ported from EPA SWMM 5.2.4 and carries the engine itself, compiled to WebAssembly, to check them. It replaces the Replit app AIChatbotDeepseek. Artifact; Netlify address not yet given in the file. Raw file: [raw/apps/weirs-and-transects-v1.0.0.md](../../raw/apps/weirs-and-transects-v1.0.0.md).

**How it was written.** The app ships this file; it was taken unchanged from the artifact on 10 December 2026. Its AI-use section says Claude read the Replit source and found its defects, ported the 5.2.4 weir and transect code, compiled the engine to WebAssembly, and wrote the page, tests, essay and this file; Bob supplied the source and reviews and set the requirements. "Checks are mechanical ... no person has yet reviewed the essay history or run the BYOK providers."

**Claims worth keeping** (copied from the file)
- Five weir types (TRANSVERSE, SIDEFLOW, V-NOTCH, TRAPEZOIDAL, ROADWAY) and HEC-2 style transects, with the equations of link.c and roadway.c and the 51-row geometry tables of transect.c. ROADWAY uses HDS-5 coefficients when road width > 0 and the surface is PAVED or GRAVEL; it has no surcharge orifice and no Villemonte correction.
- transect.c builds its R table with 1.49, where the rest of the engine uses PHI = 1.486, so "irregular channels carry 0.27% less than the subsection sum" (AI-written passage, not checked against the code).
- 14 weir cases against a native EPA SWMM 5.2.4 build: largest head difference 4.67e-7 ft. 12 transect cases (normal depth against the engine's link depth): 5.00e-7 ft. WebAssembly against native: 5.00e-7 ft over all 26 cases; engine version 52004.
- Null control on a bare junction (MIN_SURFAREA 12.566 ft², 1 s step, TRANSVERSE weir, 27 runs): the ratio dt (dQ/dh) / A settled in 16 of 16 runs at 7.8 or below and was unstable in 9 of 9 at 10.5 or above (worst continuity -247.667%); 8.79 failed, 9.10 settled.
- Meander: CREEK-B full flow 4,365.27 cfs with Lfactor 1.2 against 4,290.88 cfs with 1.0.
- Dual drainage, DITCH-A with a 20 ft TRANSVERSE weir, 2 h DYNWAVE: at 300 cfs the ditch carried 208.94 cfs and the weir 91.06 cfs, against a steady split of 159.43 and 140.57. The page calls the steady split an estimate.
- Seven defects of the Replit original are fixed (D1 to D7), among them six-field weirs dropped on import, a last transect duplicated, an export that turned SIDE weirs into ERROR 205, and a wetted area 10.5% high on the example.
- Complexity index 58.8 (HydroCouple = 100). Human review of the numbers: none yet.
- Not shown: whole-network unsteady behavior, SI models, weir coefficient curves and settings below 1.0 (ported, not engine-checked), and the stability limit beyond one TRANSVERSE weir at 1 s.

**Feeds:** [Weirs & Transects (app)](../entities/weirs-and-transects.md), [Weirs and outlets](../concepts/weirs-and-outlets.md), [Shape curves, transects and storage curves](../concepts/shape-curves-transects-storage-curves.md), [WebAssembly builds against native builds](../concepts/wasm-against-native-builds.md), [Apps summarized on 10 December 2026](../concepts/apps-from-triage-2026-12-10.md).
