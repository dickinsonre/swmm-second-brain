---
name: Mesh Bridge
file: mesh-bridge.html
version: 1.1.0
date: 2026-11-18
author: Robert Dickinson
links: {netlify: not yet deployed, artifact: private claude.ai artifact, repo: none}
engines:
  - {name: none inside the page, note: the page computes geometry only}
  - {name: OpenSWMM, version: 6.0.0a4.dev1, source: PyPI wheel openswmm, role: run beside the page to check its output, license: Apache-2.0 per the wheel's metadata and NOTICE}
  - {name: openswmm.engine source read for the rules, branch: develop, commit: 8dd7387, license: MIT per the LICENSE file at that commit; the current engine documentation states Apache 2.0}
libraries_checked_against:
  - {name: pyramids-core, version: 0.80.0, license: GPLv3}
  - {name: pyramids-mesh, version: 0.6.1, repo_commit: 4aecd1c, license: GPLv3}
units: US customary by default (ft, CFS, in/hr); metres with a ";; UNITS: SI (m)" header on request
ai_use: built with Claude (Anthropic); see AI use
---

# Mesh Bridge: meshes from other 2D solvers into SWMM6 2D input

Mesh Bridge turns meshes from TELEMAC, SMS, SRH-2D, ADCIRC and six other formats into SWMM6 2D input, and its output matched pyramids-mesh on 20 of 20 files and ran in the real engine with mass balance errors below 10^-12.

Every 2D solver keeps its mesh in a format of its own. The pyramids-mesh plugin reads fifty of them through one call. SWMM6 reads none of them: its 2D solver wants vertices, triangles and convex quadrilaterals in its own text sections. Mesh Bridge is the piece between. It reads ten formats in the browser, cuts every face down to cells the engine accepts, renumbers, converts units, and writes a file that runs. A Python script does the same with pyramids for the other forty. The page was checked against pyramids-mesh on 20 files and its exports were run 12 times through the engine. The main limit: no converted mesh has yet been compared with the flood its original solver computed.

## What it does
Reads an unstructured 2D mesh written by another model, converts it to the `[2D_VERTICES]`, `[2D_TRIANGLES]` and `[2D_QUADS]` sections of OpenSWMM 6, checks it against the engine's validation rules and against faults the engine does not report, estimates the explicit solver's time step from the geometry, and writes a complete runnable .inp, sections to paste, or a sibling mesh file. A Python script, `pyramids_to_swmm6.py`, does the same conversion with pyramids-mesh for formats a browser cannot open.

## How it computes
1. Driver pick, from content before suffix: `MESH2D` (2dm), `SRHGEOM` (srh2d), `$MeshFormat` (gmsh), `ply`, `OFF`, `NDIME=` (su2), first record length 80 (selafin), `[2D_VERTICES]` (swmm6); then .gr3 (schism), .14 (adcirc), .obj.
2. Winding: clockwise faces reversed, the pyramids-mesh rule (`_validate.py fix_winding`): signed area local to the first vertex, degenerate when |2A| <= 8 eps span max(span, magnitude).
3. Cut: a face whose own edges cross is refused. 3 sides kept. 4 sides, convex: split on the shorter diagonal (0-2 unless 1-3 is strictly shorter), or kept with `quads=keep`. 4 sides not convex, or 5+ sides: ear clipping, first valid ear in vertex order, no new vertices; if no ear is found the face is refused (no fan fallback). Zero-area pieces dropped. Areas are summed about the face's first vertex.
4. Compact: unused nodes dropped, vertices renumbered from 0 in source order.
5. Units: x, y, z multiplied by src/out (m = 1, ft = 0.3048, US survey ft = 1200/3937). z = (z_src * (-1 if flip) + offset) * scale.
6. Manning's n per cell: file value if present, else material table, else default.
7. Engine unit rule (`SurfaceRouter2D.cpp`): with US FLOW_UNITS the engine multiplies the mesh by 0.3048 unless a comment line `;; UNITS: SI (m)` is present. The page writes feet with no header, or metres with the header.
8. Local edge e of a cell joins vertices e+1 and e+2 (`MeshBuilder.cpp edgeVertices` for triangles; read back from the engine's edge normals for quads).
9. Time step estimate: dt = alpha L / (sqrt(g h) + |u|), one depth and one speed for every cell, L = sqrt(2A / sum(xi/dn)) over interior edges, dn = max(|dc . n|, 0.3 |dc|); cells with no interior edge use 2A/xi_max (`InertialEdges.cpp cell_lchar`, `InertialKernels.hpp cellCflDt`). Tier = min(K-1, floor(log2(dt/dt0))) when dt/dt0 >= 2 (`ExplicitInertialSolver.cpp`). g = 9.80665 m/s2.

## Inputs and outputs
Reads in the browser: SMS 2DM, TELEMAC Selafin (bed from a BOTTOM or FOND variable), ADCIRC fort.14, SCHISM hgrid.gr3, Gmsh .msh 2.2 and 4.1 ASCII, PLY ASCII, OBJ, OFF, SU2 2D, SRH-2D .srhgeom (+ .srhmat, .srhhydro), and SWMM6 files with [2D_*] sections. Optional: a SWMM .inp with [COORDINATES] for coupling.
Writes: `[2D_OPTIONS]` (MAX_TIMESTEP, CFL_NUMBER, LTS_TIERS, COUPLING_AREA AUTO, REPORT_2D, OUTPUT_FILE only; depth thresholds left at engine defaults), `[2D_VERTICES]` (X Y Z, 4 decimals by default, 3 to 8 selectable), `[2D_TRIANGLES]` (V1 V2 V3 MANNINGS_N), `[2D_QUADS]`, `[2D_VERTEX_NODE_MAP]` (VERTEX NODE), `[2D_BOUNDARY_CONDITIONS]` (CELL EDGE TYPE PARAM_1 * GROUP). Sibling mesh file extension: .swmm2d. CSV: checks, per-cell table, driver catalogue.
With no 1D model the complete export adds J1 at the lowest interior vertex (invert 6 ft below ground), C1 (1.5 ft circular, 300 ft), OUT1, and gage RG1 with one intensity value held for one hour.

## Checks
All run on 2026-11-18; data in the Verify tab.
- Readers and conversion vs pyramids-mesh 0.6.1: 20 of 20 files identical (nodes, elevations, faces; then vertices and cells in order). Files: pyramids-mesh test fixtures (2dm, slf, ply, fort.14 Shinnecock, hgrid.gr3, four Gmsh, OBJ, OFF, SU2, Muncie .srhgeom twice) and the four samples. First run: 14 of 19 before the winding rule was added.
- Engine runs (openswmm 6.0.0a4.dev1, CPU): 12 of 12 opened and finished; largest |continuity error| 3.8e-13.
- Muncie (USACE HEC-RAS example, SRH-2D form): 21,520 nodes, 19,407 faces (4 / 16,408 / 2,427 / 533 / 34 / 1 with 3 to 8 sides) to 42,409 triangles, 1,098.16 acres. 2 in/hr for 1 hr: rainfall_in 7,972,669 ft3 (page area x 2 in = 7,972,669 ft3), max depth 5.67 ft, 17.89 s wall. Quads kept: 26,001 cells, 11.04 s, final storage differs 0.009 %.
- Units: street mesh in feet (no header) vs metres (header), CFS project: engine vertex sums 651022.320 / 997415.328 / 12444.905 vs 651022.320 / 997415.328 / 12444.905 m.
- Silent fault: 130-cell mesh with a 9-node duplicated seam: 546 ft3 left on surface vs 34 ft3 welded, of 1,071 ft3 rain; boundary edges 51 vs 35; no engine warning.
- Engine messages provoked: Indices counted from 1 instead of 0 -> "Triangle 1 has out-of-range vertex index"; A triangle that repeats a vertex (0 1 1) -> "Triangle 2 has duplicate vertex indices"; Three vertices on one line -> "Triangle 0 has zero or negative area"; Manning's n of zero -> "Triangle 0 has non-positive Manning's n"; A quad whose corners cross (0 2 1 3) -> "Quad 0 (vertices 0 2 1 3) is not a convex quadrilateral"; [2D_QUADS] written before [2D_TRIANGLES] -> "ParseError: Input file parse error (no further message)"; A real SMS 2DM named in [2D_MESH_FILE] -> "BadParamError: Invalid parameter value (no further message)".
- Quad edge rule: with the wrong rule continuity error was 5.3e-3 (street) and 1.8e-3 (Muncie); with edge e = vertices e+1, e+2 it is 6.2e-15 and 2.8e-13.
- Outside review of 1.0.0 (supplied by Bob, author not named in the file, 82/100, seven faults): reproductions in `tests/review/repro.js` caught 0 of 7 on 1.0.0 and 7 of 7 on 1.1.0. 1) A cell listed twice passes every check: Checks S8 (cell listed twice) and S9 (two cells on the same side of a shared edge). Flags now: S8, S9. 2) An empty conversion reports zero errors and exports NaN: Check E0 (the mesh has cells) and E7 (finite numbers). The skeleton writer refuses: "No cells survived the conversion, so there is nothing to build a project around." Export is blocked. 3) Welding loses a node that a node string names: The weld mapping is carried into srcToOut. Welded node maps to 1; boundary rows 1 of 1. 4) Cell area depends on how far the mesh is from the origin: Shoelace sum taken about the cell's first vertex, in topology and in ear clipping (page and script). Same triangle: 0.005000000009. 5) A self-intersecting polygon is cut into triangles and passes: Faces whose edges cross are refused and counted (C6); the fan fallback is gone, and a face that cannot be cut is refused (C7). Same star: 0 triangles, flags E0, C6. 6) Four decimals collapse a small cell and the round trip still passes: Check W1 tests every cell at the decimals written; the round trip measures the area of the cells as written and reports ok = false here. Decimals are a setting (3 to 8), export is blocked while a cell collapses, and the agreement is labelled as a tolerance. 7) Lowest 10 percent of boundary edges opens all of them on a flat rim: The k lowest edges, k = share times count rounded up, ties broken by cell then edge number: 9 of 84. The page states that 75 tied edges stay closed.
- Duplicated cell on the engine: three triangles 2,500 ft3 of rain, the same with the third listed twice 3,333 ft3, no warning, boundary edges 7 to 4.
- Export gate: download is disabled while any of E0 to E7 or W1 fails, or units conflict (metric project with mesh in feet; US 1D model coupled to a mesh in metres); silent faults need an acknowledgement.
- Results read back: pyramids-core opened the engine .h5 (UGRID); max of Mesh2_face_max_depth 0.0806316 m vs engine API 0.0806316 m (street), 1.728741 vs 1.728741 m (Muncie). `to_dataset` wrote a GeoTIFF.
- The built page itself, driven in headless Chromium: Muncie dropped as three files (.srhgeom, .srhmat, .srhhydro) gave 42,409 triangles and 59 NORMAL_FLOW edges from node string 1; that export and two others (street sample, SCHISM hgrid.gr3) opened and ran in the engine, continuity error 3.8e-13 or smaller. These three runs are not in the 12 counted above. No console errors in dark, light or 375 px layouts.
- Time step: page estimate for Muncie at 1 ft, alpha 0.7: 0.18 s; engine's last step in the run: 0.17 s. Same order, not the same quantity.
- Complexity: Meter index not computed in this build; raw counts 20 source files, 3,055 lines.
- Human review: none yet.

