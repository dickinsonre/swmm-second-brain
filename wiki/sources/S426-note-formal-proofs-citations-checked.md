---
title: "S426: note, the formal-proofs answer checked: Lean findings rerun on the v5.2.4 tag, eight citations read (5 December 2026)"
type: source
raw: raw/notes/formal-proofs-citations-checked-2026-12-05.md
kind: note
author: Robert Dickinson
published: 2026-12-05
ingested: 2026-12-05
tags: [swmm5, cross-sections, verification, formal-proofs, ai, run]
drafted_by: Claude (Anthropic), from files, runs and pages it read at Bob's request
reviewed: 2026-12-25
---
**What it is.** The record of a check of the Claude answer in [S427](S427-note-formal-proofs-claude-answer.md), made at Bob's word "EXPAND THIS FOR MY SECOND BRAIN": the Lean repository against the EPA source, the engine findings rerun, and each outside citation read. Raw file: [raw/notes/formal-proofs-citations-checked-2026-12-05.md](../../raw/notes/formal-proofs-citations-checked-2026-12-05.md).

**How it was written.** By Claude (Anthropic, Opus 5.5). Two sections copy command output, two hold its own arithmetic, and the citation table copies what web pages and search results said, read through a web tool's summaries rather than the full papers. It ran one probe program and five small models; no model of Bob's.

**Claims worth keeping** (from the runs and files)
- The Lean proofs were not rebuilt: the proxy refused the Lean 4.24.0 toolchain download (HTTP 403). Theorem declarations counted by grep: 31, 35 and 12, 78 in all.
- Commit `07c371f` (2025-02-23) descends from the v5.2.4 tag (`7952ca8`, 2023-10-10). In `src/solver/` they differ only in `CMakeLists.txt`, `hotstart.c` and `statsrpt.c`; `xsect.c`, `xsect.dat` and `swmm5.c` are identical, with the quoted lines at the quoted numbers.
- Table peaks read from `xsect.dat`: egg 1.06517 at index 48, horseshoe 1.07694 at 48, semi-elliptical 1.05 at 49 (entry 48 = 1.04543), catenary 1.05 at both 48 and 49. Against the `sMax` multipliers: 0.016 % low, 0.0056 % high, 0.48 % low (Claude's arithmetic).
- The egg jump by hand: slope factor -151/200000, positive from A/Afull 0.0040756, value 6.0115e-4 there (Claude's arithmetic).
- Probe built on the v5.2.4 tag (gcc 13.3.0, `-O2`, fortify off): S/Sfull 6.011470971500e-04 at A/Afull 0.0040755735 and 1.915519392409e-12 at 0.0040755736; 5.9e-4 at 0.004 and 4.28125e-5 at 0.005.
- Five rect-triangular models on the v5.2.4 tag (one 400 ft conduit, 1 cfs, dynamic wave): triangle heights 0.5, 1.0 and 1.5 ft run with no WARNING line and Full Area 1.50, 1.00 and 0.50 ft2; at 1.5 ft, Max/Full Flow 1.54; heights 2.0 and 3.0 ft stop with ERROR 119. The `realpath` abort was not rerun.
- Citations confirmed: the 1,403-program specification study (arXiv 2610.32053); the WarpX and Smilei errors missed by energy checks (arXiv 2611.23319); 59 of 60 Astlingen tasks, 98.3 %, for the best of three models; an MCP server for SWMM at HIC 2026; Agentic SWMM's deterministic engine runs. Not confirmed: the supervisor and three agents (IWA), the Lean numerical-methods library, the Substack essay. "Ramanujan's Pipe" is named on no page of this wiki.

**Feeds:** [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md), [AI agents that drive SWMM](../concepts/ai-agents-that-drive-swmm.md), [Open questions](../open-questions.md) (Q133, Q134).
