---
title: "S421: note, add a line on glibc's math to the swmm6-csharp and swmm6-fortran READMEs (Bob's answer to Q23, 1 December 2026)"
type: source
raw: raw/notes/q23-add-glibc-line-to-readmes-2026-12-01.md
kind: note
author: Robert Dickinson
published: 2026-12-01
ingested: 2026-12-01
tags: [swmm6, translation, glibc]
drafted_by: Robert Dickinson (his words, typed in by Claude)
reviewed: 2026-12-25
---
**What it is.** Bob's answer to open question Q23: the swmm6-csharp [S23](S23-swmm6-csharp-readme.md) and swmm6-fortran [S27](S27-swmm6-fortran-readme.md) READMEs do not say how the port reaches glibc's math, where the other ports' READMEs do. Raw file: [raw/notes/q23-add-glibc-line-to-readmes-2026-12-01.md](../../raw/notes/q23-add-glibc-line-to-readmes-2026-12-01.md).

**How it was written.** A Template A note. Bob typed the answer in chat; Claude copied it unchanged.

**Claims worth keeping**
- Bob's answer, as typed: "q23 - add a line to both".

**What was done.** Claude read each port's code at its current commit and opened a pull request on each repository adding one paragraph to the README (pull request 1 on each), for Bob to merge. What the code shows (Claude's reading):
- swmm6-fortran (ab291136b1): every math call in `f90/gen` goes through a `cpp_math_*` function in `f90/runtime/cpp_rt_c.f90`, which calls the C function of the same name through a `bind(C)` interface (`pow`, `exp`, `atan2` and the rest); `f90/build.sh` links with `-lm`. The generated code calls `cpp_math_pow_dd` 200 times.
- swmm6-csharp (4faf746a69): the generated code calls `System.Math` (Pow 200 times, Sqrt 115, Exp 48, Sin 37, Cos 33 and others); the functions .NET lacks or implements itself are declared from `libm.so.6` through `DllImport` in `cs/runtime/Misc.cs`, class `LibM` (hypot, fmod, round, expm1, log1p and 13 more). That `System.Math` on Linux calls the C library's libm is how the .NET runtime works, not something checked here; the port's 480 of 480 byte-identical gate runs are consistent with it.

**Feeds:** [S23](S23-swmm6-csharp-readme.md), [S27](S27-swmm6-fortran-readme.md), [Matching glibc math in a translation](../concepts/glibc-math-in-translation.md), [Open questions](../open-questions.md) (Q23).
