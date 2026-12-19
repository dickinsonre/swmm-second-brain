# swmm6-pascal: the OpenSWMM 6 1D engine in Free Pascal, byte for byte

A translation of the 1D engine of OpenSWMM 6 (HydroCouple/openswmm.engine, branch `swmm6_rel`, commit 88329d6)
into Free Pascal, held to the same output as the C++ engine: the same binary `.out` file and the same `.rpt`
report, apart from the three clock lines. It is not SWMM6 and not a HydroCouple or EPA release; it is a
translation checked against SWMM6.

## Result

**480 of 480 models byte-identical** against the C++ reference engine built from the same commit and run on one thread
(`OMP_NUM_THREADS=1`), on the 480-model gate set (the one the SWMM5 ports were checked on), drawn from
[1729-SWMM5-Models-2030](https://github.com/SWMMBobSWMM6/1729-SWMM5-Models-2030). Gate run
`pas6_c02`; every result, with the SHA-256 of each `.out` and `.rpt`, is in `gate/evidence/`.

The same engine on the 452 extra decks: **452 of 452 extra decks byte-identical**. These are SWMM6's own tests, which the corpus cannot be:
the input files in the upstream repository's `tests` folder at 88329d6, and the synthetic decks of
[swmm6-rust](https://github.com/SWMMBobSWMM6/swmm6-rust)'s gate, which probe the finite-volume solver, its
structure coupling, the newer hydrology and the input checks. Gate run
`pas6_x01`, in `gate/evidence/` with the same hashes.

Checked twice more. An independent rerun of all 480 corpus models and all 452 extra decks from a clean copy of the repository (`git archive`), with
the translator rebuilt there, the engine (`pascal/gen/engine.pas`, with the translator's two reports) and `pascal/cpprt/primelist.inc` regenerated there, all byte-identical to the committed files, and the engine built there (`pascal/results/pas6_v_build.txt`); every status and every `.out` and `.rpt` hash equal to the first runs': gate runs
`pas6_v`, `pas6_vx`, **932 of 932 byte-identical**. Then the main session's own check, from a
clean `git clone`: the translator rebuilt, the engine and `primelist.inc` regenerated (identical again) and the engine built there with a build folder of its own, into a binary byte-identical to a separate build of 9858030, the commit the gates ran; and gate runs `pas6_main` on 45 corpus models drawn at random (seed 20261110) plus the three decks that
SAVE and USE `cho.txt` (**48 of 48 byte-identical**) and `pas6_main_x` on 12 extra decks drawn the same way
(**12 of 12 byte-identical**). The math's own tests are in `pascal/results/libm_check.txt`.

**The checked build: 480 of 480 and 452 of 452, no trap.** The same sources compiled with `-dCHECKED -Cr -Co -Ct -CR` (range checks on every array and string index, overflow checks on signed integer arithmetic, stack checks, checked object casts): runs `pas6_k01` and `pas6_k02` (corpus) and `pas6_kx01` and `pas6_kx02` (extra decks), in `pascal/results/`, every hash equal to the release build's. Free Pascal does not range-check indexing through a typed pointer, which the engine's `Ptr<T>` becomes, so that is the one kind of access the checked build cannot cover.

An earlier corpus run, `pas6_c01`, was stopped after 133 models (all passed) when scratch runs of the extra decks found that Free Pascal folds `not (a > b)` into `a <= b` on doubles, which a NaN makes wrong (`lessons/70`); the gate was run again on the fixed commit (`pascal/gate/pas6_c01_times.txt`).

A model passes when its `.out` is byte-identical to the reference's (when the reference writes one), its `.rpt` is
identical after removing the lines "Analysis begun", "Analysis ended" and "Total elapsed time", and its exit code is
the same (the command line exits nonzero when a model stops on an input error).

The translations, all from the same C# and gated the same way: swmm6-csharp, swmm6-go, swmm6-java, swmm6-typescript, swmm6-fortran, swmm6-python, swmm6-kotlin, swmm6-groovy, swmm6-javascript, swmm6-fsharp, swmm6-hy, swmm6-ruby, swmm6-php, swmm6-perl, swmm6-zig, swmm6-pascal, under
[SWMMBobSWMM6](https://github.com/SWMMBobSWMM6).

## How it was made

The C++ engine was translated to C# first, and the C# gated to 480 of 480. The other languages are translated
from that C#, not from the C++. `tools/cs2x/Cs2Pas.cs` translates the verified C# engine (`cs/gen`) through Roslyn into one Free Pascal unit (`pascal/gen/engine.pas`; the mapping is in `tools/cs2x/PAS.md`). Free Pascal 3.2.2 has classes, virtual methods and exceptions but no anonymous functions, so each lambda becomes a closure class whose method is passed as an `of object` procedure; no real literal appears in the engine (a Free Pascal real constant is 80-bit Extended), every double being a `Double` laid over its 64 bits; and the build uses SSE2 doubles with no x87 or fused multiply-add code in the engine (`pascal/results/fp_census.txt`). `pascal/cpprt` is the runtime library, written in Free Pascal for this port, with the Boehm collector as its memory manager. No math was translated: glibc's libm is called directly, at the symbol versions the C++ engine links. Nothing in `pascal/` loads anything from the other ports.

Nothing in the generated engine is edited by hand. Where the output depends on the C library (printf's rounding,
strtod, sscanf, the order of a hash table's nodes, introsort's swaps), the runtime reproduces glibc and libstdc++
exactly; the checks in `tests/` compare it with them case by case.

## Build and run

Needs Free Pascal 3.2.2 (`fpc`) with GNU binutils, glibc on x86-64 and the Boehm collector `libgc.so.1` (Ubuntu package `libgc1`); the .NET 8 SDK only to regenerate the engine. Build: `pascal/build.sh`. Then run a model the way the C++ command line runs it:

    pascal/runswmm6 model.inp model.rpt model.out

To regenerate the engine: tools/cs2x/build_pas.sh, then dotnet tools/cs2x/bin/cs2pas.dll cs pascal/gen, then pascal/make_primelist.sh. The C# engine it starts from is regenerated from the C++ source with
`tools/cpp2x` (see the header of `tools/cpp2x/emit_cs.py` and `cs/README.md`), which needs the OpenSWMM source at
commit 88329d6 and libclang.

## The gate

`gate/make_ref.sh` makes the reference outputs with the C++ engine (`ref/runswmm6`: build openswmm.engine at
88329d6 and run it single-threaded); `gate/gate.py NAME "pascal/runswmm6" --resume` runs this engine on every model in
`gate/models_all.tsv` (paths relative to the corpus; set `SWMM_CORPUS`) and compares; `gate/cmp1.sh` checks one
model. The extra decks are listed in `gate/models_extra.tsv`, with paths relative to a folder that holds clones of
openswmm.engine (at 88329d6) and swmm6-rust: make their references with
`SWMM_CORPUS=FOLDER MODELS=gate/models_extra.tsv REF=$PWD/gate/ref_outputs_extra gate/make_ref.sh`, then run
`gate/gate.py NAME "pascal/runswmm6" --models gate/models_extra.tsv --ref gate/ref_outputs_extra --root FOLDER --resume`.
The median time per model in the gate run was 0.12 s (the C# engine's: 0.76 s, which includes .NET's start-up and JIT compilation). The times were measured on a shared two-core cloud machine while other runs were going, so they are a
rough guide, not a benchmark.

## What this does not show

- Agreement on models outside the 480 and the 452. The two sets are broad (EPA's examples, the OWA EXTRAN set,
  hydrology, hydraulics, water quality, LID, RDII, controls, hot start, input errors, the FV solver and SWMM6's own
  tests), but a feature no gate model or deck uses is untested.
- The reference's parallel runs. Every parallel loop runs on one thread, in order, which is what the C++ engine
  does when it is held to one thread; results with OpenMP threads can differ in the last bits.
- The 2D and other modules of OpenSWMM 6 beyond the 1D engine the command line runs.

## License and attribution

This repository is a translation of the OpenSWMM 6 engine.

OpenSWMM Engine — Copyright 2026 HydroCouple Developers, licensed under the Apache License, Version 2.0. See
[LICENSE](LICENSE) and [NOTICE](NOTICE). Source: https://github.com/HydroCouple/openswmm.engine (branch
`swmm6_rel`, commit `88329d6`).

Every generated engine file here is a modified, mechanically translated form of the OpenSWMM sources: its header
names what it was generated from, and each C# file in `cs/gen` names the OpenSWMM source file it came from.

Portions derive from the USEPA Storm Water Management Model, which is in the public domain under 17 USC § 105. The
USEPA does not endorse this product, and neither does HydroCouple.

The translators, the runtime, the gate and the notes: Copyright 2026 Robert Dickinson, licensed under the Apache
License, Version 2.0.

## AI use

Made with Claude (Anthropic): the translators, the runtime, the gate and the notes are Claude's work, directed by
Robert Dickinson; the engine itself is OpenSWMM's, translated mechanically. See [AI-USE.md](AI-USE.md).
