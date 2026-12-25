# Schema: how this wiki is kept

This file tells an AI agent (Claude Code, a Claude chat with the repo attached, or any other) how to maintain this repository. Read it before doing anything here. Bob and the agent change it together when a rule stops working; every change gets a line in `log.md`.

The pattern is Andrej Karpathy's LLM wiki (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): sources are compiled once into linked pages and kept current, so a question is answered from the pages and not from a fresh search of the sources.

**Purpose (Bob, 16 November 2026).** The wiki is for comparing models, not for writing: the simulations are the point. Most raw files are technical summaries drafted by an AI on purpose, one per app or run. `drafted_by:` records that for disclosure; it is not a fault to fix. What matters about a claim is whether a run backs it. Bob dogfoods his apps: he tests them himself, with fifty years of testing behind him (S187).

## The three layers

| Layer | Where | Who writes it | Rule |
|---|---|---|---|
| Raw sources | `raw/` | Bob adds files | Never edited. Never deleted. `raw/MANIFEST.csv` records a SHA-256 per file. |
| Wiki | `wiki/`, `index.md`, `log.md` | The agent | Rewritten freely. Every claim cites a source page. |
| Schema | `CLAUDE.md` (this file) | Bob and the agent | Short. Rules that have earned their place. |

```
raw/
  apps/        the .md that ships with each app (see the app-md skill)
  linkedin/    published LinkedIn articles, converted by tools/li2md.py
  openswmm/    exports and tallies from openswmm.org; the full-text export is held outside, with a stub here (see openswmm/_SOURCE.md)
  swmm5org/    swmm5.org pages and fact sheets
  notes/       build notes, registers, Bob's own words as Template A notes (copy notes/_TEMPLATE_A.md)
  swmm-brain/  the six files of the earlier dickinsonre/swmm-brain repository, as of its last commit
  ports/       READMEs of the SWMM5 and SWMM6 language-translation repositories, named by last-commit date
  manuals/     EPA, USGS and FHWA reports and the SWMM 4.4 block documentation (see manuals/_SOURCE.md)
  talks/       transcripts of talks and webinars Bob gave, as supplied, with a short header
  press/       press releases and announcements about Bob's work, as supplied
  papers/      journal papers by others, open access, added with Bob's say (see papers/_SOURCE.md)
  MANIFEST.csv one row per raw file: hash, status (ingested or queued), source page
wiki/
  sources/     one page per ingested raw file, named S<nn>-<slug>.md
  concepts/    one page per idea, method, question or recurring problem
  entities/    one page per program, engine, app, site, organization or person
  start-here.md     for a new reader: how to read a claim, four first tasks, where the working materials are
  overview.md       the current synthesis, by Bob's six publishing themes
  open-questions.md contradictions, doubtful numbers and gaps, as a checklist
  app-table.md      every app with a summary in raw/apps/, one row each; written by tools/apps.py, never by hand
  engine-register.md, engine-repositories.md
                    every WebAssembly engine file and every engine repository; written by tools/engines.py, never by hand
tasks/         one markdown file per task, T####-slug.md (copy tasks/_TEMPLATE.md); see Tasks and the board
board.json     what the Brain Board shows; written by tools/board.py, never by hand
apps.csv       the app table with all its columns; written by tools/apps.py, never by hand
engines.csv    the engine register with full hashes; written by tools/engines.py, never by hand
index.md       catalog of every wiki page, one line each. Read this first.
BUILD.md       Bob's build rules for his apps, for any AI rebuilding one; tools/pack.py <app> writes a rebuild pack to build/packs/
log.md         append-only record of every ingest, query and lint
tools/         manifest.py, apps.py, engines.py (with engine_links.tsv, engine_notes.tsv, engine_scan.json), pack.py, lint.py, search.py (with aliases.tsv), triage.py, drift.py, state.py, openswmm.py (reads the held-out forum export), li2md.py (standard library, bs4 and pandoc for li2md);
               build_app.py and build_app_docx.js build the reader app into build/ (markdown package; docx and rsvg-convert)
               ontology.py builds the Relations tables into ontology/ (standard library; --check needs rdflib)
ONTOLOGY.md    the vocabulary of typed relations (draft); ontology/ holds what ontology.py builds
```

