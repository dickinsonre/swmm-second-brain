---
title: "S492: FloodProofs v2.2, main README (William M. Katzenmeyer, commit 3011d12c)"
type: source
raw: raw/papers/floodproofs-readme-2026-12-21.md
kind: repo-readme
author: William M. Katzenmeyer
published: 2026-12-21
ingested: 2026-12-23
tags: [lean, formal-proofs, verification, method, repositories]
drafted_by: unknown; the README names AI models as the default builder and referee but does not say who drafted its own text
reviewed: 2026-12-25
---
**What it is.** The main README of https://github.com/gpt-cmdr/floodproofs at commit 3011d12c (21 December 2026), by William M. Katzenmeyer, P.E., C.F.M., of CLB Engineering Corporation. Documentation licensed CC BY 4.0, code MIT. Copied unchanged with Bob's say [S489](S489-note-pile-card-choices-round-two.md). Raw file: [raw/papers/floodproofs-readme-2026-12-21.md](../../raw/papers/floodproofs-readme-2026-12-21.md).

**How it was written.** Another author's work. The README does not say who drafted its text.

**Claims worth keeping** (copied from the file)
- A framework that combines Lean 4 proofs, tests against compiled engines, review by a second AI model family, and publication checks.
- A four-rung claim ladder. L1, Model-Proved: a proof about an exact-arithmetic model of the code. L2, Oracle-Tested: L1 plus tests against the compiled engine. L3, Trace-Replayed. L4, Float-Verified: with machine-checked rounding bounds.
- L1 *supports* code verification; "L2 differential tests against the compiled engine are the code-verification evidence proper". Neither rung is validation.
- The builder and the referee come from different model families: Google Gemini builds and Anthropic Claude referees by default.
- 160 theorems across five domains: 29 SWMM, 63 Benchmark1D2D, 21 faer_direct_accel, 29 ep45_flow_roughness and 18 subgrid_htab_bias.
- HEC-RAS, SFINCS and TauDEM are planned stubs.

**Feeds:** [floodproofs](../entities/floodproofs.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
