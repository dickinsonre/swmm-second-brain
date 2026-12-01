---
name: Quiet Failure
file: quiet-failure.html
version: 1.1.0
date: 2026-12-01
author: Robert Dickinson
links: {netlify: none yet, artifact: pending, repo: none}
engines:
  - {name: EPA SWMM, version: 5.2.4, driver: pyswmm 2.2.0, source: USEPA v5.2.4, license: public domain}
analyzer: {name: meter-core.js, version: 1.7.0, content_hash: "f90db29a:d77073c4:144842", baseline: HC-2026-11-10-h}
comparison_script: {name: out-diff.js, source: corinne-testing skill, run: unmodified}
units: US customary (CFS, ft, in, ac-ft); SI available in the page header
ai_use: built with Claude (Anthropic); see AI use
---

# Quiet Failure: eight SWMM models, five wrong on purpose, and what the report file fails to notice

## In three points

1. **A model missing an entire inflow term reports a clean continuity error.** The variant with no `[INFLOWS]` section reads -0.062% against the correct model's -0.052%, with zero warnings and zero errors, while 58.8% of its conduits move past a tenth of their own peak.
2. **Halving the RDII improves the continuity error.** From -0.052% to -0.027%, closer to zero, because there is less water left to balance. Rank candidate models by continuity error and you select the broken one.
3. **The checks that do work are a byte comparison and a control.** Three runs here produce `.out` files that are byte-identical at 2,420,387 bytes, which puts the run-to-run noise floor at zero; a deliberately loud fault pushes continuity to 0.897% and proves the report file is not useless, only blind to one class of error.

## What it does

Compares what a SWMM report file says about a model against what that model's binary output actually contains. A synthetic sanitary collection system is generated eight ways: once correctly, five times with a single term removed, halved or coarsened, and twice as controls. All eight are run on EPA SWMM 5.2.4; the page then shows the `.rpt` verdict and the `.out` comparison side by side for any chosen variant. It is for modellers who accept a model on its continuity line, and for anyone whose models are assembled by a script rather than typed by hand. The page runs no engine: the eight runs happen at build time and only their numbers ship.

## How it computes

**The test bed.** `genmodel.py` writes eight `.inp` files. The correct model carries four inflow mechanisms: `[DWF]` on a 24-hour `[PATTERNS]` curve at 82 gpcd, three-term RTK `[HYDROGRAPHS]`/`[RDII]` per basin, a steady groundwater baseline, and a 0.30 cfs watermain leak, the last two written as `[INFLOWS]` baseline entries. Network: 4 basins, 17 conduits, 18 nodes, 1 outfall, all `CIRCULAR`, `FLOW_ROUTING DYNWAVE`. Period 10 days from 2026-03-01, four storms, `REPORT_STEP 00:05:00` against `ROUTING_STEP 0:00:30`.

**The five faults, one per file.**

| Variant | Change |
|---|---|
| `q1_noinflows` | the `[INFLOWS]` section is never written |
| `q2_rdii_half` | every RTK R multiplied by 0.5 |
| `q3_rough` | Manning's n 0.0130 to 0.0163 on every conduit (x1.25) |
| `q4_bigstep` | `ROUTING_STEP` 30 s to 120 s |
| `loud` | outfall invert 78.00 to 95.00 ft (control, meant to be caught) |

**The two null controls.** `repeat` is the correct model's file run again. `null_comment` is the correct model with one comment line changed.

**The output comparison.** For each conduit and reporting period:

```
d(t) = | flow_A(t) - flow_B(t) | / peak_A
```

normalised to each element's own peak so a lateral and a trunk sewer are judged alike, with a magnitude floor of 1 L/s converted to the file's units and printed with every result. Reported as distributions (median, p90, share past 1 / 10 / 25 percent) for the worst instant, the time-average and the change in the peak, kept separate because a small peak change beside a large worst instant means the hydrograph was reshaped in time rather than rescaled in magnitude. Node depths are compared the same way with a 0.001 floor.

This is not reimplemented here. `out-diff.js` from the corinne-testing skill is run unmodified, and its default floors are printed with every figure.

**The complexity index** is computed in `tools/complexity.js` at build time by `SACM.analyzeSet` then `SACM.grade(measure, anchor, undefined, undefined, 'soft')` from `meter-core.js` 1.7.0, extracted from the SWMM App Complexity Meter artifact's `#sacm-core` script, against baseline `HC-2026-11-10-h`.

## Inputs and outputs