## Page rules

Every wiki page starts with front matter. `tools/lint.py` checks it.

```yaml
---
title: Preissmann slot and surcharge
type: concept            # source | concept | entity | synthesis
updated: 2026-11-14
sources: [S04, S20, S22] # source pages this page draws on (not for type: source)
tags: [hydraulics, swmm5, icm]
reviewed: no             # no until Bob has read the page; then the date he read it
---
```

A source page has `raw:` (the path of its raw file), `ingested:` (date), `kind:`, `published:` and `author:` in place of `updated:` and `sources:`. It may have `drafted_by:`, naming who drafted the raw file's text when its "How it was written" says so: an AI by name first (`Claude (Anthropic), ...`, `ChatGPT (OpenAI), ...`, `Replit Agent (an AI), ...`, `an AI (not named), ...`), `Robert Dickinson (his words, typed in by Claude)`, or `unknown; ...` when the page can only say what the text reads like. The line restates the page's own text, so adding or correcting it is not a change after review (Bob, 16 November 2026). The tools count a source as AI-drafted when the line begins with an AI's name.

When the agent changes a page that Bob has already reviewed, it keeps his `reviewed:` date, adds the new text in a paragraph headed "Added <date>", and adds a front matter line `changed_after_review: "<date>: <what changed>"`. `tools/lint.py` lists such pages. When Bob has read the addition he deletes that line and, if he likes, moves the `reviewed:` date forward.

1. **Every claim cites.** A sentence that states a fact ends with a link to the source page it came from, written `[S20](../sources/S20-...md)`. A fact found in no source does not go in. If general knowledge is needed to make a page readable, put it in a section headed "Not in the sources" and say so.
2. **Numbers are copied, not rounded or improved.** Give the value, the unit, and what it was measured on. Where the source is metric, give US customary first and the source's figure in parentheses, and mark the conversion as ours.
3. **Sources disagree: say so.** Do not pick a winner silently. State both, cite both, and add a line to `wiki/open-questions.md`. If one source is a primary document (a program listing, an EPA update log, a test run) and the other is a recollection or an AI-written passage, say which is which.
4. **Mark AI-written text inside a source.** Many of Bob's articles carry passages written by ChatGPT or Claude, and say so. The source page records this under "How it was written". A claim that rests only on such a passage is cited as usual and flagged "AI-written passage, not checked against the code".
5. **Status words.** Use the source's own status for a finding (`unconfirmed`, `confirmed`, `fixed`, `disproven`). Never upgrade one. Only a rerun or Bob upgrades a status.
6. **One subject, one page.** Before making a page, check `index.md` for an existing one under another name. Link the first mention of every other page's subject.
7. **Links are plain relative markdown links**, so they work on GitHub and in Obsidian. No wikilinks.
8. **House style.** Facts in short sentences. No em dashes. No adjectives doing the work of numbers. US customary units. Credit people and projects by name. AI is never an author: source pages name the human author, and `reviewed:` says whether Bob has read the wiki page.
9. **People.** Entity pages for people hold what the person has published or done in public, professionally. Nothing about health, family, money or private life goes into the wiki, even when a raw source mentions it. Two rulings from Bob (15 November 2026): his age may be given where it is the point of the sentence; the names of his family members never appear, in `wiki/` or in anything the agent adds to `raw/`.
10. **Length.** A concept or entity page fits on one or two screens. When a page passes about 600 words, split it.
11. **Relations (draft, optional).** A page may end with a `**Relations**` table that states, as typed relations between term IDs, what the page already says with citations. The vocabulary and the rules are in `ONTOLOGY.md`. Every row cites a source, like any claim. Conditions, test cases and what backs a claim (`verification: run`, `pending` or `documented`) go on the row as qualifiers, so a query can read them. `tools/lint.py` checks the tables, including what each relation may connect.

## App summaries and versions (`raw/apps/`)

Every app Bob builds ships with a technical summary, `APPNAME.md`. That file is the app's source here.

