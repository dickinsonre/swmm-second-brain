---
title: "S477: Which findings to send upstream, in order; four filed as USEPA #249 to #252 (17 December 2026)"
type: source
raw: raw/notes/swmm5-xsect-lean-upstream-ranking-2026-12-17.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-17
ingested: 2026-12-19
tags: [swmm5, findings, usepa]
drafted_by: Claude (Anthropic), per the file (drafts end with the AI-use line)
reviewed: 2026-12-25
---
**What it is.** `docs/issues/RANKING.md` in dickinsonre/swmm5-xsect-lean (17 December 2026): the Lean findings ranked for sending to the USEPA repository, with what was filed. Raw file: [raw/notes/swmm5-xsect-lean-upstream-ranking-2026-12-17.md](../../raw/notes/swmm5-xsect-lean-upstream-ranking-2026-12-17.md). The drafts it points to are not in raw/; several were not posted.

**How it was written.** By Claude for Bob, per the repository README ([S471](S471-swmm5-xsect-lean-readme-2026-12-14.md)); "Drafts are in this folder; each ends with the AI-use line." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)

| Rank | Finding | Status on 17 December 2026 |
|---|---|---|
| 1 | `bug_fixes` washoff regression: 681.685 kg on 5.2.4, 0.000 kg on `bug_fixes` | filed as USEPA #249 |
| 2 | 37, Type 1 pump on a zero-volume junction: 65 corpus errors better, −400.510% → −0.176% on the SI deck; SWMM6 "already correct" | filed as USEPA #250 |
| 3 | 38, starting conduit volume: 75 corpus errors better; −99.965% → 0.000% on an OWA deck | filed as USEPA #252 |
| 4 | 6, pump caps ignore water already leaving: two pumps on one wet well pump twice the inflow (−99.951%) | filed as USEPA #251 |
| 5 | 39 (= Caleb's NUM-09), outlet-only junction frozen, with IO-34: High_Low_Flow +5.848% → −0.751% | commented on USEPA #235 |

- Send next (drafts, not posted): 28, 32, 33, 34, 31, 14, 29. Finding 40 "needs a decision first": −1,391% on a test deck and +12% on OWA's EXAM2 with a tide, carried by SWMM6; "a design question for USEPA and Caleb rather than a one-line bug".
- Comment on existing issues instead: #144, #206, #242, #247. Hold: findings 3, 7, 18, 26, 27; 1, 2 and 5 together as one cross-section note; 9; 4 is a build note.
- "A choice for Bob": sending the findings SWMM6 carries (6, 28, 32, 33, 38) to the OpenSWMM tracker as well, or first.

**Inside the file.** Its first line says "Nothing here has been posted", while its table records four issues filed and one comment on 17 December (Q157).

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [The SWMM findings register](../concepts/findings-register.md).
