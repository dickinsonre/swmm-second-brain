# The 38 models left out of the SWMM5 gate set: identical to EPA SWMM 5.2.4 on all five fast translations

**Status:** confirmed by run
**Date:** 2026-12-01

## The idea
On 1 December 2026, at Bob's word ("q26 and q28 redo", then "only fast ones"), Claude ran the 38 models that an early 12-second timing survey left out of the SWMM5 gate set through the same gate the 480 went through. The five fast translations that build in the sandbox each gave output identical to EPA SWMM 5.2.4 on all 38: the `.out` file byte for byte and the `.rpt` line for line apart from the three clock lines.

| Engine (repository, commit) | Models | Identical to EPA | Time, all 38 |
|---|---:|---:|---:|
| EPA SWMM 5.2.4 reference (swmm5-go `ref/`, 318c8ba588, `make -C ref`) | 38 | (reference) | 1,471 s |
| C++ (swmm5-cplus, 9121a53e31, `tools/build_native.sh ... "-O2 -flto"`) | 38 | 38 | 1,404 s |
| Rust (swmm5-rust, c2af2d321a, `cargo build --release`) | 38 | 38 | 1,772 s |
| Fortran (swmm5-fortran, cda06e985c, `f90/build.sh`) | 38 | 38 | 1,884 s |
| Go (swmm5-go, 318c8ba588, `go/build.sh`) | 38 | 38 | 2,066 s |
| Zig (swmm5-zig, 5d5c405654, `zig/build.sh`, Zig 0.15.2) | 38 | 38 | 1,543 s |

No run timed out (limit 1,800 s), crashed or differed. The times are the gate's wall clock with two engines running at once on a two-core machine; they are not a benchmark.

## How it was run
- Platform: x86-64 Linux, glibc 2.39, gcc 13.3, the platform the published gate names.
- The 38 are the rows of `gate/excluded_38_times.tsv` in swmm5-go. Each model's id is the first 12 hexadecimal digits of the MD5 of its file; all 38 files fetched from the corpus (1729-SWMM5-Models-2030 at eb6e08dece) match their ids, none is among the 480, and none repeats.
- The gate is swmm5-go's `gate/gate.py` and `gate/run_one.sh`, copied unchanged and run one model at a time (`-j 1 --timeout 1800`) because the disk could hold only one model's outputs per engine; each verdict was kept and the engine's outputs deleted after it. The EPA reference outputs were made the way `gate/make_ref.sh` makes them, with an 1,800 s limit.
- Control: before the 38, EPA run twice and all five translations were run on `Hydraulics/swmm5_shapes.inp`, one of the 480; all seven outputs were identical, as the published gate has them.
- Not run: Free Pascal, Kotlin and Mojo, as fast as these by their READMEs, have no compiler in the sandbox. No positive control (a one-rounding change) was run on the 38, so the run does not show how many of them would notice one.

## A mistake caught and corrected
`Hydrology/Duke West Campus Watershed B.inp` reads `../DataFiles/rdu.dat`, which the first checkout missed. Every engine, EPA included, stopped on ERROR 317 and all six agreed, which the gate counts as identical. The early survey had run it for 11.4 s, so the file was there then. With `rdu.dat` fetched, EPA ran it in 7.0 s and wrote a 47,712,243-byte results file, and all five translations were identical again. After that, every one of the 38 reference reports is free of errors and every model wrote a results file: 2,967,984,140 bytes in all.

## Fingerprints of the EPA reference outputs
MD5 of each `.out` and of each `.rpt` with the three clock lines removed (first 12 hexadecimal digits), so the run can be checked without the 3 GB of outputs, which were deleted.