**Reads at build time:** nothing from the user. `genmodel.py` writes the eight `.inp` files; `pyswmm` produces eight `.rpt` and eight `.out`; `run.py` scrapes the reports; `out-diff.js` compares the binaries; `results.json` and `series.json` are the only numbers the page is allowed to print.

**Sections written into each `.inp`:** `TITLE, OPTIONS, EVAPORATION, RAINGAGES, HYDROGRAPHS, RDII, JUNCTIONS, OUTFALLS, CONDUITS, XSECTIONS, DWF, PATTERNS, INFLOWS, TIMESERIES, REPORT, COORDINATES` — 16 in the correct model, 15 in `q1_noinflows`, which is the fault.

**The page exports:** per-variant comparison CSV, the per-element series CSV, the evidence matrix CSV, a GIF or WebM of the session, and `quiet-failure-models.zip` carries all eight `.inp` plus `genmodel.py`, `run.py` and `results.json`.

**Units.** US customary throughout, with an SI toggle in the header that converts display only; the engine runs in `CFS`.

## Checks

**Rerun today, 1 December 2026, on this build.** All eight models were rerun through EPA SWMM 5.2.4 via pyswmm 2.2.0, and all five output comparisons were recomputed with `out-diff.js`.

| Measure | Correct | q1 | q2 | q3 | q4 | loud |
|---|---|---|---|---|---|---|
| Continuity error, % | -0.052 | -0.062 | -0.027 | -0.062 | -0.057 | 0.897 |
| Warnings / errors | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| RDII inflow, ac-ft | 5.016 | 5.016 | 2.508 | 5.016 | 5.014 | 5.016 |
| External inflow, ac-ft | 10.849 | 0.0 | 10.849 | 10.849 | 10.849 | 10.849 |
| Conduits past 10% of own peak | — | 58.82% | 88.24% | 58.82% | 5.88% | 41.18% |
| Worst conduit, % of own peak | — | 44.94 | 65.42 | 37.61 | 11.25 | 215.75 |
| Largest node depth difference, ft | — | 11.288 | 13.422 | 13.271 | 3.480 | 12.938 |

- Every figure above reproduced the 7 November 2026 build **exactly**, to all printed digits, 24 days later on the same container image.
- `base.out`, `repeat.out` and `null_comment.out` share one SHA-256 prefix `b8935eefce67198f` and are 2,420,387 bytes each; `out-diff.js` reports them byte-identical and refuses to compare further. Run-to-run noise floor: zero.
- The five faulty variants produce five distinct `.out` hashes: `74139940d48159e5`, `d3c63af53e89feed`, `96801005f06a0899`, `b67730ad97280936`, `111d021000fbcded`.
- Each pair compared over 2,880 reporting periods, 17 conduits and 18 nodes, every period, none subsampled.
- `q3_rough` volume check: dry weather inflow, RDII and external inflow identical to the correct model to all printed digits, confirming that the report's volume table carries no signal for that fault.
- Complexity index measured, not estimated: **55.0** for the hand-written source and **48.7** for the shipped `.html` alone. The shipped figure is a self-referential fixed point: the build converges so that the index printed in the page is the index measured from the page containing it, confirmed over repeated passes. The analyzer's extracted size of 144,842 bytes matches the content hash `f90db29a:d77073c4:144842` recorded in the Meter's own summary.
- Seven figures rendered and checked for hard-coded colours: 7 of 7 use CSS custom properties only, so both themes are legible.
- jsdom smoke suite on the shipped file: all six tabs render, all five variants and six elements plot, both unit systems convert, three themes cycle, the seven-step tour completes, every CSV handler fires, Escape closes the dialog and returns focus. Zero `onerror` events.

**Copied from the 7 November 2026 build, not rerun today.** Nothing numerical. The `.inp` generator, the eight models and the harness are unchanged; `results.json` and `series.json` were regenerated from today's runs and compared against the November copies rather than inherited.

**Human review.** No person has reviewed this app's Doc tab, its figures or this file. No person has checked the `out-diff.js` measures against an independent implementation.

## What this does not show

