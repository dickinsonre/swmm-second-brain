---
title: "S460: swmm5-xsect-rattle, SWMM 5.2.4's circular lookup in Rattle with an AnTT spec checked bit for bit (README, commit da87355)"
type: source
raw: raw/notes/swmm5-xsect-rattle-readme-2026-12-19.md
kind: repo-readme
author: Robert Dickinson
published: 2026-12-19
ingested: 2026-12-19
tags: [formal-proofs, rattle, swmm5, cross-sections, verification]
drafted_by: Claude (Anthropic), Opus 5.5, per its AI-use section
reviewed: 2026-12-25
---
**What it is.** The README of SWMMBobSWMM6/swmm5-xsect-rattle at commit da87355 (19 December 2026). Step 1 of putting SWMM5 under Rattle: EPA SWMM 5.2.4's table `lookup()` in `src/solver/xsect.c`, the egg-shape slope routine `tabular_getdSdA()` and circular critical depth, ported to Rattle with a specification in AnTT checked against EPA's compiled C bit for bit. Raw file: [raw/notes/swmm5-xsect-rattle-readme-2026-12-19.md](../../raw/notes/swmm5-xsect-rattle-readme-2026-12-19.md).

**How it was written.** Its AI-use section: Claude (Anthropic, Opus 5.5) did most of the work at Robert Dickinson's direction: read the Rattle and AnTT documentation, wrote the port, the spec, the theorems and the C harness, built AnTT, ran the checks and mutation tests, and wrote the README. "An earlier version of this README misstated the case count (852 per table instead of 284) and presented the fault as new; both were corrected once the AI checked the counts and found CRASH-07." Bob chose the target. "Every 'checked' claim above comes from a run of the tools." Nothing was rerun for this wiki.

**Claims worth keeping** (copied from the file)
- Rattle is described as "Anthropic's verified Rust-like language, research preview released 17 December 2026"; AnTT is its specification and proof language.
- Checked by AnTT: the spec of EPA's `lookup()` and circular `xsect_getAofY`, in IEEE 754 binary64 operation for operation, gives EPA's 64 bits at 284 inputs on each of A_Circ, Y_Circ and R_Circ (852 cases), rechecked by AnTT's slow verified kernel. `lookup_guarded` gives the patched C's bits at 299 inputs per table (897 cases), including NaN, ±inf, negatives, -0.0, 10¹² and 5×10²⁷.
- `tabular_getdSdA()` on S_Egg: EPA's bits on 126 cases (six egg sizes, 0.5 to 10 ft), patched bits on 168. Circular critical depth: EPA's bits on 156 cases, patched on 168.
- **Not done.** The Rattle port, 10 functions with contracts, is written but not compiled: the compiler needs a 4 to 6 hour bootstrap on 12 cores and 32 GiB; the session had 2 cores and 7 GiB. The program-level proofs are not done. "So the spec is pinned to EPA's real behaviour. The port has not yet been proved to meet that spec."
- **The fault is CRASH-07** of Caleb Buahin's HydroCouple/swmm-code-review, reported to EPA through issue #235. `lookup()` has no check that its index `i = (int)(x / delta)` is at least 0. EPA's own `lookup()` on A_Circ: y/yFull −1 gives index −50 and reads 50 slots before the table; 10¹² and NaN give index −2147483648 and a segmentation fault. The same unchecked cast is in `tabular_getdSdA()` (line 1441) and `getYcritEnum()` (line 1651). OpenSWMM 6 guards its own `lookup()`; its `getYcrit()` and `tabular_getdSdA()` still convert unchecked values.
- The fix's two lines (`if ( !(x > 0.0) ) return table[0];`, `if ( x > 1.0 ) return table[nItems-1];`) match the patched C on all 897 cases; written `if ( x < 0.0 )`, which a NaN passes, the check fails on all three tables. On the 279 distinct ordinary inputs guarded and stock C give identical bits.
- For critical depth, bit agreement cannot show why the guard matters, because AnTT's `to_signed` is total while the C cast is undefined; `Domain.antt` proves EPA's cap returns NaN for a NaN estimate and CRASH-07's returns 0.97·yFull.
- Mutation tests: one result changed by one ulp, a regrouped product, and the low-end quadratic switched off are each rejected.

**Licence.** MIT. The two guard lines come from CRASH-07's patch (© 2026 HydroCouple Developers, Apache-2.0); EPA's copied source is public domain; Rattle and AnTT (© 2026 Anthropic PBC, Apache-2.0) are built against, not copied.

**Feeds:** [swmm5-xsect-rattle](../entities/swmm5-xsect-rattle.md), [swmm5-xsect-lean](../entities/swmm5-xsect-lean.md), [Conduit cross-sections](../concepts/conduit-cross-sections.md), [OpenSWMM 6 and HydroCouple](../entities/openswmm-6-and-hydrocouple.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
