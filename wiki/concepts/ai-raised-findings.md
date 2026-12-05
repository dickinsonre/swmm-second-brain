---
title: What the AI raised that Bob did not have in mind
type: concept
updated: 2026-12-05
sources: [S398, S203, S194, S75, S273, S192, S399, S425, S427]
tags: [ai, verification, apps, findings]
reviewed: 12/1/2026
changed_after_review: "2026-12-05 (S425, S427 ingest): a paragraph added at the end, headed Added 5 December 2026"
---
A piece Bob pasted on 29 November 2026 closed with a question for anyone who builds with AI: did the model ever raise something you did not already have in mind? If the answer is "rarely, but sometimes", it called the fair verdict "skilled tool with occasional insight" [S398](../sources/S398-note-ai-findings-new-to-bob.md). Claude named six candidates from Bob's apps, and Bob answered.

**Bob's answer.** Five of the six were new to him [S398](../sources/S398-note-ai-findings-new-to-bob.md):

| # | Finding | Where it is | New to Bob |
|---|---|---|---|
| 1 | With no SOIL2 line, a bio-retention drain makes 232.848 in of drain flow from 20.550 in of rain (defect D2), in 5.2.4 and the perched engine alike | [S203](../sources/S203-topsoil-recovery-check-v2026-11-17.md) | yes |
| 2 | EPA 5.2.4 reads a SOIL2 line as a second SOIL line with no error or warning; `match()` accepts any word that starts with a keyword (`lid.c` line 397) | [S203](../sources/S203-topsoil-recovery-check-v2026-11-17.md) | yes |
| 3 | Halving the RDII improved the continuity error: -0.052 % to -0.027 % | [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md) | no |
| 4 | Engine agreement as the null result; Claude's wording split robustness from accuracy | [S273](../sources/S273-agreement-is-the-null-summary.md), [S398](../sources/S398-note-ai-findings-new-to-bob.md) | yes |
| 5 | SWMM 4.4 Transport reads a storage unit's capacity from QO1 instead of QO2; on one deck the fix takes continuity from 56.180 % to 0.003 % | [S194](../sources/S194-swmm4-twin-engines-summary.md) | yes |
| 6 | The St. Venant Rosetta Stone's EPA 5.2.4 is commit 07c371f, not the v5.2.4 tag | [S75](../sources/S75-st-venant-rosetta-stone-app-md.md), Q50 | yes |

**Why 3 was not news.** In Bob's words: "for rdii just menas the inflow was changed so that makes sense" [S398](../sources/S398-note-ai-findings-new-to-bob.md). Halving the RDII changes what flows in, so a different continuity error is expected; it says nothing on its own about which run is right. The app's summary agrees that the report's volume table shows the RDII falling from 5.016 to 2.508 ac-ft, and that nothing flags it [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md).

**How the five came about.** Each turned up while building or checking something else: a two-layer soil test (1 and 2) [S203](../sources/S203-topsoil-recovery-check-v2026-11-17.md), an app that measures engine agreement (4) [S273](../sources/S273-agreement-is-the-null-summary.md), SWMM 4 run in the browser (5) [S194](../sources/S194-swmm4-twin-engines-summary.md), and a check of this wiki's sources against the EPA repository with `git ls-remote` (6), recorded on Q50. Claude's own account: the engine produced the number, Bob's testing rules said where to look, and the AI noticed the number was wrong and traced it to a line of code. That account is an AI-written passage [S398](../sources/S398-note-ai-findings-new-to-bob.md). Most of these findings carry `unconfirmed` or a page's own status, not a rerun by Bob.

**The other side of the same record.** The AI also made errors that the same checks caught. The first version of the SWMM QA Report Bench drew synthetic curves, "the synthetic chart generators that Bob caught" [S192](../sources/S192-swmm-qa-report-bench-app-md.md). Claude's answer of 29 November listed two more from sessions not in `raw/`: a file reported "confirmed on disk" that did not exist (3 July 2026), and wording in a draft that its sources did not support [S398](../sources/S398-note-ai-findings-new-to-bob.md).

**The verdict, as far as the sources go.** At the level of what to build, the ideas came from Bob, usually from someone else's post or a claim of his own; at the level of what a run showed, the AI raised five things he did not have in mind. Claude's proposed verdict: "skilled tool with occasional insight", where the insight shows up only when the work includes a run that can contradict the expectation [S398](../sources/S398-note-ai-findings-new-to-bob.md). That verdict is Claude's, not Bob's.

See [Agreement Is the Null (app)](../entities/agreement-is-the-null.md), [Topsoil Recovery Check (app)](../entities/topsoil-recovery-check.md), [The SWMM findings register](findings-register.md), [Continuity is not validation](continuity-is-not-validation.md).

**Added 5 December 2026.** Another record of the same kind: [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), where Claude did the proofs and the engine probe end to end and Bob chose the target, cross-section monotonicity [S425](../sources/S425-swmm5-xsect-lean-readme.md). Whether its four findings were new to Bob, no source says. The six ideas in [Formal proofs for SWMM](formal-proofs-for-swmm.md) are Claude's, not Bob's, until he says them in his own words [S427](../sources/S427-note-formal-proofs-claude-answer.md).