- **No observed flow anywhere.** The network is invented so the right answer is known. The bench shows that two models differ and that the report file cannot see the difference. It cannot show which model matches a real sewer, and with synthetic data that question is not well posed.
- **One network shape.** 4 basins, 17 conduits, 18 nodes, all `CIRCULAR`, all `DYNWAVE`. Nothing is stratified by pipe shape, routing method or network size, so no claim extends to a gothic section, a `KINWAVE` run or a thousand-node model.
- **Ten days, one rainfall pattern, four storms.** Every percentage here is a property of this experiment, not a constant of SWMM.
- **One machine, one engine build, one compile.** The byte-identical repeat run is evidence about this binary on this container. It is not a general claim about SWMM determinism across platforms.
- **Five chosen faults are not a survey.** They were picked because each is easy to introduce and hard to see, which is a different criterion from being representative of how models actually go wrong.
- **Conduits only.** The network contains no pumps, orifices, weirs or outlets, so the link comparison has never been exercised against them.
- **The motivating incident is a single case.** Variant 1 reproduces one real failure of an AI-written model writer. One case shows the failure mode exists; it says nothing about how often it happens.
- **The continuity error is blind; the report is not entirely blind.** The volume table does show external inflow falling to 0.0 and RDII falling from 5.016 to 2.508 ac-ft. Nothing flags either. Reading them as wrong requires arriving with an expectation, which nobody has on an inherited model. The page states this rather than overclaiming.
- **Test evidence reads 0** on the complexity index because the checks run in Python and Node harnesses outside the page, not because nothing was checked.

## How to reproduce

```bash
python3 genmodel.py                 # writes the 8 .inp files
python3 run.py                      # runs all 8 on EPA SWMM 5.2.4 via pyswmm
node out-diff.js base.out q1_noinflows.out --json   # and for each of the 5 variants
node tools/build.js                 # Doc tab + complexity + assembles the .html
node tools/builddocx.js             # the same essay as Word
node smoke.js                       # jsdom suite on the shipped file
```

Everything needed is in `quiet-failure-models.zip`. Confirm the two null controls are byte-identical before reading any other row: if they are not, the instrument is lying and every other figure is unreadable.

## Credits and licenses

- **Corinne Wiesner-Friedman** — the ten-test discipline this bench rests on and the `out-diff.js` comparison script, from her work on exact cross-section geometry for OpenSWMM 6. Her rule, applied here: never let the engine's own quality number be the only evidence, because it is computed from the very model under test and so closes whether or not the model is right.
- **EPA SWMM 5.2.4** — public domain, US Environmental Protection Agency. **pyswmm** 2.2.0.
- **Raza Ali, M.Eng, P.Eng** — the question that prompted the build, on the opportunities and limitations of AI-assisted hydraulic modelling.
- **SWMM App Complexity Meter** (Robert Dickinson) — the analyzer and the HydroCouple baseline behind the complexity figure.
- sql.js is not used here. The page loads html2canvas 1.4.1 and gif.js 0.2.0 from cdnjs for the GIF button only; both are optional and the page works without them.

## AI use

This page, its documents and the experiment behind them were built with Claude (Anthropic) under my direction, and the extent was substantial. Claude wrote the model generator, the variant definitions, the run harness, the series extraction, the figures, the single-file application and the first draft of the essay. I specified the experiment, chose which five faults to introduce, and decided what the results meant.

Two things are worth keeping apart. The engine runs are not AI output: EPA SWMM 5.2.4 produced every `.rpt` and `.out` file in this study, and the output comparison uses a pre-existing verified script that was run rather than rewritten. The prose, the layout and the framing are AI-written and edited by me.

There is a loop here worth naming rather than leaving implicit. Variant 1 reproduces a real failure by an AI-written SWMM model writer, caught by a code review. This page about that failure was also AI-written. That is not an irony, it is the working arrangement: the machine writes, the engine arbitrates, and a person decides what counts as acceptable. Remove the middle term and you have a very fluent model that nobody has checked.

## Changes

`1.1.0 (2026-12-01)`
- Doc tab rebuilt to the current rules: "What is unique about this app", three sizes of summary with one figure in the one-page size, four opening questions answered at the end, a one-sentence summary under every heading, seven inline SVG figures, related topics, and a measured complexity box.
- Doc tab moved last, after About, and relabelled `Doc`.
- Doc tab and `.docx` now render from one source, `doc/essay.json`, instead of being written separately.
- This technical summary added, embedded in the page as `<script type="text/markdown" id="app-md">`, linked from the head and from the About tab.
- Related topics drawn from the second brain's entity pages: 88 distinct Netlify addresses across 293 entity pages; six chosen, each with a number from that app's own page. The build refuses to ship an address the repo does not name.
- Complexity index added, measured with the Meter's own analyzer rather than estimated.
- All eight engine runs and all five output comparisons rerun; every figure reproduced the November build exactly.

`1.0.0 (2026-11-07)`
- First build: five tabs, eight engine runs, the `.rpt`-against-`.out` bench, the evidence matrix, the three controls, CSV and GIF export.
