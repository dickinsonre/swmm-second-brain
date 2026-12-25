---
title: "swmm5-xsect-lean (Lean 4 proofs about SWMM5 cross-sections, RTK and routing)"
type: entity
updated: 2026-12-23
sources: [S425, S426, S427, S366, S434, S445, S447, S448, S460, S464, S471, S472, S473, S474, S475, S476, S477, S478, S491]
tags: [swmm5, cross-sections, verification, formal-proofs, repositories]
reviewed: 2026-12-25
---
Bob's public repository dickinsonre/swmm5-xsect-lean: 78 machine-checked theorems in Lean 4 about EPA SWMM 5.2.4's [cross-section](../concepts/conduit-cross-sections.md) geometry, `xsect.c` and `xsect.dat`, with four findings in the engine [S425](../sources/S425-swmm5-xsect-lean-readme.md). The README describes the work as Claude's, end to end, on 25 November 2026, with Bob choosing the target and reviewing the findings: an AI-written text [S425](../sources/S425-swmm5-xsect-lean-readme.md).

**What it is built on.** Lean 4.24.0 with the core library only, no Mathlib. Every data theorem closes by `decide +kernel`; the only axioms are `propext`, `Classical.choice` and `Quot.sound` [S425](../sources/S425-swmm5-xsect-lean-readme.md). The 41 tables of `xsect.dat` are copied as exact rationals, and `lookup()` is transcribed line by line [S425](../sources/S425-swmm5-xsect-lean-readme.md).

| File | Theorems | What they say |
|---|---:|---|
| `Data.lean` | 31 | the 15 area and depth tables are strictly increasing; peak of every section-factor table; `sMax` against the peaks |
| `Lookup.lean` | 35 | the low-end quadratic in `lookup()` is monotone on a segment exactly when both end slopes are not negative; certificates for 29 tables; the egg counterexample |
| `Analytic.lean` | 12 | rectangular, triangular, trapezoidal and rect-triangular areas increase with depth; the rect-triangular full-area finding |

Counts from [S425](../sources/S425-swmm5-xsect-lean-readme.md); a grep of the theorem declarations gives the same 31, 35 and 12 [S426](../sources/S426-note-formal-proofs-citations-checked.md).

**The four findings** [S425](../sources/S425-swmm5-xsect-lean-readme.md)

| # | Finding | Numbers | Rerun on the v5.2.4 tag [S426](../sources/S426-note-formal-proofs-citations-checked.md) |
|---|---|---|---|
| 1 | Egg-shaped section factor jumps near empty | S/Sfull 6.011470971500e-04 at A/Afull 0.0040755735, 1.915519392409e-12 at 0.0040755736 | yes, same digits |
| 2 | RECT_TRIANGULAR accepts a triangle taller than the section, with too small a full area | 1 ft deep, 2 ft wide, 1.5 ft triangle: Full Area 0.50 ft2 against 0.667 ft2, Max/Full Flow 1.54, no warning; ERROR 119 only at 2.0 and 3.0 ft | yes |
| 3 | `sMax` multipliers differ from their table peaks; the `invLookup()` comment is wrong for semi-elliptical and catenary | 1.065, 1.077, 1.045 against 1.06517, 1.07694, 1.05; flow capped 0.016 % low, 0.006 % high, 0.48 % low | peaks read from `xsect.dat`, same values |
| 4 | `swmm5.c` 1593: 260-byte buffer to `realpath()`, so fortified Release builds abort | "buffer overflow detected" | not rerun |

Finding 4 is the third sighting of the same line: the [SWMM QA Report Bench](swmm-qa-report-bench.md) calls it B1 and the [Mirab Test Bench](mirab-test-bench.md) P-1 (see [SWMM engines, byte for byte](swmm-engines-byte-for-byte.md)).

**Which source.** The README names USEPA commit `07c371f`, not the v5.2.4 tag that the [byte-for-byte gate](../concepts/byte-for-byte-gate.md) uses. `07c371f` (2025-02-23) descends from the tag, and `xsect.c`, `xsect.dat` and `swmm5.c` are identical in both, so the findings hold for the tag [S426](../sources/S426-note-formal-proofs-citations-checked.md).

**Agrees with another page.** [Inventing Memory](inventing-memory.md) found every section-factor peak within 0.0021 of `sMax`, except semi-elliptical, whose table peaks at 1.050 [S366](../sources/S366-inventing-memory-summary.md). The Lean figures fit that: egg and horseshoe differ by 0.00017 and 0.00006, semi-elliptical by 0.005 [S425](../sources/S425-swmm5-xsect-lean-readme.md) (differences ours).

