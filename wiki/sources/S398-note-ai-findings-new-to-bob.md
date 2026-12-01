---
title: "S398: note, which findings the AI raised were new to Bob (his answer, 1 December 2026)"
type: source
raw: raw/notes/ai-findings-new-to-bob-2026-12-01.md
kind: note
author: Robert Dickinson
published: 2026-12-01
ingested: 2026-12-01
tags: [ai, verification, apps, findings]
drafted_by: Robert Dickinson (his words, typed in by Claude)
reviewed: 12/1/2026
---
**What it is.** Bob's answer to a question Claude asked him on 1 December 2026: of six findings that turned up while Claude built and checked his apps, which were new to him? Raw file: [raw/notes/ai-findings-new-to-bob-2026-12-01.md](../../raw/notes/ai-findings-new-to-bob-2026-12-01.md).

**How it was written.** Claude typed the note on the template on 1 December 2026, copying the question and Bob's answer as they appeared; "Bob has not yet read this file." The note also summarizes Claude's own answer of 29 November 2026, which it marks "an AI-written passage, Claude's assessment, not Bob's".

**Claims worth keeping** (copied from the file)
- The question came from the closing question of a piece Bob pasted on 29 November 2026: had any app raised something he did not already have in mind? If "rarely, but sometimes", the piece's fair verdict is "skilled tool with occasional insight".
- The six, as Claude listed them: (1) a drain line on a bioretention cell made 232.85 in of drain flow from 20.55 in of rain; (2) 5.2.4 reads a SOIL2 line as a second SOIL line, with no warning; (3) halving the RDII improved the continuity error; (4) the old complaints about EXTRAN were about robustness, while engine comparisons measure accuracy; (5) SWMM 4.4 Transport reads storage capacity from QO1 instead of QO2; (6) the Rosetta Stone's "5.2.4" was built from the develop branch, not the release tag.
- Bob's answer, as typed: "1,2,4,5,6 are new,  3 for rdii just menas the inflow was changed so that makes sense". The note's plain reading: five of the six were new to him; halving the RDII changes the inflow, so a change in the continuity error makes sense.
- Claude's assessment (AI-written, not checked against anything): nearly every app began from Bob's request; the findings no request contained came during runs, where the engine produced the number and the AI noticed it was wrong and traced it; the same record holds the AI's errors; the verdict "skilled tool with occasional insight" fits, with the insight showing up only where a run can contradict the expectation.

**Checked at ingest.** Findings 1, 2, 5 and 6 are in this wiki with their numbers: [S203](S203-topsoil-recovery-check-v2026-11-17.md) for 1 and 2, [S194](S194-swmm4-twin-engines-summary.md) for 5, [S75](S75-st-venant-rosetta-stone-app-md.md) and Q50 for 6. Finding 3 (the Quiet Failure bench) had no source in `raw/` when this note was ingested; its summary came the same day as [S399](S399-quiet-failure-app-md-v1-1-0.md). Finding 4's wording is Claude's; the app it came from is [S273](S273-agreement-is-the-null-summary.md), whose summary states the thesis differently.

**Feeds:** [What the AI raised that Bob did not have in mind](../concepts/ai-raised-findings.md).
