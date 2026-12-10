---
name: Streets to SWMM
file: streets-to-swmm.html
version: 0.9.4
date: 2026-12-05
written: 2026-12-10
author: Robert Dickinson
links: {netlify: "https://streets-to-swmm5-swmm6.netlify.app (site name only; not read for this file)", artifact: "https://claude.ai/artifact/P6HVgZRkkUh73grUzXDCA9", repo: none}
engines:
  - {name: EPA SWMM, version: 5.2.4, source: "github.com/USEPA/Stormwater-Management-Model tag v5.2.4", build: "Emscripten 3.1.6", license: public domain}
units: SI (m, ha, mm, m3/s; LPS optional for the .inp)
ai_use: "This summary was written by Claude (Anthropic) from the published page. The page says Claude wrote all of the app's code and text on 5 December 2026 under Robert Dickinson's direction. See AI use."
written_from: "the published Claude artifact https://claude.ai/artifact/P6HVgZRkkUh73grUzXDCA9, version 1796487049-7a07 (index.html, 2,476,650 bytes, SHA-256 82d8036553adfc6df44e9ad6a7a6177779fcf65586963d246ea11fdcbb4c244b), its text and checks table read in headless Chromium on 2026-12-10. Nothing was run to write this file."
---

# Streets to SWMM: a storm-drain network laid under any city's streets and run on EPA SWMM 5.2.4

## In three points
- **What:** Pick a square window in a city. The page takes the OpenStreetMap street map, lays a pipe under every street, a manhole at every junction and a subcatchment around every manhole, puts outfalls on the nearest river, canal, lake or coast, sizes the pipes, writes a complete EPA SWMM5 input file and runs it on EPA SWMM 5.2.4 compiled to WebAssembly, in the browser. Units are SI.
- **So what:** On 5 December 2026 the two bundled cities ran clean: Astana 395 manholes, 395 pipes, 8 outfalls, continuity error -0.02% runoff and -0.031% routing; Singapore 368 / 368 / 4, -0.074% and -0.007%. Subcatchment polygons tile the window exactly (437.720 ha against 437.720 ha in Astana).
- **Now what:** Use it to teach, test engines and try ideas. The network is synthetic: it follows the real streets, but no generated pipe has been compared with a city's drainage records, and the storm depths are placeholders.

This summary was written after the fact from the published page. Its version is the page's own ("Streets to SWMM 0.9.4, generator 0.9.2, built 2026-12-05"). The page calls itself an early build: a Doc tab, a tour and a GIF recorder are still to come. Every number below is copied from the page. Nothing was run to write this file.

## What it does

The Cities tab lists the 61 city names that the map-poster site everycitymap.com showed on 5 December 2026, plus Astana, Tampa and Orlando. Astana and Singapore are stored in the file; the others are fetched from OpenStreetMap, 10 to 60 seconds each. Each window's centre is the app's own pick of a central district, made from memory and not checked on a map.

Real, from open data: street centrelines with names and classes; rivers, canals, lakes and coast; building footprints, parks, parking and land use; ground elevation from radar tiles (a surface model of about 30 m cells) or from an elevation file the user loads. Invented by rule: which streets carry a pipe and which way it flows; where the outfalls are and their water levels; the impervious fraction of each land cover; the ground under buildings when tiles are used; every invert and diameter; the storm (placeholder depths of roughly 10-year size).

## How it computes (as the page states it)

