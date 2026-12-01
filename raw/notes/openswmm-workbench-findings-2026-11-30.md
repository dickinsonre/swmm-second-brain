# Caleb Buahin's OpenSWMM workbench runs its Bellinge example at 30 times the 2012 rain, and has a startup bug

**Status:** working
**Date:** 2026-11-30

## The idea
Caleb Buahin's browser workbench for OpenSWMM (https://www.hydrocouple.org/openswmm/, from the site repository HydroCouple/hydrocouple.github.io, folder `openswmm/`, commit 3d00869 of 29 November 2026) looks and works like a desktop GIS: a layer tree, an inspector, a run bar, and five bundled examples that run offline. Bob liked the look and asked for an opinion. A run of the Bellinge example and a read of its report turned up four things, and building on the page turned up a fifth. Bob passed them to Caleb (he said so on 1 December 2026).

1. **The Bellinge example rains 30 times the recorded storm.** Both rain gage lines in `examples/bellinge/BellingeSWMM_v021_nopervious.inp` end with a scale factor of 30:

```
rg5425  VOLUME  0:01  1  FILE "rg_bellinge_2012-06-28_30.dat" rg5425 MM * 30
rg5427  VOLUME  0:01  1  FILE "rg_bellinge_2012-06-28_30.dat" rg5427 MM * 30
```

The engine's report lists them under "Rainfall Scaling Factors ... Configured factors multiply rain gage input": rg5425 30, rg5427 30. Total precipitation on the subcatchments is 616.630 mm (24.28 in). The gage file records 19.400 mm at rg5425 and 23.601 mm at rg5427 from 03:00 to 09:00 on 29 June 2012, the hours the model runs; 616.630 / 30 = 20.554 mm (0.81 in). The 2D rainfall volume in the results strip, 22,313,705.42 m3 (18,090 acre-ft), over the mesh's 34.89 km2 (13.47 mi2) is 639.5 mm. The deepest class in the depth legend is 8.87+ m (29.1 ft). Neither the example's README nor its card on the welcome screen mentions the factor. It may be deliberate, to make the surface flood for the demonstration.

2. **A startup bug.** With "Show at startup" unchecked and a project kept in the browser, reloading the page throws `Cannot access 'attrQueued' before initialization`, and the page stays at "Opening example…". The startup opens a project while `app.mjs` is still being evaluated, before state declared further down the module exists:

```js
// app.mjs line 1613
if (welcomePref === "never") await openDefault();
// app.mjs lines 1773-1774
let attrToken = 0,
  attrQueued = false;
```

Reproduced in headless Chrome on the unpatched folder. Moving the startup decision to the end of `app.mjs` removes the error, and the workbench's own `tests/browser.mjs` still passes.

3. **Dark mode: deep water and dry ground look alike.** The deepest depth class is #0d366b, the last stop of the `blues` ramp in `depth-style.mjs`. In dark mode the dry mesh is shaded by bed elevation in dark navy; measured on a screenshot at (31, 60, 86), it has a contrast ratio of 1.05:1 against the deepest class. Light mode does not have the problem.

4. **Two gages, no natural neighbours.** The report says: "2D rainfall: inverse-distance fallback used for 27628 cells outside the gage hull or with degenerate weights." With two gages there is no triangle for natural-neighbour weights, so the fallback covers every cell.

5. **The workbench reads an EPA SWMM 5.2.4 output file.** Its results reader (OpenSWMM's `OutputReader`) read a `.out` written by EPA SWMM 5.2.4 for the workbench's own `examples/network.inp`. J1's maximum depth came out 0.5201 ft, matching the 5.2.4 report's 0.52; C1's peak flow came out 4.2955 cfs against the report's 4.38, because the `.out` holds 5-minute report steps and the report's maximum is taken at every routing step.

## Proof / from scratch
- The page was served from a clone of the site repository at 3d00869 and driven in headless Chrome (Playwright, no GPU, two CPU cores). The Bellinge run, 6 hours of model time on 27,628 cells, took about 5 minutes (312 s, polled every 5 s); the report gives 83,306 internal steps, average 0.2593 s.
- Rain depths: the gage file summed over 03:00 to 08:59 on 29 June 2012. Mesh area: the cells of `BellingeSWMM_v021_nopervious.2dm`, 34,892,436 m2. Conversions to US units are ours.
- Colors: pixels sampled from screenshots; contrast by the WCAG relative-luminance formula.
- How this note was made: Claude (Anthropic's AI model) ran the page, read the report and the code, and wrote this note on 30 November and 1 December 2026, at Bob's direction. Bob has not yet read this file.

## Links
- [wasm-vs-native-swmm524-380-nodes-2026-11-30.md](./wasm-vs-native-swmm524-380-nodes-2026-11-30.md): a finding from the same session, on a 5.2.4 browser build
- The page: https://www.hydrocouple.org/openswmm/
- The site repository: https://github.com/HydroCouple/hydrocouple.github.io (folder `openswmm/`, commit 3d00869)
