---
name: flow-calculator-guide
version: 1.0.0
date: 2026-11-21
engine: FCG 1.0.0 (src/engine.js, plain JavaScript)
license: MIT (as declared by the original Replit project)
links: [flow-calculator-guide.html, flow-calculator-guide-doc.docx]
---

# Flow Calculator Guide: sanitary design flow from population peaking factors, as the InfoWorks ICM Design Flow Calculator script computes it

**In one sentence.** A browser guide to sanitary design flow that restores the published peaking factor formulas, which the shipped ICM script presets evaluate at 1,000 times the population (Harmon gives 1.198 instead of 3.245 at 5,000 people).

**In one paragraph.** The InfoWorks ICM Design Flow Calculator Ruby script adds up the people upstream of each conduit, applies a peaking factor and writes the design flow to user_number_1. This app teaches that calculation in the browser. It found two faults. The presets read P in people but carry constants written for thousands, so Harmon gives 1.198 instead of 3.245 at 5,000 people and Babbitt drops below 1. The trace also loses people where two pipes split and rejoin: 1,320 of 2,500 in a test network. 34 checks and the script's own Ruby, run on six test networks, back these numbers. Nothing was run inside ICM.

## What it does
Computes the peaking factor and design flow for a contributing population with Harmon, Ten States, Babbitt, Gifft or custom coefficients, in gpm/cfs/MGD or L/s. Carries population through five test networks the way the ICM Design Flow Calculator Ruby script does, and shows the script's own trace beside a population-conserving accumulation. For engineers using ICM Network design in design flow mode, and anyone learning sanitary peaking.