- Streets to a graph: lines cut at the window edge and joined at shared map nodes; nodes closer than 15 m merged; short dead ends dropped; a manhole every 120 m or so on long blocks; no pipe on bridges, tunnels or motorways.
- Ground from tiles: the 10th-percentile elevation of nearby cells not under a mapped building or on mapped water, then smoothed (harder where that step lowers the surface a lot).
- Ground from a file: a GeoTIFF or Esri ASCII grid, averaged onto 5 to 6 m cells; latitude/longitude, any UTM zone, USA Contiguous Albers, State Plane Florida East and West, Web Mercator, or a transverse Mercator or Albers projection the file defines, in metres or feet.
- Outfalls: a manhole within 150 m of a river, canal, coast or water body of 0.8 ha or more, at least 450 m apart; otherwise where a street leaves the window at low ground.
- Flow directions: shortest path to the nearest outfall, main streets slightly favoured and rising ground penalised, giving a tree; unused streets get two short pipes parting at a high-point manhole (a looped option lays a full pipe instead).
- Subcatchments: each manhole owns the part of the window nearer to it than to any other manhole, so they cannot overlap; land cover rastered on a 320-cell grid gives each one its impervious percentage.
- Sizes and inverts: rational-method flows, Manning diameters for a pipe just full, slopes no flatter than a 0.6 m/s self-cleansing rule, inverts by cover and incoming pipes; pipes never get smaller downstream.

## Checks (as stated on the page)

Run on 2026-12-05, each stored city generated with default settings, written to an .inp and run on the engine in the page:

| City | Manholes / pipes / outfalls | Window ha vs sum of subcatchment polygons | Random points inside two polygons | Engine return code | Continuity error %, runoff / routing | Manholes flooded |
|---|---|---|---|---|---|---|
| Astana | 395 / 395 / 8 | 437.720 vs 437.720 | 0 of 4,000 | 0 | -0.02 / -0.031 | 0 |
| Singapore | 368 / 368 / 4 | 165.760 vs 165.760 | 0 of 4,000 | 0 | -0.074 / -0.007 | 14 |

- The results reader is a JavaScript port of the Python reader in SWMMBobSWMM6/swmm-run-record-repo; on 2026-12-05 the two read the same .out file and agreed on 91 series (6,552 values, exactly).
- The elevation-file loader was checked on 10 test files written with GDAL (through rasterio), each a known tilted plane: the grid matched the plane within 0.9 cm at all 750 check points, its projection maths matched PROJ within 0.68 mm, and in a model built on one file 383 of 383 manhole rims matched the file.

## What this does not show

As the page lists it: where the real pipes are (no generated pipe has been compared with a drainage record of any of these cities); real ground levels unless loaded (in Astana the tiles put the ground at or below river level under two dozen of today's streets; in the Singapore core the towers had to be filtered out); real flood risk; water levels (outfalls run free by default); sub-metre position of a loaded file (NAD83 and WGS84 treated as the same datum; no State Plane zones outside Florida East and West; no Lambert projections). No real lidar file has been put through the loader. No person has yet read the generator or loader code line by line, compared a generated network with a real one, or checked the storm depths against local rainfall statistics.

## Credits and licenses

Map data © OpenStreetMap contributors, Open Database License 1.0 (exported models carry that credit in their title lines). Elevation: Terrain Tiles (Mapzen, hosted by AWS Open Data), built from SRTM and other public sets. GeoTIFF reading: geotiff.js 2.1.3, © 2015 EOX IT Services GmbH, MIT licence, with the decoders it bundles. Engine: EPA SWMM 5.2.4, public domain. Results reader: port of swmmrr from SWMMBobSWMM6/swmm-run-record-repo.

## AI use

The page says: the app was built with Claude, Anthropic's AI model, in a Claude session on 5 December 2026, under the direction of Robert (Bob) Dickinson, who asked whether a city map site could feed SWMM5, chose the cities, ran the map-data fetcher on his own computer when the build machine could not reach OpenStreetMap, and supplied the data files; responsibility for what is published is his. Claude proposed the method and wrote all of the code (fetcher, generator, elevation loader, results reader, page), compiled EPA SWMM 5.2.4 to WebAssembly, chose the default parameters and placeholder storm depths, and wrote the text. Checks so far are by machine only. This summary was written by Claude on 10 December 2026 from the published page.

## Changes

- 0.9.4 (2026-12-05): the version read (generator 0.9.2).