## What this does not show
These checks show that the page and pyramids-mesh agree on 20 files, that the engine opens and conserves mass on what the page writes, and that its results come back through pyramids. They do not show that a converted mesh reproduces the flood the source model computed: no TELEMAC, HEC-RAS or SRH-2D result was compared with a SWMM6 result. The four samples are synthetic. The 2D solver was run on a CPU only, from an alpha wheel; a later engine may change messages, options or the quad edge rule. Forty of the fifty formats are reachable only through the Python script, which was run here on 17 distinct files. The time step tab is an estimate from geometry, one depth and one speed; the engine uses the depth and speed in every cell at every step. The overlap check looks at each shared edge; two cells that overlap without sharing an edge are not found. The outside review read the source and ran the conversion code; it did not open the page in a browser or rerun the engine, and its seven findings are fixed here but 1.1.0 has not been reviewed again.
Other observations, not followed up: `examples/2d_complete_example.inp` from develop 8dd7387 stopped in the 6.0.0a4.dev1 wheel with "ERROR 141: Outfall OUT1 has more than 1 inlet link or an outlet link". The engine's `n_triangles` property returned the total cell count on a mixed mesh. E6T elements in 2DM are reduced to corner triangles here; pyramids-mesh keeps them as six-node faces. Kept quads use the triangle L formula as an estimate. Boundary rows, coupling maps, edge conveyance, initial conditions, tags and options in an imported SWMM6 file are flagged and not carried.