| Model | id | EPA s | `.out` bytes | `.out` MD5 | `.rpt` MD5 |
|---|---|---:|---:|---|---|
| `EPA/17100_H&H_Dummy_Link_Elements (1).inp` | 557458f43bf9 | 15.0 | 53,759,218 | `c9f7a9f3f3bd` | `3f814c201a64` |
| `EPA/3SecondPulse_EXAMPLE_SW5.inp` | 3e86b043f6de | 14.7 | 52,560,391 | `28861ae2b11e` | `9789af16d211` |
| `EPA/Allow_Ponding_Low_CE.inp` | 6d55fdb7b4ca | 9.7 | 3,770,087 | `adb71c64fb70` | `222a74e2b606` |
| `EPA/Extran_Master_Hydrology.inp` | 6af2d524b5e3 | 25.5 | 307,722,256 | `219518fd2145` | `7c72137f7313` |
| `EPA/Flat_FM_SeaLevel.inp` | f4b5534e3ae6 | 15.3 | 2,316,045 | `71a9edff22cd` | `4c86befce4c3` |
| `EPA/Interceptor.inp` | a44379237124 | 27.5 | 76,755,473 | `ae39dc0eba66` | `28db83799024` |
| `EPA/No_Max_Depth_All_Junctions.inp` | 44e73731efcc | 59.3 | 3,927,225 | `eb2e149e09e1` | `9228dc1b9a7a` |
| `EPA/OutfallBC_65_H_Element.inp` | 4a7b8b50ca30 | 20.6 | 101,474 | `6f79dfe58a8c` | `646982bb533b` |
| `EPA/Pump_FM_w_RDII_50_Elements.inp` | 1183e6429baf | 58.1 | 5,059,489 | `057120efd49c` | `22940b07dee3` |
| `EPA/SI_PUMP_MID.inp` | 6925fc786d5c | 14.6 | 31,042,846 | `db297fc7332a` | `4656bade5c17` |
| `EPA/Sewer Model.inp` | 6ed41f1fbb34 | 5.7 | 3,114,494 | `3ed3685f558d` | `59ca257c81e6` |
| `EPA/force_main_example.inp` | 9cdef80220e8 | 18.1 | 76,068,816 | `a0d4c084f275` | `07b1b8f57ce2` |
| `EPA/force_main_gravity_example.inp` | 1509da22ea61 | 18.1 | 898,910 | `caf985137282` | `d6e0db664b46` |
| `EPA/froude_dampen.inp` | 15a2a59174c8 | 19.6 | 148,999,184 | `44309d59da2e` | `85e8a01b0f4b` |
| `EPA/froude_ignore.inp` | 041533d3fcca | 20.7 | 148,999,184 | `ac4ce13b49a1` | `321a7894a53b` |
| `EPA/froude_keep.inp` | fc2e54087584 | 17.1 | 148,999,184 | `c2829c696b9f` | `bfcd0e4de31c` |
| `EPA/many_Isolated_Nodes.inp` | 06105de84366 | 11.6 | 10,852,939 | `ae32658dc76c` | `b2d6cebfee34` |
| `EPA/pump_exam.inp` | 12ded51b03be | 13.7 | 6,672,371 | `e1396824d849` | `bb8330c60a07` |
| `EPA/sea_level_pump_model_290_H_Elements.inp` | 50ae881c17e9 | 13.9 | 2,316,045 | `71a9edff22cd` | `4c86befce4c3` |
| `Hydraulics/Extran_Master_Hydrology.inp` | 8f3866fd4346 | 22.8 | 307,722,256 | `219518fd2145` | `f745a3816232` |
| `Hydraulics/Interceptor.inp` | 8fc855e4c5db | 24.2 | 76,755,473 | `ae39dc0eba66` | `8dd8fb4a9b23` |
| `Hydraulics/OutfallBC_65_H_Element.inp` | 7ce91fe2e505 | 18.5 | 101,474 | `6f79dfe58a8c` | `646982bb533b` |
| `Hydraulics/froude_dampen.inp` | a0a7125bf09c | 19.8 | 148,999,184 | `44309d59da2e` | `85e8a01b0f4b` |
| `Hydraulics/sea_level_pump_model_290_H_Elements.inp` | 5260ecaf0896 | 14.9 | 2,316,045 | `71a9edff22cd` | `4c86befce4c3` |
| `Hydrology/125_Subs_Horton.inp` | c055e3b99a94 | 38.0 | 32,957,868 | `0bc0cddfd353` | `db7c01d0bb28` |
| `Hydrology/16_Subs_Continuous_USA_Units.inp` | 8832f3af723e | 67.0 | 19,976,431 | `a05eebf43e47` | `f1132af8a94a` |
| `Hydrology/2002_Nodes_19_RDII_Nodes.inp` | cedb823c6c77 | 152.5 | 27,677,572 | `ff7726a80bc5` | `2a319e90fc9c` |
| `Hydrology/203_RG_Model.inp` | 3a99a5ec1409 | 148.1 | 54,838,512 | `bf182d5eeb42` | `8ed74985b713` |
| `Hydrology/272_RDII_UH_2910_Elements.inp` | 26ecadd3ed17 | 46.6 | 24,340,374 | `a2417d6cc739` | `f53396405c70` |
| `Hydrology/3974_Subs_Horton.inp` | 1cb287e96f8f | 78.1 | 2,873,576 | `9a0555ded1ee` | `f57807d370ca` |
| `Hydrology/48_Subs.inp` | bbd73d51fe67 | 99.0 | 60,676,477 | `5b2897c77d6c` | `4d06533bb389` |
| `Hydrology/C8_100B.inp` | 457d0b972a08 | 21.4 | 48,064,304 | `724ff56d07b1` | `284bfeeb94a5` |
| `Hydrology/Duke West Campus Watershed B.inp` | edd28a3877a4 | 7.0 | 47,712,243 | `fc43e2920eab` | `d2de8088eb4f` |
| `Hydrology/GreenvilleSnowmelt.inp` | e6a467cc8f75 | 10.0 | 50,311,507 | `8ed46b04bf28` | `31441e2b2314` |
| `Hydrology/My_Lake.inp` | caebe2bcce42 | 9.7 | 1,870,611 | `cddb77e6ecb7` | `170c127f4990` |
| `Hydrology/system.inp` | 0217a385a0c2 | 7.7 | 93,575,664 | `789c613914f7` | `71b16cbce039` |
| `Hydrology/v15_2002_Nodes_19_RDII_Nodes.inp` | 78978daa97f2 | 150.5 | 27,677,572 | `ff7726a80bc5` | `2a319e90fc9c` |
| `OWA_EXTRAN/longTS_extran1.inp` | a4077b6290f5 | 136.4 | 855,601,366 | `5855f46e5f56` | `ce2442e0cb40` |

## Why it matters
The gate set was 480 of the 518 distinct models; with these 38 the five fast translations have been checked on all 518. Open question Q26 in the second brain asked whether they should be run.

## What would change it
Another platform or C library; a later commit of any engine.

## Source
Runs made in the sandbox on 1 December 2026 by Claude (Anthropic, Opus 5.5) at Bob's request. The counts and times are copied from the gate's JSON verdicts and logs; the MD5 sums were computed from the reference outputs before they were deleted.
