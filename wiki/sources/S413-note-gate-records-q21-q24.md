---
title: "S413: note, the gate records settle Q21 and Q24 (Claude's check, 1 December 2026)"
type: source
raw: raw/notes/gate-records-q21-q24-2026-12-01.md
kind: note
author: Robert Dickinson
published: 2026-12-01
ingested: 2026-12-01
tags: [translation, verification, swmm5, swmm6]
drafted_by: Claude (Anthropic), from the committed gate records, at Bob's request
reviewed: 2026-12-25
---
**What it is.** A check of two open questions against the records committed in Bob's port repositories, made at his word ("go"). Nothing was run; the files were read at named commits. Raw file: [raw/notes/gate-records-q21-q24-2026-12-01.md](../../raw/notes/gate-records-q21-q24-2026-12-01.md).

**How it was written.** By Claude, copying counts, times and bytes from the files; the decoding of a hexadecimal double and of two byte strings is Claude's arithmetic. These are primary records, so they outrank the READMEs where the two differ.

**Claims worth keeping** (from the records)
- swmm6-python at bd1478460f, `gate/evidence/py2.json`: 413 runs, 412 passed; `EPA/72_H&H_Elements(2).inp` did not finish (7,000.104 s). `Hydrology/SCANLON.inp` passed at 4,056.341 s.
- Same commit, `gate/evidence/py_x2.json`: 452 extra decks, 450 passed; `legacy_small.inp` (7,000.716 s) and `refactored_small.inp` (7,000.575 s) did not finish. The 7,000 s limit covered the extra decks too.
- swmm5-pascal (9f11c2f073), swmm5-zig (5d5c405654) and swmm5-ruby (0c979068bf): each `crtcheck_result.txt` has one difference, `f %#g arg=412e847f00000000`; the argument decodes to 999999.5; glibc wrote `1.e+06`, the runtime `1.00000e+06`; 1,082,106 `%f` cases, 1 differ.

**Against the wiki.** The Pascal and Zig READMEs give the case as 999999.75 ([S43](S43-swmm5-pascal-readme.md), [S44](S44-swmm5-zig-readme.md)); the records give 999999.5, as the Ruby README does ([S45](S45-swmm5-ruby-readme.md)). The Python README leaves the extra decks' limit unstated ([S28](S28-swmm6-python-readme.md)); the records show 7,000 s, as the Ruby README says ([S35](S35-swmm6-ruby-readme.md)). Not explained by the record: `1.e+06` is not what `%#g` at its default precision prints for 999999.5.

**Feeds:** [Open questions](../open-questions.md) (Q21, Q24), [S28](S28-swmm6-python-readme.md), [S35](S35-swmm6-ruby-readme.md), [S43](S43-swmm5-pascal-readme.md), [S44](S44-swmm5-zig-readme.md).
