---
title: "OpenSWMM threads with Robert Dickinson, full text (held outside this repository)"
date: 2026-11-05
held_out: yes
file_name: "Open SWMM Threads with Robert Dickinson - Full Text.csv"
bytes: 20001359
sha256: d6e783efcb6dd6b0cd4c9a2e245a174f4ae867aefd061aef25a9d49288584805
held_by: Robert Dickinson (his computer and his Google Drive)
---
# OpenSWMM threads with Robert Dickinson, full text: the stub for a file held outside this repository

This file stands in `raw/` for a source that is not here. The source is a CSV of every post in every openswmm.org thread Robert (Bob) Dickinson posted in, 1995 to 2026. It holds other people's posts as well as his, so Bob keeps it off this public repository (his choice, recorded in [raw/notes/openswmm-export-digests-only-2026-12-23.md](../notes/openswmm-export-digests-only-2026-12-23.md)). The wiki carries digests with a link to each thread.

Written by Claude (Anthropic) on 23 December 2026 from the file Bob attached that day. The counts below were computed with `tools/openswmm.py stats`.

## The file

| | |
|---|---|
| Name | Open SWMM Threads with Robert Dickinson - Full Text.csv |
| Size | 20,001,359 bytes, UTF-8 with a byte-order mark |
| SHA-256 | d6e783efcb6dd6b0cd4c9a2e245a174f4ae867aefd061aef25a9d49288584805 |
| Last changed | 5 November 2026 (the date on the copy of the same name and size on Bob's Google Drive; that copy was not hashed) |
| Rows | 12,450, one per post |
| Columns | thread_id, thread_date, thread_title, thread_url, my_role_in_thread, post_number, post_id, author, post_type, is_robert_dickinson, post_text, attachments |

## What it holds

| Measure | Value |
|---|---|
| Threads | 2,879 |
| Threads whose page shows no posts | 7 (one row each, marked "(page shows no posts)") |
| Posts | 12,443 |
| Posts filed under Bob's name | 4,014 |
| Posts by other people | 8,429 |
| Threads Bob started | 135 |
| First and last thread date | 15 February 1995, 24 October 2026 |
| Characters of post text | 18,153,655, of which 3,768,869 are in posts filed under Bob's name |
| Posts longer than 32,767 characters | 41 (pasted input and report files; Excel cuts these cells short) |
| Attachments column | empty in every row |

## What to know before reading it

- A post has no date of its own. Every post carries the start date of its thread.
- `is_robert_dickinson` is the forum's own account name, not a signature. In the first 18 threads read, 2 of the 22 posts filed under Bob's name end with another person's signature.
- `post_type` is one of Answer, Question, Information, Example model, Possible bug, Feature request.
- Many posts carry the writer's address, telephone number and e-mail in a signature block. None of that goes into the wiki.

## How to read it

```
python3 tools/openswmm.py --file "PATH/Open SWMM Threads with Robert Dickinson - Full Text.csv" stats
python3 tools/openswmm.py --file PATH list --to 1999 --unread
python3 tools/openswmm.py --file PATH show 689 842
```

The tool checks the file against the SHA-256 above and writes nothing. An agent without the file cannot ingest from it.
