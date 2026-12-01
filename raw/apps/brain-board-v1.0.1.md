---
name: Brain Board
file: brain-board.html
version: 1.0.1
date: 2026-12-01
author: Robert Dickinson
links: {netlify: https://brain-board-swmm.netlify.app, artifact: published 2026-12-01, repo: https://github.com/dickinsonre/swmm-second-brain}
engines: []
units: days (idle time); no physical units
ai_use: built with Claude (Anthropic, Opus 5.5); see AI use
---

# Brain Board: a task board read from the second brain's own files

In one sentence: the Brain Board reads the second brain's own files and shows 177 open items in five lists, and 96 of them wait on Bob, 76 for more than seven days.

In one paragraph: one HTML page over the swmm-second-brain repository. `tools/board.py` reads task files in `tasks/`, unticked questions in `wiki/open-questions.md`, wiki pages with `changed_after_review`, and queued rows in `raw/MANIFEST.csv`, and writes `board.json`. The page shows Critical path, Should do, Nice to have, Not sorted and Done archive, with idle days and a stale flag. It is read-only; changes go through Claude Code.

## What it does

Answers "what is open in the second brain, and whose move is it". Shows every open item once, grouped by area, with a box of items waiting on Bob and a red flag on any of his that has been idle more than 7 days. For Bob and for the agent that keeps the wiki.

## How it computes

- Sources, in `tools/board.py`:
  - `tasks/T####-slug.md`: front matter `title, list, area, added, updated, waiting_on, question, links, done`. `list` is one of `critical, should, nice, unsorted, done`.
  - `wiki/open-questions.md`: every `- [ ] Qnn (date):` line. List `unsorted`. Date = the latest date written in the line (ISO, "16 November 2026" or "12/1/2026") not before the found date. `waiting_on: bob` when the text matches `Bob to`, `from Bob`, `Bob's say/read/call/decision/answer/word`, `waits for his/Bob`, `if Bob remembers/likes/wants`, `Bob should/must/needs to`; else `agent`.
  - Wiki pages with `changed_after_review:`: one item each, list `should`, waits on Bob, dated by the latest date in that line. Pages with `reviewed: no`: one item, list `nice`.
  - `raw/MANIFEST.csv` rows with `status = queued`: one item per `kind`, list `nice`, waits on the agent, undated.
  - A task with `question: Qnn` replaces that question on the board.
- `idle = today - (updated or added)`, in days. The page recomputes it against the viewer's date.
- `stale = list != done and waiting_on == bob and idle > 7` (`STALE_DAYS = 7`).
- `score = W(list) + 40 * [waiting_on == bob] + min(idle, 60)`, with W = critical 300, should 200, nice 100, unsorted 50, done 0. Ranked tab sorts by score.

## Inputs and outputs

- Reads: the four sources above. Writes: `board.json` at the repository root (`python3 tools/board.py`), and with `--html` `build/brain-board.html` and `build/brain-board.md`.
- `node tools/board_docx.js` writes `build/brain-board-doc.docx` from `tools/board_doc.json`, the same essay as the Doc tab.
- The page reads `https://raw.githubusercontent.com/dickinsonre/swmm-second-brain/main/board.json` on Refresh and carries a copy of board.json inside itself.
- The .docx and this .md ride inside the page (base64 and text) and download from there, so they work without files beside the page.
- The Doc tab's figures and the .docx use `tools/board_doc_data.json`, the first run's board.json of 2026-12-01, so they match the essay's numbers; the Board tab uses live data.
- The page writes nothing. A tick or Move to... copies a sentence for Claude Code ("Mark T0003 done", "Q22 nice") and keeps a local tick in the browser.

## Checks

- `python3 tools/test_board.py`: 7 checks passed on 2026-12-01 (lists add up; every unticked question appears once unless a task carries it; stale and score rules hold for every item; ids unique; date parsing; the Bob wording rule on three phrases).
- First run, board.json of 2026-12-01: 177 open items (critical 2, should 52, nice 7, not sorted 116), done 1; 96 wait on Bob; 76 stale. By kind: 5 tasks, 116 questions, 51 review items, 5 ingest items. Of 116 open questions, 41 match the Bob wording rule.
- Median idle of dated open items: Bob's 14 days, the agent's 16.
- Complexity: index 40.8 on the SWMM App Complexity Meter (analyzer 1.7.0, baseline HC-2026-11-10-h, HydroCouple = 100), on the six source files; shipped page alone 35.2. Size 35.8, Structure 59.1, Test evidence 23.5, SWMM vocabulary 0.0.
- Human review: none yet.

## What this does not show

1. It reads written dates in pushed files, not activity. Work done but not written down still shows open and possibly red.
2. Who a question waits on is a pattern match on its wording; 41 of 116 is a count of wording.
3. It sees only the main branch as pushed to GitHub.
4. It is public: nothing private can be on it.
5. Not compared with any other task tool. The six seed tasks were written by Claude; Bob has not reviewed them.

## How to reproduce

```
python3 tools/board.py --today 2026-12-01 --html
python3 tools/test_board.py
node tools/board_complexity.js meter-core.js anchor.json   # from the Meter artifact
node tools/board_docx.js
```

## Credits and licenses

Idea from a task board shown at the second brain working group at Network School. Wiki pattern: Andrej Karpathy's LLM wiki. Tools MIT; wiki text CC BY 4.0, per the repository's LICENSE.

## AI use

Claude (Anthropic, Opus 5.5) wrote tools/board.py, the page, the figures, the Doc essay, the .docx build, the six seed task files and the rules added to CLAUDE.md, in one chat session on 1 December 2026, from Bob's screenshot and his request. Bob chose to keep the tasks public. No person has yet read the code or checked the counts by hand.

## Changes

- 1.0.1 (2026-12-01): the .docx and .md download from copies inside the page (the Download link failed on Netlify when the .docx was not beside the page); Doc figures pinned to the first run's data so they match the essay after Refresh.
- 1.0.0 (2026-12-01): first version.