1. **One file per released version**, named `<app file name without .html>-v<version>.md`, for example `one-swmm-v0.3.0.md`. Files added before this rule keep the names they have.
2. **Add a version when it ships** (deployed, or delivered as final), not after every build. Ten builds in a day are one file: the last.
3. **Never overwrite.** Uploading new content under an existing name edits a raw file; `tools/lint.py` reports it as an error.
4. `tools/manifest.py` groups summaries by the `file:` line of their front matter and orders them by `date:` and `version:`. The newest is the current one. The `file:` line is the app's own identifier: the name of its .html file, or for a Lovable or Replit app (where every page is `index.html`) the project's own site name. Two summaries that share a `file:` line but differ in `name:` are treated as two apps, and the tool prints a note. An older one that was never ingested gets status `superseded` and is not ingested. A file byte-identical to another gets status `duplicate` and is skipped.
5. **When a newer version of an already ingested app arrives:** write a new source page for it; add `superseded_by: S<nn>` to the old source page's front matter and leave the rest of that page alone; update the app's entity page and every page that cites a number the new version changed, citing the new source.
6. **When an app ships no summary** and Bob asks for one, the agent may write it from the app's published page. Such a file carries `written_from:` in its front matter, says in its body that nothing was rerun, and its source page opens "How it was written" with that fact. It stays an open question until Bob has read it.
7. **Engine files.** An app that runs a WebAssembly engine names it on its `engines:` line with `wasm_sha256:` and the engine's home repository. `tools/engines.py` ties app, engine and repository by that hash. When a summary gives the hash only in words, add a line with the exact quotation to `tools/engine_links.tsv`; when it gives only the engine's origin, hash the file there and say so in that line's evidence column; a better name or a check goes in `tools/engine_notes.tsv` with its source page. On a refresh run `python3 tools/engines.py --scan`: it reads GitHub again and prints new, changed and removed engine files. Private repositories are never listed. `python3 tools/test_engines.py` must pass.

## Long documents (`raw/manuals/` and anything over about 15,000 words)

A manual is read and ingested a chapter at a time, not in one sitting.

1. One source page per document. Its front matter carries `coverage: partial` and `read: [...]`, the list of chapters or sections read in full so far.
2. Claims in the wiki come only from the parts listed in `read:`. Each later ingest of the same document adds to `read:`, to the source page's claims and to the pages they touch; when every chapter is read, `coverage:` becomes `full`.
3. These are primary documents. Where one contradicts an article or a recollection, say so, cite both, and tick the open question with the manual named as what settled it.
4. The markdown in `raw/manuals/` lost most of its equations in conversion. Do not copy an equation from it into the wiki without checking the PDF; describe the equation in words and cite the section.
5. Third-party books, theses and vendor documentation do not go into `raw/` without Bob's say, even when a copy sits in another repository of his.

## Sources held outside the repository (`*.held-out.md`)

Some sources hold other people's text in bulk, and Bob keeps them off this public repository. The first is the OpenSWMM full-text export (Bob, 23 December 2026, S495).

1. What stands in `raw/` is a stub, `<name>.held-out.md`, with the real file's name, size, SHA-256 and counts, and who holds it. The stub is what `raw:` names and what the manifest hashes.
2. The source page follows the long-document rules: `coverage: partial` and `read: [...]`, here the forum thread ids read in full. Claims come only from threads in `read:`, and each carries the thread's link.
3. Other people's posts are digested, never copied: the poster's name, the thread's date and link, and at most a few of their own words. Addresses, telephone numbers and e-mail addresses in a post never go into the wiki. Bob's own posts may be quoted. A post filed under Bob's account but signed by someone else is credited to the signer.
4. `python3 tools/openswmm.py --file PATH` reads the export (`stats`, `list --unread`, `show ID`, `grep`), checks it against the stub's SHA-256 and writes nothing. An agent without the file ingests nothing from it and says so.

## The three operations

### Ingest

Bob says "ingest" with a file, a folder, or "the next batch".