## How to reproduce
`pip install pyramids-core==0.80.0 pyramids-mesh==0.6.1 openswmm==6.0.0a4.dev1`; clone serapeum-org/pyramids-mesh for `tests/data`. Then `node tests/make_cases.js DATA OUT`, `python tests/dump_pyramids.py OUT/cases.json OUT`, `node tests/compare.js OUT`, `node tests/export_cases.js DATA OUT`, `python tests/engine_checks.py OUT/engine`, `node tools/verify_data.js`, `node build.js`.

## Credits and licenses
pyramids (pyramids-core, pyramids-mesh): Mostafa Farrag and serapeum-org contributors, GPLv3; not included in the page, imported by the script. Open-Source SWMM 6 (openswmm.engine): Caleb Buahin and the OpenSWMM team, HydroCouple; EPA SWMM by Lewis Rossman and others; not included in the page. Muncie mesh: USACE HEC-RAS example, public domain, via psu-efd/pyHMT2D (MIT); not included. ADCIRC Shinnecock Inlet (CC0, NOAA), SCHISM hgrid.gr3 (Apache-2.0, California DWR); not included. This page and pyramids_to_swmm6.py: MIT, (c) 2026 Robert Dickinson. Sample meshes: synthetic.

## AI use
Mesh Bridge was built with Claude, Anthropic's AI model, on 18 November 2026, at the direction of Robert (Bob) Dickinson. He chose the task, which was to make an HTML app that uses the pyramids plugin ecosystem with SWMM6 2D, supplied the announcement, and then supplied an outside review of version 1.0.0. Responsibility for publishing it is his.

