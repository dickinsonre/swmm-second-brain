# BUILD.md: how Bob's apps are built

This file is for any AI or person asked to build, rebuild or change one of Robert (Bob) Dickinson's apps. It states his build rules in one place. Until now they lived only in his Claude skills and account preferences, where another AI cannot see them.

Written by Claude (Anthropic) on 7 December 2026, at Bob's request, from those skills and preferences. Where a skill and a later preference Bob stated disagree, the later one is used here and the difference is noted. Bob is responsible for these rules. `CLAUDE.md` governs this repository; this file governs the apps.

## Rebuilding an app from this repository

1. Find the app in [wiki/app-table.md](wiki/app-table.md) or `apps.csv`.
2. Run `python3 tools/pack.py <app>`. It writes one file to `build/packs/`: these rules, the app's summary, its table row, its checks with their expected numbers, and where its source and engines are. Hand that file to the AI doing the work.
3. Get the original source if it exists: the live address, the Claude artifact, or the repository in the table row. Changing a source beats rewriting from a description.
4. When the rebuild runs, rerun the summary's checks and compare the numbers. A rebuild that cannot reproduce them is a different app, and it says so.

## 1. The file

- One self-contained HTML file. No build step. Libraries come from a CDN (cdnjs first). Engines are WebAssembly, inlined (`-sSINGLE_FILE=1`) or served beside the page.
- Each app ships three ways: the `.html` (Bob deploys it to Netlify by drag-and-drop, in a folder holding `index.html` plus the `.md` and `.docx`), a Claude artifact, and its `.md` technical summary (section 7).
- Change an app with targeted patches. Never regenerate the whole file to change one part. Do the simplest thing that works well. No features nobody asked for.

## 2. What every app carries

- A "How to Use" welcome modal on first load, reopened by a `?` button.
- A tour of 5 to 7 steps with verb-first titles, or an intro banner on each tab. The last step points at the `?` button.
- A "Make a GIF" button that records a captioned demo of real app state, with WebM as the fallback.
- CSV export for anything in a table. `.inp` export wherever a model is generated.
- An About tab with Sources and an AI-use section (section 9), and a Doc tab, placed last (section 6).
- The BobSWMM Fleet Bar tag, once, as the last thing before `</body>`. The app must work without it.
  ```html
  <!-- BOBSWMM-FLEET-BAR:START -->
  <script defer id="bobswmm-fleet-bar" src="https://bobswmm-fleet.netlify.app/v1.js" data-app-name="APP TITLE" data-units="SI"></script>
  <!-- BOBSWMM-FLEET-BAR:END -->
  ```
- Works at 375 px wide. No console errors. Edge cases handled: zero flow, a dry pipe, division by zero.
- No browser storage inside a Claude artifact; keep state in memory there.

## 3. Units

- SI for every SWMM model and its app (Bob, 5 December 2026). His skills still say US customary in places; this later word wins. A US toggle may stay where it helps.
- Every slider, axis, table column and exported field carries its unit.

## 4. Physics and engines

- Physics first. Every slider maps to an equation shown on screen, and the code computes exactly that equation. Check the math in a quick Node test against known values before building the interface around it.
- Real engines, named exactly: EPA SWMM 5.2.4 (tag v5.2.4), OpenSWMM 6 (branch `swmm6_rel`, Apache-2.0), and Bob's engine variants (for example swmm5-kw), each with version, commit and build hash.
- Engine run rules: run in a Web Worker; use a fresh module instance per run; delete the output paths before every run; expect Emscripten's `exit()` to throw on a clean finish; confirm which engine ran from the `.rpt` version header.
- Loading: one picker takes `.inp`, `.rpt` and `.out` together. Results are optional. Results pair with a model by file name. Every string read from a file is escaped before it reaches `innerHTML`.
- One results parser shared by all apps, not re-derived in each one. This is a goal, not yet met.
- Never draw synthetic curves as if they were results. Label any made-up data as made up.

## 5. Look: dark by default

