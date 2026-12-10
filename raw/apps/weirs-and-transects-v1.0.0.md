---
name: Weirs & Transects
file: weirs-and-transects.html
version: 1.0.0
date: 2026-11-21
author: Robert Dickinson
links: {netlify: to be deployed by Bob, artifact: see the claude.ai artifact card, repo: none (source was the Replit app AIChatbotDeepseek)}
engines:
  - {name: EPA SWMM, version: 5.2.4, source: USEPA/Stormwater-Management-Model tag v5.2.4, build: zig cc 0.17.1 -target wasm32-wasi -O2, wasm_sha256: 6a647df15dc5d11fa5284ac7fcbe22fb3902502ec06513b0607216a363cff76b, license: public domain}
  - {name: wt-core, version: 1.0.0, source: JavaScript port of EPA SWMM 5.2.4 link.c (weirs), roadway.c, transect.c, xsect.c lookup/invLookup, conduit_getSlope}
units: US customary (ft, cfs)
ai_use: built with Claude (Anthropic); see AI use
---

# Weirs & Transects: SWMM5 weir and transect hydraulics, checked against EPA SWMM 5.2.4

Weirs & Transects is a one-file browser app that computes SWMM5 weir and transect flows with the code EPA SWMM 5.2.4 uses, and checks itself: 26 of 26 engine cases agree within one millionth of a foot.

Weirs & Transects configures the five SWMM5 weir types and HEC-2 style transects, draws their shapes and cross sections, and computes flows with JavaScript ported line by line from the EPA SWMM 5.2.4 source: the weir equations in link.c and roadway.c, and the 51-row geometry tables in transect.c. It reads and writes .inp sections at the field positions the engine reads, and it carries the engine itself, compiled to WebAssembly, for checks. Fourteen weir cases and twelve transect cases agree with both a native and a WebAssembly build of EPA SWMM 5.2.4 within one millionth of a foot. The app's dual-drainage split is a steady normal-flow estimate; under dynamic wave the same ditch carried 31% more than its normal-flow capacity, and the app shows both.

## What it does
Configures the five SWMM5 weir types (TRANSVERSE, SIDEFLOW, V-NOTCH, TRAPEZOIDAL, ROADWAY) and HEC-2 style transects; draws weir openings and cross sections; computes weir ratings, SWMM's 51-row transect tables, normal-flow ratings and a dual-drainage overflow split; imports and exports [WEIRS], [XSECTIONS] and [TRANSECTS] at the field positions EPA SWMM 5.2.4 reads; runs EPA SWMM 5.2.4 (WebAssembly) in the page to check any of it. Replaces the Replit app AIChatbotDeepseek (4,172 own lines, complexity 50.7 in Bob's catalog), whose name no longer matched what it did.

## How it computes
- Weirs (link.c weir_getInflow, weir_getFlow, weir_getOrificeFlow; roadway.c):
  - TRANSVERSE: Q = Cw (L - 0.1 Nc h) h^1.5 (Francis)
  - SIDEFLOW: Q = Cw L^0.83 h^1.67; reverse flow uses the transverse formula
  - V-NOTCH: Q = Cw S h^2.5, S = top width / height / 2 (TRIANGULAR xsect sBot)
  - TRAPEZOIDAL: Q = Cw b h^1.5 + Cw2 S h^2.5, S = (z1 + z2) / 2
  - ROADWAY: Q = Cd L h^1.5, Cd from HDS-5 tables (Cr by h/road width and surface, Kt submergence) when road width > 0 and surface is PAVED or GRAVEL, else Cw; no surcharge orifice, no Villemonte
  - dry if h <= FUDGE = 0.0001 ft; flap gate closes on reverse flow and applies ARMCO loss 4 v^2 / g exp(-1.15 v / sqrt(h))
  - submerged (tail > crest): x (1 - r^p)^0.385, r = tail head / upstream head, p = 1.5, 5/3, 2.5, 1.5 by type; trapezoid ends use 2.5
  - surcharged (upstream >= crown, Surcharge YES): Q = Cs sqrt(h1 - max(ymid, h2)), Cs = Q(h = height) / sqrt(height / 2), ymid = crest + height / 2
- Transects (transect.c): stations x Wfactor, elevations + Eoffset; vertical walls to the highest point at both ends; 51 equal depth steps; per slice area, width, wetted perimeter (getSliceGeom); flow summed by roughness zone, n = nLeft left of Xleft, nRight right of Xright, nChannel x sqrt(Lfactor) between; R table = (sum Q x nChannel_adj / 1.49 / A)^1.5. Note 1.49 here versus PHI = 1.486 elsewhere: irregular channels carry 0.27% less than the subsection sum.
- Conduit use (xsect.c, link.c): lookup() linear with quadratic correction in the first two segments; invLookup(); n = nChannel x sqrt(Lfactor); slope = drop / sqrt((L/Lfactor)^2 - drop^2) (conduit_getSlope with conduit_getLength = L / Lfactor); beta = 1.486 sqrt(S) / n; normal depth solves S(A) = Q / beta, y = Y(A).
- Dual drainage steady split: node depth d such that min(ditch normal flow at d, Qmax) + weir flow(d - crest) = Qin, crest = transect full depth.