**Limits it states.** Rationals, not doubles; "`lookup` is monotone on [0,1]" not yet proved; circular, force-main, parabolic, power, mod-basket, rect-round, irregular, custom and street sections not covered, for want of Mathlib [S425](../sources/S425-swmm5-xsect-lean-readme.md). The proofs were not rebuilt for this wiki (Q134) [S426](../sources/S426-note-formal-proofs-citations-checked.md).

**What a Claude answer made of it.** Proof of concept for writing engine properties down once, for specifications from hydraulics, and for proofs as references for the ports (AI-written passage) [S427](../sources/S427-note-formal-proofs-claude-answer.md). See [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).

**A target from the corpus census.** The census of the 1729 corpus found the cross-section lines EPA 5.2.4 reads differently from what they say, all inside `xsect_setParams`: 450 ellipse or arch lines whose Geom2 = 0 makes Geom1 a size code, 222 where a Geom3 code overrides the dimensions, 101 raised radii [S434](../sources/S434-note-corpus-1729-census-epa524.md). The census note suggests stating that function's accept set here, with positive full area and an arc that fits for every accepted section (AI-written passage, not checked against the code) [S434](../sources/S434-note-corpus-1729-census-epa524.md).

See [The SWMM findings register](../concepts/findings-register.md), [What the AI raised that Bob did not have in mind](../concepts/ai-raised-findings.md).

**Added since 25 November.** The repository has grown past cross-sections:
- `rdii/` on main (3d7bfa8, 8 December): 68 theorems; RTK ordinates sum to R × S, not R, in 5.2.4 and OpenSWMM 6 [S445](../sources/S445-swmm5-xsect-lean-rdii-readme.md). See [RDII unit hydrographs (RTK)](../concepts/rdii-unit-hydrographs.md).
- Branch `v6-fast-lookup` (609a8ce, 9 December): 29 theorems on OpenSWMM 6's table lookups; finding 1 does not occur there [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md). See [OpenSWMM 6 and HydroCouple](openswmm-6-and-hydrocouple.md).
- Branch `stage1-dynwave-order-independence` (f07d95f, 12 December): [SwmmDynwave](swmmdynwave-lean.md) [S448](../sources/S448-swmmdynwave-lean-readme.md).

Neither branch is merged into main [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md) [S448](../sources/S448-swmmdynwave-lean-readme.md). All findings in one list: [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md).

**Added 19 December 2026: what followed.** OpenSWMM 6's rebuilt egg table removes this project's finding 1, proved both ways in [swmm6-lean](swmm6-lean.md) [S464](../sources/S464-swmm6-lean-readme.md). [swmm5-xsect-rattle](swmm5-xsect-rattle.md) takes the same `lookup()` into Rattle. Its AnTT specification matches EPA's doubles bit for bit, and it names monotonicity over floats, the float form of these theorems, as a later step [S460](../sources/S460-swmm5-xsect-rattle-readme.md).

**Added 19 December 2026: the repository on 17 December.** The README on main now carries the SwmmDynwave sections and a "Start here" table; the repository holds 40 findings [S471](../sources/S471-swmm5-xsect-lean-readme-2026-12-14.md). It added:
- 25 patches that fix findings against EPA 5.2.4, run on 3,052 corpus models with 169 continuity errors better and 12 worse, each explained [S473](../sources/S473-swmm5-xsect-lean-patch-series.md), [S474](../sources/S474-swmm5-xsect-lean-wider-corpus.md);
- WebAssembly builds of stock and fixed 5.2.4 in one page [S475](../sources/S475-swmm5-xsect-lean-wasm.md), and a Windows `swmm5.dll` for the EPA GUI, built but "not yet run on a Windows machine by the author" [S478](../sources/S478-swmm5-xsect-lean-windows-build.md);
- a branch-by-branch check of the USEPA repository, which found a washoff regression on `bug_fixes` [S472](../sources/S472-swmm5-xsect-lean-upstream-check.md);
- an OpenSWMM 6 check: most findings carried, several USEPA issues fixed [S476](../sources/S476-swmm5-xsect-lean-swmm6-check.md);
- four USEPA issues filed on 17 December, #249 to #252, and a comment on #235 [S477](../sources/S477-swmm5-xsect-lean-upstream-ranking.md).

On finding 1 in OpenSWMM 6 the sources now disagree: the 17 December check says carried, [S447](../sources/S447-swmm5-xsect-lean-v6-fast-lookup.md) and [S464](../sources/S464-swmm6-lean-readme.md) say gone. Both hold: the rebuilt tables no longer trigger the carried code [S491](../sources/S491-swmm6-lean-findings-document.md). The list is on [Lean findings in EPA SWMM 5.2.4](../concepts/lean-findings-swmm524.md).