## How it computes
1. Generalized formula (the script's): `EFF = c1 + (c2 + m1*P^e1)/(c3 + m2*P^e2)`, P in people.
2. Published formulas take P in thousands. People form: `m1' = m1*1000^-e1`, `m2' = m2*1000^-e2`.
   - Harmon: c1 1, c2 14, c3 4, m2 0.0316227766, e2 0.5. Ten States: c2 18, c3 4, m1 = m2 = 0.0316227766, e1 = e2 = 0.5. Babbitt: c2 5, m2 0.2511886432, e2 0.2. Gifft: c2 5, m2 0.3162277660, e2 1/6.
3. `PF = min(EFF, cutoff)`; script default cutoff 6.
4. Design flow = PF * P * q / 1440 (q gal/person/day, result gpm) or / 86400 (q L/person/day, result L/s). 1 cfs = 448.8311688 gpm; MGD = gpm * 1440 / 1e6.
5. Network: node population from subcatchments (lateral weights normalized); downhill accumulation in topological (Kahn) order; splits by flow area (script rule; circular unless height differs from width), equal, or full-pipe Manning capacity (n 0.013, S 0.004). Loops reported, not solved.
6. Script replica: JavaScript copy of trace_upstream_population (breadth-first, seen_links and seen_nodes guards, area split at nodes with more than one downstream conduit).

## Inputs and outputs
- Inputs: formula, units (US default), flow per person per day, cutoff, population; network subcatchment populations.
- Outputs: PF, average and design flow; per-pipe table (people, PF, average, design, sum of separate peaks, script people, script error). CSV per tab; scenarios as JSON.
- Reads no model files; writes no .inp.

## Checks
- Engine cases: 34/34 pass (Node at build; same list in the Verify tab). References are hand forms of each formula, e.g. Harmon 1 + 14/(4 + sqrt(P/1000)).
- Script's own Ruby (trace_upstream_population extracted verbatim) on mock ICM objects, 6 networks, both link orders: matches the replica on 29 pipes, max difference 0.
- Relief sewer outlet: 2,500 people by accumulation; script 1,319.7 (or 1,680.3 in the other order).
- Shipped presets through the script's EFF arithmetic in Ruby: max difference from replica 1.1e-16. At 5,000 people: Harmon 1.198 vs published 3.245; Babbitt 0.910 vs 3.624 (ratio 1000^0.2 = 3.9811 at every P).
- Corrected Ruby presets vs hand formulas at 5 populations: max difference 4.4e-16. Ruby accumulate_population vs this app's accumulation: max difference 0.
- Mutation control: engine 7/7 faults caught; chat 4/4. Chat suite 112 checks, 28 routed phrasings, 4 refusals.
- Complexity (SWMM App Complexity Meter 1.7.0, baseline HC-2026-11-10-h, HydroCouple = 100): 52.7 on 16 source files (Size 50.2, Structure 64.3, Test evidence 0.0, SWMM vocabulary 53.2); shipped .html alone 45.9. Original Replit source 43.7 by the same analyzer; catalog 40.8.
- Human review: none yet.

## What this does not show
1. Infiltration and inflow. Design flow here is domestic dry-weather flow only; most codes add an allowance for groundwater and rain.
2. Commercial, institutional and industrial loads, which do not follow population curves.
3. Diurnal patterns. ICM's simulations use population, per-capita flow and a wastewater profile; the peaking factor is a design shortcut, not what the engine runs.
4. Hydraulics. Nothing here checks that a pipe can carry its design flow; that is Network design's job, or SWMM's.
5. Weirs, pumps and other non-conduit links. The script splits only among conduits; the test networks have none of the others.
6. Square boxes. The script treats a conduit whose height equals its width as circular, so a 24 x 24 in box gets the area of a 24 in pipe, pi/4 of its true area.
7. Split by flow area. The script divides flow at a split by flow area, not by capacity. The Network tab can show capacity and equal splits for comparison.
8. Peaking after a split. The script peaks each branch on its share of the people, which gives a branch a higher peaking factor than the flow it receives. In the relief sewer, P2 gets 219.4 gpm by the script's rule, but 41% of the peaked flow in P1 is 204.1 gpm. The app follows the script's rule and shows the other number in the sum-of-peaks column.
9. The original papers. Harmon (1918), Babbitt and Gifft (1945) are attributed as the standard references give them; only the Ten States form was checked against a published source for this build.
10. Anything inside ICM. The script was exercised in Ruby on mock objects, not in ICM.
Known defects in the original (numbered): D1 presets read P in people with thousands constants (all three); D2 shipped Harmon drops the 4; D3 shipped Ten States is 1 + 18/(4 + sqrt P), not (18 + sqrt P)/(4 + sqrt P); D4 the trace drops people where pipes split and rejoin (seen_links/seen_nodes); D5 square boxes treated as circles; D6 scenarios stored in server memory only.

## How to reproduce
`node test/engine.test.js`, `node test/chat.test.js`, `ruby tools/ruby/harness.rb tools/ruby/networks.json [reverse]`, `ruby tools/ruby/check_fixed.rb`, then `node tools/build.js` and `node tools/docx.js`. Or press Re-run on the Verify tab.

## Credits and licenses
Original FlowCalculatorGuide and direction: Robert (Bob) Dickinson, SWMM Enablement. ICM Design Flow Calculator Ruby script as referenced by the ICM 2027 Network design help. Ten States Standards 11.243. Original project license: MIT (package.json).

## AI use
This app was built with Claude, Anthropic's AI model, in a Claude session on 21 November 2026, under the direction of Robert (Bob) Dickinson, who supplied the FlowCalculatorGuide Replit source and asked for it as a new app. Responsibility for the work is his. Claude read the original source and the ICM Ruby script inside it, found the preset unit fault and the trace fault, wrote the engine, the chat tools, this page, the Node tests, the Ruby harness that runs the script's own trace, the corrected presets and the downhill accumulation in Ruby, this essay, its figures, the .docx and the .md, and measured the complexity index with the SWMM App Complexity Meter's analyzer. The checks are mechanical: 34 engine cases against hand forms of each formula, the script's own Ruby run on mock ICM objects (29 pipes, identical), and mutation tests on the engine and the chat. Nothing has been run inside InfoWorks ICM, the attributions to Harmon, Babbitt and Gifft were not checked against the original papers, and no person has reviewed this build yet.

## Changes
- 1.0.0 (2026-11-21): first single-file edition from the Replit FlowCalculatorGuide; published formulas in people form; network engine and script replica; Ask, Method, Verify and Doc tabs.