## Inputs and outputs
- Reads: .inp text (any size; [OPTIONS] FLOW_UNITS and LINK_OFFSETS, node sections, [WEIRS], [XSECTIONS], [CONDUITS], [TRANSECTS]). Writes: [WEIRS] (10 fields, 12 for ROADWAY), [XSECTIONS] rows for weirs, [TRANSECTS] with one NC line per transect and X1 Name Nsta Xleft Xright 0 0 Lfactor Wfactor Eoffset; three runnable check models; CSV of ratings, tables, weirs, splits and the chat ledger; GIF/WebM walkthrough.
- Warnings on import: fewer than 6 weir fields; unknown weir type; wrong xsect shape for the type (SWMM error 205); X1 with fewer than 10 fields; an 11th X1 field; two transects sharing one NC line (SWMM 5.2.4 then stops with ERROR 113: invalid roughness for Conduit C1. / ERROR 119: invalid cross section for Link C1.); Nsta not matching the GR count; odd GR count; metric FLOW_UNITS.

## Checks
Mechanical, all reproducible with test/run-all.js:
- 14 weir cases (all five types; free, submerged, surcharged, gated; end contractions; paved and gravel roads): one 5000 ft2 storage node fed constant [DWF] flow, weir to outfall, 6 h DYNWAVE at 1 s. App head vs EPA SWMM 5.2.4 native build: max |dh| = 4.67e-7 ft.
- 12 transect cases (DITCH-A, CREEK-B with Lfactor 1.2, TWIN-C at 5/20/50/90% of full flow): 1000 ft IRREGULAR conduit, S = 0.002, KINWAVE. App normal depth vs engine link depth: max |dy| = 5.00e-7 ft.
- WebAssembly build vs native build: max difference 5.00e-7 ft over all 26 cases; version 52004.
- Null control (bare junction, MIN_SURFAREA 12.566 ft2, 1 s step, TRANSVERSE weir, 27 runs): ratio dt (dQ/dh) / A <= 7.8 settled in 16 of 16; >= 10.5 unstable in 9 of 9 (worst continuity -247.667%); 8.79 failed, 9.10 settled.
- Meander: CREEK-B full flow 4365.27 cfs (Lfactor 1.2) vs 4290.88 cfs (1.0); depth at 800 cfs 5.20536 ft both; at 3000 cfs 8.732 vs 8.76747 ft.
- Table vs station points, largest flow gap above 1% of full flow: DITCH-A 1.043% (at 0.499 ft), TWIN-C 0.626%, CREEK-B 0.179%.
- Dual drainage, DITCH-A + 20 ft TRANSVERSE weir to a street conduit, 2 h DYNWAVE: at 200 cfs ditch/weir 178.34/21.66 cfs (steady split 159.43/40.57); at 300 cfs 208.94/91.06 (steady 159.43/140.57).
- Chat panel: 46 of 46 checks (27 phrasings, 3 refusals, gate, Apply/Undo, provenance); 4 of 4 mutants killed.
- Complexity: index 58.8 on the SWMM App Complexity Meter (analyzer 1.7.0, baseline HC-2026-11-10-h, HydroCouple = 100); Size 52.4, Structure 68.4, Test evidence 0.0, SWMM vocabulary 76.9; shipped .html alone 57.3.
Human review: none yet of the numbers above beyond the build author's reading.

## What this does not show
1. Whole-network unsteady behavior; every check is one weir or one channel.
2. SI models (no unit conversion of metric files).
3. Weir coefficient curves, control settings below 1.0, side-flow reverse flow: ported, not engine-checked.
4. The steady split is an estimate; under DYNWAVE a full IRREGULAR conduit runs pressurized, which an open ditch cannot.
5. The stability limit is measured only for a TRANSVERSE weir at 1 s on a bare junction.
6. BYOK chat (OpenAI, Anthropic, DeepSeek) and the claude.ai sample carrier were not exercised against live services in the build.
Known defects of the Replit original fixed here: D1 import key mismatch (content vs inpContent), D2 six-field weirs dropped, D3 last transect duplicated, D4 X1 three zeros (factor slots shifted), D5 export loses length/nodes/type (SIDE -> ERROR 205), D6 one formula for all types and crest 0 refused, D7 wetted area 10.5% high on the example.

## How to reproduce
1. Build EPA SWMM 5.2.4 natively (gcc, src/solver/*.c + probe.c) and to WebAssembly (zig cc -target wasm32-wasi -mexec-model=reactor, wt_api.c with a mkstemp shim).
2. node test/chat-test.js; node test/run-all.js (writes build/verify.json and build/stats.json).
3. node build.js; node build-docx.js.

## Credits and licenses
EPA SWMM 5.2.4 (US EPA, Lewis Rossman; public domain). Francis (1855) transverse weir; Villemonte (1947) submergence; FHWA HDS-5 roadway coefficients; Metcalf & Eddy (1972) side-flow weir, as coded in SWMM. Original Replit app by Robert Dickinson. Engine-chat kernel v1.0 (socratic-engine-chat).

## AI use
Built with Claude (Anthropic) in November 2026 under the direction of Robert (Bob) Dickinson, who supplied the Replit source and reviews and set the requirements; responsibility is his. Claude read the source and found the defects, ported the SWMM 5.2.4 weir and transect code, compiled EPA SWMM 5.2.4 to WebAssembly, wrote the page, chat panel, tests, essay, .docx and this file. Checks are mechanical (engine runs, sweep, chat suite with mutants); no person has yet reviewed the essay history or run the BYOK providers.

## Changes
1.0.0 (2026-11-21): first single-file edition, replacing the Replit app AIChatbotDeepseek.
