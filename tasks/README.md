# Tasks

One markdown file per task, `T####-slug.md`, on the template in `_TEMPLATE.md`. The rules for writing them are in `CLAUDE.md` under "Tasks and the board".

The Brain Board, live at https://brain-board-swmm.netlify.app, shows these files together with the wiki's open questions, the pages changed after Bob's review and the ingest backlog. Build its data with `python3 tools/board.py` (writes `board.json`) and the page with `python3 tools/board.py --html` (writes `build/brain-board.html`).

To change anything, tell the agent: "add a task: ...", "Q45 critical", "Mark T0003 done". The page itself never writes.
