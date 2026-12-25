---
title: "swmm5-xsect-rattle (SWMM 5.2.4's cross-section lookup in Rattle)"
type: entity
updated: 2026-12-19
sources: [S460]
tags: [formal-proofs, rattle, swmm5, cross-sections, repositories]
reviewed: 2026-12-25
---
SWMMBobSWMM6/swmm5-xsect-rattle is step 1 of putting SWMM5 under Rattle, which its README describes as Anthropic's verified Rust-like language, released as a research preview on 17 December 2026 [S460](../sources/S460-swmm5-xsect-rattle-readme.md). It ports EPA SWMM 5.2.4's table `lookup()`, the egg-shape slope routine and circular critical depth, and writes a specification of each in AnTT, Rattle's proof language [S460](../sources/S460-swmm5-xsect-rattle-readme.md). The README says Claude (Opus 5.5) did most of the work at Bob's direction, and that every "checked" claim comes from a run of the tools [S460](../sources/S460-swmm5-xsect-rattle-readme.md).

**Where it stands on 19 December 2026** [S460](../sources/S460-swmm5-xsect-rattle-readme.md)

| Piece | Status |
|---|---|
| The spec gives EPA's compiled bits: 852 lookup cases, 126 egg-slope cases, 156 critical-depth cases | checked by AnTT |
| The guarded spec gives the patched C's bits, NaN and infinities included | checked by AnTT |
| The Rattle port, 10 functions with contracts | written, not compiled; the compiler needs a 12-core, 32 GiB machine |
| Proofs that the port meets the spec | not done |

**The fault it rests on.** EPA's `lookup()` does not check that its table index is at least 0. A NaN or a very large depth ratio gives index −2147483648 and a segmentation fault; −1 reads 50 slots before the table [S460](../sources/S460-swmm5-xsect-rattle-readme.md). This is CRASH-07 of Caleb Buahin's swmm-code-review, reported to EPA through issue #235, with a two-line fix [S460](../sources/S460-swmm5-xsect-rattle-readme.md). Rattle adds a second route to it: the port's cast will not compile until the code proves the value is whole and fits [S460](../sources/S460-swmm5-xsect-rattle-readme.md). The README's first version presented the fault as new and misstated a case count; both were corrected when Claude found CRASH-07 [S460](../sources/S460-swmm5-xsect-rattle-readme.md).

**Relation to the Lean work.** [swmm5-xsect-lean](swmm5-xsect-lean.md) proves the cross-section properties over exact rationals. This project pins the specification to EPA's IEEE doubles, bit for bit; the README names monotonicity over floats as a later step [S460](../sources/S460-swmm5-xsect-rattle-readme.md).

See [Conduit cross-sections](../concepts/conduit-cross-sections.md), [The SWMM-in-Lean set](../concepts/swmm-in-lean-set.md).