1. Run `python3 tools/manifest.py`. Pick sources with status `queued`. One at a time is best; a batch of ten to twenty on one theme is the limit.
2. Read the whole source. Do not ingest from a title or a summary.
3. Write `wiki/sources/S<nn>-<slug>.md` (next free number): what it is, how it was written, the claims worth keeping (each one a checkable sentence with its numbers), which wiki pages it feeds.
4. Update every concept and entity page the source touches, and create the ones it needs. One source usually touches five to fifteen pages. Set `updated:` and add the source to `sources:`.
5. Where the new source contradicts a page, apply page rule 3.
6. Update `wiki/overview.md` if the synthesis moved.
7. Update `index.md`. Append to `log.md`.
8. Run `python3 tools/manifest.py`, `python3 tools/apps.py` (it rewrites the app table), `python3 tools/engines.py` (it rewrites the engine register), `python3 tools/state.py` (it rewrites the counts in `README.md` and `index.md`) and `python3 tools/lint.py`. Fix every error before stopping. Then run `python3 tools/ontology.py`, then `python3 tools/build_app.py` (and `node tools/build_app_docx.js`) and republish the reader app. Last, run `python3 tools/board.py` so the Brain Board shows the new state.
9. Tell Bob in a few lines: what was ingested, pages created and changed, and any contradiction found.

### Query

Bob asks a question.

1. Read `index.md`, then the pages it points to. Use `python3 tools/search.py "words"` when the index is not enough. Go to `raw/` only to check a quotation or a number.
2. Answer with citations to wiki pages and through them to sources. If the wiki cannot answer, say so and name the queued raw files most likely to hold the answer (`tools/search.py --raw`).
3. If the answer is worth keeping (a comparison, a list, a new connection), file it as a page and link it from the pages it draws on. Append to `log.md`.

### Lint

Bob says "lint", or after every third ingest.

1. Run `python3 tools/lint.py`: broken links, missing front matter, uncited pages, orphans, changed raw files, pages missing from the index.
2. Then read for what a script cannot see: claims that two pages state differently; claims a newer source has overtaken; subjects named on three or more pages with no page of their own; numbers with no unit or no source; pages that have grown past their subject.
3. Check arithmetic in the sources where it can be checked (dates, ratios, sums) and record what does not add up.
4. Write every finding into `wiki/open-questions.md` as `- [ ]` items. Tick an item only when a source or Bob settles it, and say which.
5. Append to `log.md`.

## Three templates: who wrote it

Every file says who wrote it and how far to trust it (Bob, 1 December 2026, from the "Second Brain 101" deck, Network School Astana, 5 November 2026). The repository already keeps the three apart; these are the names to use.

| Template | What it is | Where it lives | The rule |
|---|---|---|---|
| **A** Bob's original thinking | Dictations, brain dumps, instructions, half-formed ideas, answers to open questions | `raw/notes/`, on `_TEMPLATE_A.md` | Kept verbatim under `## Original Text`. Never paraphrased, never corrected. The agent fills the other sections and says it did. |
| **B** Others' content | Papers, manuals, forum exports, posts, quotes, other people's code notes | `raw/papers/`, `raw/manuals/`, `raw/openswmm/`, and quotes inside A notes | Always attributed: author, where published, date, link, license, and Bob's say to add it, in the folder's `_SOURCE.md`. Never passed off as Bob's. |
| **C** AI synthesis | Wiki pages, source digests, summaries the agent writes from A and B | `wiki/`, `index.md`; app summaries in `raw/apps/` with `drafted_by:` | Marked as synthesis. `reviewed:` says whether Bob has read it; `drafted_by:` says which AI drafted a raw file. Every claim cites the A or B file it rests on. |

Rules that follow from the table:

1. When Bob dictates or says "capture this", the agent writes a Template A note in the same turn, his words untouched, and ingests it as usual.
2. A wiki sentence that rests only on a Template C passage (an AI-drafted raw file) is flagged as such (page rule 4).
3. Nothing moves from C to A. An idea the agent proposed becomes Bob's only when he says it in his own words, and then the A note quotes him.

## Modes: what Bob asks, and where it goes

Four kinds of request come in. Route each one before doing anything.

| Bob says something like | Mode | What the agent does |
|---|---|---|
| "What does the wiki say about X", "read this paper", a link | Ask about an article or paper | Query; if the thing is new, add it to `raw/` and ingest |
| "Capture this", a dictation, an idea in passing | Capture a thought | Template A note in `raw/notes/`, then ingest |
| "What should I work on?" | Plan | Run `python3 tools/board.py`; answer from the top of Ranked and the stale items waiting on Bob; offer to sort the Not sorted questions |
| "Write this in my voice" | Write | Draft from his A notes and published posts (his own words), never from wiki synthesis; Bob's voice pipeline and judge are kept outside this repository |

