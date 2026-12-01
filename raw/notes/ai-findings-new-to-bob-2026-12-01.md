# Five of six findings that turned up while Claude built and checked Bob's apps were new to him

**Status:** working
**Date:** 2026-12-01

## The idea
On 29 November 2026 Bob pasted the closing question of a piece about AI: had any app raised something he did not already have in mind? If the answer is "rarely, but sometimes", the piece's fair verdict is "skilled tool with occasional insight". He asked Claude to answer it fairly about all the apps Claude had made for him. Claude's answer (below) named six candidates. On 1 December 2026 Claude asked which were news to him, and he answered.

The question, as Claude asked it on 1 December 2026:

> Which of these six were news to you?
> 1. Topsoil: a drain line on a bioretention cell made 232.85 in of drain flow from 20.55 in of rain.
> 2. 5.2.4 reads a SOIL2 line as a second SOIL line, with no warning.
> 3. Quiet Failure: halving the RDII *improved* the continuity error.
> 4. Agreement Is the Null: the old complaints about EXTRAN were about robustness, while engine comparisons measure accuracy.
> 5. SWMM 4.4 Transport reads storage capacity from QO1 instead of QO2.
> 6. The Rosetta Stone's "5.2.4" was built from the develop branch, not the release tag.

Bob's answer, as he typed it:

> 1,2,4,5,6 are new,  3 for rdii just menas the inflow was changed so that makes sense

Read plainly (Claude's reading, not Bob's words): findings 1, 2, 4, 5 and 6 were new to him. Finding 3 was not a surprise: halving the RDII changes the inflow, so the continuity error changing makes sense.

## Proof / from scratch
Claude's answer of 29 November 2026, in short (an AI-written passage, Claude's assessment, not Bob's):
- Nearly every app began from Bob's request, usually from someone else's post or a claim of his own; at that level the AI rarely raised anything new.
- The findings no request contained came during runs: the engine produced the number, Bob's testing rules said where to look, and the AI chose the variants, noticed the number was wrong and traced it to a line of code.
- Most such findings are still marked unconfirmed in the second brain.
- The same record holds the AI's errors: the first version of the SWMM QA Report Bench drew synthetic curves, which Bob caught; a session on 3 July 2026 reported a file "confirmed on disk" that did not exist; the lunch-remarks draft of 24 November 2026 added wording its sources did not support.
- Claude's verdict: "skilled tool with occasional insight" is fair, changed in one way: the insight shows up only when the work includes a run that can contradict what was expected.

How this note was made: Claude (Anthropic's AI model) typed it on the note template on 1 December 2026. The question and Bob's answer are copied as they appeared in the session. Bob has not yet read this file.

## Links
- [openswmm-workbench-findings-2026-11-30.md](./openswmm-workbench-findings-2026-11-30.md): findings from the next session, after this question was asked
