---
title: "S490: SWMM5 Lean Findings, the findings document (9 December 2026 text)"
type: source
raw: raw/notes/swmm5-lean-findings-docx-2026-12-12.md
kind: report
author: Robert Dickinson
published: 2026-12-12
ingested: 2026-12-23
coverage: partial
read: ["Summary", "What the proofs cover, and what they do not", "Progress", "Findings at a glance", "Evidence for each finding", "How to reproduce the priority findings", "Findings in detail: 36 to 32"]
tags: [lean, formal-proofs, swmm5, findings, verification]
drafted_by: Claude (Anthropic); the READMEs of the same repository say Claude did the work, and this document's own AI-use section is not read yet
reviewed: 2026-12-25
---
**What it is.** The document in which the SWMM5 Lean repository keeps its numbered findings in EPA SWMM 5.2.4, converted from Word. It opens "Updated 9 December 2026". Findings 1 to 36. Raw file: [raw/notes/swmm5-lean-findings-docx-2026-12-12.md](../../raw/notes/swmm5-lean-findings-docx-2026-12-12.md), 16,897 words.

**How it was written.** AI-drafted, as the repository's READMEs are [S448](S448-swmmdynwave-lean-readme.md). Nothing was rerun for this wiki.

**Read so far.** The front half of the document: the summary, the stage table, both finding tables, the reproduction table, and the detail on findings 36 to 32. The detail on the other 31 findings is not read yet.

**Claims worth keeping** (copied from the file)
- 185 theorems in SwmmDynwave, 78 in SwmmXsect and 68 in the RTK work. "The work has found thirty-six defects", and a check of the USEPA issue list "reproduced eighteen open engine bugs reported by others".
- What ties the Lean to the engine: "Nothing formal." The link is reading the source line by line and running each Lean function on inputs recorded from the compiled engine, or comparing whole-run results.
- "A tested patch is evidence that the fix closes this case. It is not a proof that it is safe everywhere."
- Of the 36, the evidence table marks 34 with a Lean proof, all but 4 and 26. It marks finding 3 "Read only" for engine reproduction.
- Finding 36, curve number infiltration (`infil.c` 966-976): with no evaporation, the second of two 150 mm storms six days apart infiltrates 0.00 mm, against 28.22 mm with the fix. CN 90, 5 mm depression storage. It is USEPA #206.
- Finding 35, custom ellipses (`xsect.c` 572-573, 600-601): 1.0 m high and 2.0 m wide gives a full flow of 4.44 m³/s stock and 6.16 m³/s fixed. The standard 1 : 1.56 proportion is right. It is USEPA #144.
- Finding 34, hotstart (`gwater.c` 452): a restart loses half a runoff step of groundwater inflow, −43.29 m³ at the outfall with a 15-minute wet step, 0.00 with both states carried.
- Finding 33, swales (`lidproc.c` 1125-1165): runoff continuity 0.000% at a 1-minute wet step, −203.249% at 5 minutes and −634.340% at 30 minutes. With the balanced outflow: −0.006%, −0.077% and −4.224%.
- Finding 32, a Type 3 pump curve that rises with head (`link.c` 1595-1607): an OWA EXTRAN deck goes from −220.034% to −0.106% flow routing continuity.
- Finding 24 is in `controls.c` 511, 1273 and 1405-1411. Finding 30 is in `treatmnt.c` and `qualrout.c` 137.

**Not covered, by its own list:** hotstart files, the report writer, the kinematic wave per-link Newton solve, flow dividers in Lean, snow redistribution, pollutant buildup and treatment, and the pavement, trench and green roof layers in Lean.

**Inside the file.** Its "not covered" list names hotstart files, while finding 34 is a hotstart finding marked proved in Lean and stage 8 lists hotstart as done in the engine, "not in Lean". The list looks older than the findings.

**Older than its own list.** By 14 December the repository had 40 findings [S471](S471-swmm5-xsect-lean-readme-2026-12-14.md). Findings 37 to 40 are not in this copy.

**Feeds:** [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md), [SwmmDynwave](../entities/swmmdynwave-lean.md), [Open questions](../open-questions.md).