**Context tiers.** Load the lowest tier that answers, and climb only when it does not:

- Tier 0: this file.
- Tier 1: `index.md` and `board.json`.
- Tier 2: the wiki pages the index points to.
- Tier 2-voice: Template A notes and Bob's own published articles, for writing in his voice.
- Tier 3: the raw sources, to check a quotation or a number.
- Tier 4: outside the repository (the web, other repositories), said so in the answer.

## Tasks and the board

The Brain Board (`tools/board.py`, page `build/brain-board.html`) shows what is open and whose move it is. It reads four places: `tasks/`, the unticked lines of `wiki/open-questions.md`, pages with `changed_after_review`, and `queued` rows of `raw/MANIFEST.csv`. Only work that lives nowhere else gets a task file. This repository is public, and so are the tasks (Bob, 1 December 2026).

1. **Add a task** when Bob says "add a task", "todo" or "remind me to" about work in or around this repository: copy `tasks/_TEMPLATE.md` to the next free `T####-slug.md`. `title` starts with a verb. `list` is `critical`, `should`, `nice` or `unsorted` (Bob's word, or `unsorted` if he gave none). `waiting_on` is `bob`, `agent` or `none`.
2. **Sort a question** when Bob says "Q45 critical": write a task with `question: Q45`, the list he named, and the question's first sentence as its title. The question then leaves Not sorted. Do not edit the question.
3. **When the agent is blocked** on Bob, it adds a line to `wiki/open-questions.md` that says "Bob to ..." (the board counts that wording as waiting on him), or sets `waiting_on: bob` on the task. It does not guess past the block.
4. **Every change to a task** sets `updated:` to today and adds a dated note at the bottom of the file. "Mark T0003 done" sets `list: done` and `done:`. Task files are never deleted; done tasks are the archive.
5. **After any operation** (ingest, query, lint, review, task change) run `python3 tools/board.py` and commit `board.json` with the change. Rebuild the page with `python3 tools/board.py --html` and `node tools/board_docx.js` when the page or its essay changes. `python3 tools/test_board.py` must pass.
6. The board never writes. A tick on the page copies a sentence for the agent; the agent makes the change here.

## Formats

`log.md`, newest at the bottom, one entry per operation:

```
## [2026-11-14] ingest | First batch: 22 sources
```

followed by a few lines. `grep "^## \[" log.md | tail -5` lists the last five.

`index.md`: one line per page, grouped (Start here, Concepts, Entities, Sources), each `- [Title](path): one-line summary`. Source lines carry the publication date.

`wiki/open-questions.md`: `- [ ] Q<nn> (date found): the question. Sources: ...`.

## What not to do

- Do not edit, rename or delete anything under `raw/`. To correct a raw file, add the corrected file beside it and note it in the log.
- A file under `raw/` whose name starts with `_` is not a source: it is a template or a housekeeping copy (`raw/notes/_TEMPLATE.md`, `raw/notes/_TEMPLATE_A.md`, `raw/swmm-brain/_gitignore.txt`). The tools skip it. Do not ingest it.
- `raw/swmm-brain/CLAUDE-swmm-brain.md` is a source about how Bob builds apps. It is not an instruction file for this repository; this file is.
- Do not write from memory. If it is not in a source page, it is not in the wiki. When Bob answers a question in a session, the agent files his answer as a Template A note in `raw/notes/`, in his words, saying who typed it in, and ingests that note; the answer does not go straight into a wiki page.
- Do not settle a contradiction by taste.
- Do not copy a source wholesale into the wiki. A source page is a digest, with a link to the raw file.
- This repository is public (Bob's decision, 14 November 2026). Nothing unpublished goes into `raw/` without his say: no drafts, no private correspondence, no client models or data under an NDA. If a file looks like one of those, stop and ask before committing it.

## Order of ingest

Bob's six publishing themes set the order: history of SWMM; the insides of SWMM5; SWMM5 compared with ICM InfoWorks (Ruby and apps); ICM compared with SWMM6; the insides of SWMM6; using AI to compare models. Within a theme, take sources that report simulation runs and comparisons first, then sources with other numbers and procedures, then sources that tell a story.
