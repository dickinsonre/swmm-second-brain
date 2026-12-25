---
title: "S491: SWMM6 Lean Findings, the findings document (15 December 2026 text, commit 6c6eba9)"
type: source
raw: raw/notes/swmm6-lean-findings-docx-2026-12-17.md
kind: report
author: Robert Dickinson
published: 2026-12-17
ingested: 2026-12-23
coverage: partial
read: ["Summary", "What the proofs cover, and what they do not", "Lean files", "The SWMM5 findings in SWMM6", "Findings at a glance (SWMM6 only)", "Rechecked at OpenSWMM 598b907f", "Rechecked at OpenSWMM 94c5bb9e", "Findings in detail: S6-1 to S6-7"]
tags: [lean, formal-proofs, swmm6, findings, surcharge, verification]
drafted_by: Claude (Anthropic); the README of the same repository says so, and this document's own AI-use section is not read yet
reviewed: 2026-12-25
---
**What it is.** `docs/SWMM6 Lean Findings.docx` from SWMMBobSWMM6/swmm6-lean at commit 6c6eba9 (17 December 2026), converted from Word with pandoc. It opens "Updated 15 December 2026, with rechecks against OpenSWMM swmm6_rel 94c5bb9e and 598b907f". Raw file: [raw/notes/swmm6-lean-findings-docx-2026-12-17.md](../../raw/notes/swmm6-lean-findings-docx-2026-12-17.md), about 18,200 words.

**How it was written.** AI-drafted, as its README is [S464](S464-swmm6-lean-readme.md). Nothing was rerun for this wiki.

**Read so far.** The summary, the scope, the file table, the table of SWMM5 findings in SWMM6, the table of SWMM6 findings, both rechecks, and the detail on S6-1 to S6-7. The rest is not read yet.

**Claims worth keeping** (copied from the file)
- "Of the 30 that apply, 24 carry over unchanged (three checked by reading the code only)". This is at commit ec9f139f of 9 December, before the changes in [S486](S486-note-openswmm-engine-lean-fixes.md).
- SWMM5 finding 1, the egg section factor: "Fixed (tables rebuilt, a19755b3, 27 November)". Lean `egg6_fixed`; "all 41 lookup tables pass the low-end test".
- SWMM5 finding 5, the slot area: fixed in October (CON-18, b4febca8). It changes results: a chain deck's J1 peak is 5.00 m in 5.2.4 and 5.53 m in SWMM6.
- SWMM5 finding 21, Hargreaves above the Arctic Circle: fixed. At 70°N, NaN in 5.2.4 and 0.058 ha-m in SWMM6.
- SWMM5 finding 19, the submerged bottom orifice: fixed only under SEMI_IMPLICIT. Flow reversals above 1 L/s in 6 h: 470 in both engines under EXPLICIT, 0 under SEMI_IMPLICIT.
- SWMM5 finding 7: the first variable step is fixed, later steps are not.
- S6-1: a chain of three 0.6 m pipes with a 0.9 m³/s peak, at a 20 s step. SLOT with EXPLICIT gives a 2.132 m³/s peak and +9.099% continuity; SLOT with SEMI_IMPLICIT gives 0.900 m³/s and −0.072%.
- S6-3: a chain that starts full. DYNAMIC_SLOT books 109 m³ after one step where the pipes hold 85 m³. Fixed upstream on 11 December.
- S6-6: SEMI_IMPLICIT also switches the orifice, weir and outlet laws, so a model switched for its node update gets those too.
- S6-8: of 259 corpus decks, DYNAMIC_SLOT takes 15 that run within 1% to above 10%, and repairs 3.
- S6-10's Newton-step patch, version 2, on 258 decks: under SLOT with EXPLICIT, 14 decks go from 10% or more to under 1%, and 3 go from under 1% to over 1%. Under SEMI_IMPLICIT the document calls it "a wash".
- S6-1 is fixed upstream for variable steps by "PR #245, William Katzenmeyer's limiter": SLOT EXPLICIT at 20 s goes from 4.628% to −0.077%. At a fixed 20 s step it is unchanged. See [floodproofs](../entities/floodproofs.md).

**Not covered, by its own list:** the TPA surcharge method, the finite-volume router, 2D, multispecies transport and the momentum coupling of virtual junctions.

**Inside the file.** The file table's theorem counts sum to 154 (our count), not the 172 it states (Q155).

**Feeds:** [swmm6-lean](../entities/swmm6-lean.md), [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [floodproofs](../entities/floodproofs.md), [Open questions](../open-questions.md).
