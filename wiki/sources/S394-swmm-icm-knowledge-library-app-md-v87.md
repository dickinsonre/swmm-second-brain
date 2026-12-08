---
title: "S394: SWMM & ICM Knowledge Library, app .md (artifact v87)"
type: source
raw: raw/apps/swmm-icm-knowledge-library-v87.md
kind: app-md
author: Robert Dickinson
published: 2026-11-20
ingested: 2026-12-01
tags: [apps, bob-record, search, linkedin, openswmm-org]
drafted_by: Claude (Anthropic), with the app
reviewed: 12/1/2026
superseded_by: S432
---
**What it is.** The technical summary of Bob's SWMM & ICM Knowledge Library, artifact v87 of 20 November 2026: one searchable HTML file of his published SWMM and ICM work. It replaces [S84](S84-swmm-icm-knowledge-library-app-md.md) (artifact v70, 14 November 2026) as the current source for the app. Raw file: [raw/apps/swmm-icm-knowledge-library-v87.md](../../raw/apps/swmm-icm-knowledge-library-v87.md).

**How it was written.** The app writes this file itself (`node appmd.mjs`). Its AI-use section: the one-file copy "was built with Claude, Anthropic's AI model, under the direction of Robert (Bob) Dickinson, who built the original Replit app and supplied its source export and images." Claude extracted the records, ported search, related content and catalog ranking, and "adds each LinkedIn item Robert sends after reading it in his browser"; "Summaries of added items are Claude's." It also says most summaries came from the Replit build and are AI-written.

**Claims worth keeping** (copied from the file)
- 10,151 records, in one HTML file of about 9.1 megabytes that needs no server (v70: 9,964 [S84](S84-swmm-icm-knowledge-library-app-md.md)).
- 7,277 of the 10,151 records (72 percent) are his 4,398 LinkedIn comments and 2,879 OpenSWMM.org threads, "the places where he answers other people".
- The collections, as the table gives them: newsletter editions 66, LinkedIn articles 163, LinkedIn posts 74 (v70: 71), reposts 97 (v70: 89), documents 20, app entries 454 (v70: 278; 15 featured, Replit 85, Lovable 5, Netlify 349), tools 45, GitHub repositories 243, gists 64, Blogspot posts 145, swmm5.org posts 1,327, Open-Source SWMM group posts 22.
- Parity with the original Replit code on the same data: 229 of 229 related-item lists, 30 of 30 rankings and 4,032 of 4,032 search scores agreed, "and the test found a fault in the original".
- Search by exact name: 2,797 of 2,797 titled records came back, lowest rank 10 (v70: 2,610 of 2,610). Timeline: 9,550 dated items (v70: 9,543).
- What is not unique, in its own words: "A searchable list of links is an old idea. Counting rare words for more is textbook retrieval, from Karen Spärck Jones in 1972."
- Complexity (HydroCouple organization = 100, meter-core.js 1.7.0, baseline HC-2026-11-10-h, 44 hand-written source files): index 57.8; Size 58.9, Structure 70.2, Test evidence 0.0, SWMM vocabulary 53.2.
- Changes from v71 to v87 (16 to 20 November 2026) add reposts and posts and resync the Netlify gallery with Bob's account. v83 removed six sites deleted from the account, among them walk-the-mesh; v86 has "Walk the Mesh back at walk-the-swmm6-2d-mesh", the address of [S388](S388-note-walk-the-mesh-address.md). v87 added a post in which Gemini, asked for the best source of SWMM6 information, "named the Australian Water School's Diving into Open-Source SWMM".

**Limits it states.** Most summaries are AI-written, and 38 articles added in November 2026 carry only their opening lines; links other than newsletter and article links have not been rechecked by a person; post dates come from the ID in the LinkedIn link; the 5 Timeline connections are suggestions, not confirmed by Robert; search finds words, not meaning. "Human review: none recorded for this build beyond Robert's own use of the page."

**Checked at ingest.** The twelve collections in the table sum to 2,720 (our arithmetic). With the 4,398 comments and 2,879 threads the file names, that is 9,997; the other 154 records are not itemized in this file. 7,277 / 10,151 is 71.7 percent, which the file rounds to 72. The 2,879 OpenSWMM.org threads match the thread count of the forum's own list [S09](S09-openswmm-thread-list.md); the 4,398 LinkedIn comments appear in no other source in this wiki. The swmm5.org count is unchanged at 1,327 (Q54 stands).

**Feeds:** [SWMM & ICM Knowledge Library (app)](../entities/swmm-icm-knowledge-library.md), [Robert Dickinson](../entities/robert-dickinson.md), [Bob Usefulness Index (app)](../entities/bob-usefulness-index.md), [Walk the Mesh (app)](../entities/walk-the-mesh.md).