What Claude did. It read the pyramids-mesh and pyramids-core repositories and the OpenSWMM engine source, installed both from PyPI, wrote the ten file readers, the conversion, the checks, the time step estimate, the Python script, the tests, this page, the Doc essay and its figures, the .docx and the .md. For 1.1.0 it reproduced the seven faults in the review, fixed them, and made the workflow changes the review asked for.

The outside review. The review file does not name its author. Its links carry a chatgpt.com referral tag, so it was probably written with another AI model; Bob can say. Its findings were not taken on trust: each was reproduced on 1.0.0 before any change, and all seven were real.

How the results were checked. Mechanically. The readers were compared with pyramids-mesh output on 20 files. Exported files were run through the openswmm 6.0.0a4.dev1 engine 12 times, and nine files were written by hand to see what the engine says or fails to say. One of those runs caught a wrong edge rule for quads in an early draft. The seven review reproductions now run as a regression test.

What no person has checked. Bob had not reviewed the code, the numbers or the essay when this was written. No converted mesh has been compared with the source model's own flood results, the page has not been tried on a mesh from a real project, and version 1.1.0 has not had a second outside review.

## Changes
1.1.0 (2026-11-18): seven faults from an outside review fixed (duplicate and folded cells detected; empty or non-finite mesh blocks export; weld mapping kept for node strings; areas about a local origin; self-intersecting faces refused and the fan fallback removed; written-precision check and decimals setting; ranked low-edge selection). Export readiness panel, unit-conflict blocking, SWMM6 dropped-settings notice, water speed in the time step estimate, Record walkthrough with state restore, licences by version, test bundle.
1.0.0 (2026-11-18): first build.
