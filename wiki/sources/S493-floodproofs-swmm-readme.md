---
title: "S493: FloodProofs, the SWMM domain README (William M. Katzenmeyer, commit 3011d12c)"
type: source
raw: raw/papers/floodproofs-swmm-readme-2026-12-21.md
kind: repo-readme
author: William M. Katzenmeyer
published: 2026-12-21
ingested: 2026-12-23
tags: [lean, formal-proofs, swmm5, swmm6, orifice, surcharge]
drafted_by: unknown; the README does not say who drafted its text
reviewed: 2026-12-25
---
**What it is.** `domains/swmm/README.md` of https://github.com/gpt-cmdr/floodproofs at commit 3011d12c (21 December 2026), by William M. Katzenmeyer. Copied unchanged with Bob's say [S489](S489-note-pile-card-choices-round-two.md); license as in [S492](S492-floodproofs-readme.md). Raw file: [raw/papers/floodproofs-swmm-readme-2026-12-21.md](../../raw/papers/floodproofs-swmm-readme-2026-12-21.md).

**How it was written.** Another author's work. The README does not say who drafted its text.

**Claims worth keeping** (copied from the file)
- 29 theorems in two suites, in Lean 4.36.0.
- T12, side orifices, 13 theorems, L1 and L2: the transition at the crown. It goes with USEPA issue #248 and openswmm.engine pull request #244.
- T13, SLOT with a variable step, 16 theorems, L1 only. It goes with USEPA issue #247 and openswmm.engine pull request #245.
- T13 describes the limiter as it stood before upstream review. The merged one (b0d6bb6e) "uses a fixed, area-proportional budget and skips nodes that have a physical storage area", and T13 "carries no L2 claim about the merged code". Whether the merged budget sits under a proved stability threshold "is an open question", queued as T13b.
- Not proved: floating-point rounding, the `FUDGE` cut-offs, flap gates, a `MinRouteStep` that overrides the limiter, unrelaxed pumps, and convergence on real networks.

**Feeds:** [floodproofs](../entities/floodproofs.md), [Formal proofs for SWMM](../concepts/formal-proofs-for-swmm.md).