- Dark on first paint: `<html data-theme="dark">` is in the markup, not set by script.
- A three-way toggle in the header: Dark, Light, Auto. Auto follows the system setting live.
- One set of CSS custom properties with two palettes. No color literal outside the token block or the chart color table. Chart colors live in a JavaScript table and are pushed out as CSS properties for legends.
- Contrast measured in both themes: body text at least 4.5 to 1; large text, controls and chart lines at least 3 to 1.
- Changing the theme changes only color. Any computed number reads the same in both themes.

## 6. The Doc tab and its .docx

- One essay, written once, rendered twice: in the Doc tab and as a `.docx`.
- Voice: Robert Heinlein explaining engineering (Bob, 20 October 2026). His Doc-tab skill still says Isaac Asimov; this later word wins. Plain words, short steps from what the reader knows to what they don't, history where it explains why.
- Order:
  1. "What is unique about this app": 60 to 120 words. "Not unique" is an acceptable answer.
  2. Three summaries: one sentence, one paragraph, one page. The one-page summary carries the single most interesting figure.
  3. Three to five questions that carry the core meaning of the app.
  4. The essay: the opening; what it is; how it works; what was verified; what this does not show; how to use it; related topics (four to eight of Bob's other Netlify apps, one line each); AI use.
  5. Answers to the opening questions.
  6. A closing complexity box on Bob's SWMM App Complexity Meter, where the HydroCouple GitHub organization is 100.
- At least six figures, as inline SVG readable in both themes. Charts come from real numbers only.
- `.docx`: US Letter; each numbered list gets its own numbering; render it to images and look at the pages before shipping.

## 7. The .md technical summary

- Same base name as the app (`one-swmm.html` ships with `one-swmm.md`). It is also embedded in the page as `<script type="text/markdown" id="app-md">` and linked from the About tab.
- Front matter: `name`, `file`, `version`, `date`, `author`, `links`, `engines` (name, version, branch or commit, license), `units`, `ai_use`.
- Sections, in order: What it does; How it computes; Inputs and outputs; Checks; What this does not show; How to reproduce; Credits and licenses; AI use; Changes.
- Facts, not prose. Every number has a source: a test, a file and line, or a run. Anything not checked goes under "What this does not show". Keep it under about 300 lines.
- One file per released version, named `<file>-v<version>.md`. It goes into `raw/apps/` of this repository when the version ships, never over an older file.

## 8. Checks before saying it works

These are the ten tests from Corinne Wiesner-Friedman's exact-cross-section article (HydroCouple, August 2026):

1. Two descriptions of one object agree, down to the derivative.
2. A round trip returns exactly what went in.
3. The engine's own quality number, such as the continuity error, is never the only evidence. Compare `.out` files.
4. Every comparison carries a null control: the same run twice.
5. Count what the test network covers before claiming coverage.
6. Measure the noise floor before quoting any speed ratio.
7. Test both sides of every breakpoint in a table or curve.
8. State what must match exactly and what may differ, and what breaks it.
9. Keep a numbered defect register with a reproduction for each defect.
10. Keep "the code is correct" apart from "the model predicts the world", and say what the checks do not show.

## 9. AI use, credits and names

- Every app's About tab has an "AI use" section before Sources. It names the tool and its maker with month and year, says who directed the work (usually Bob) and what he did, lists what the AI did task by task, says how results were checked, and says what no person has checked yet.
- The AI is never an author. In a PDF or slide deck, the disclosure leaves out anything Bob's reading would make false, and ends with "Bob is responsible for what is published."
- Credit people and projects by name. An app that bundles OpenSWMM 6 reproduces its Apache-2.0 license and NOTICE text from `swmm6_rel`, marks every changed engine file, and never implies EPA or HydroCouple endorsement.
- The author line reads Robert Dickinson, with no P.E. after the name. Nothing public names his family members.

## 10. Writing in the apps

No em dashes. Short sentences. Numbers instead of adjectives. The same numbers everywhere: Doc tab, About tab, `.md` and test output all come from the same build.
