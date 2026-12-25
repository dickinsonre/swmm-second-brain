---
title: "SWMM 1 listing faults, F-0015 to F-0028"
type: concept
updated: 2026-12-19
sources: [S405, S01, S73, S391, S04, S453]
tags: [findings, swmm-history, swmm1, verification]
reviewed: 2026-12-25
---
The faults found by running the October 1971 listing of [SWMM 1 (1971)](../entities/swmm-1.md), numbered in [The SWMM findings register](findings-register.md) at Bob's word: "q18 - give numbers" [S405](../sources/S405-note-q18-swmm1-listing-fault-ids.md). The seed's next free number was F-0015 [S04](../sources/S04-findings-register-seed.md).

**What is numbered.** The summary lists fourteen faults in the listing as printed [S01](../sources/S01-swmm1-engine-app-md.md). Versions 3.13 and 3.15 list the same fourteen word for word and add a fifteenth entry, WSHED's rain lookup at `WSHE 24`, which they call "A method, not a fault" [S73](../sources/S73-swmm1-engine-app-md-v3-13.md) [S391](../sources/S391-swmm1-engine-app-md-v3-15.md). That entry takes no number. The IDs follow the summary's order. The wording below is condensed from [S391](../sources/S391-swmm1-engine-app-md-v3-15.md); its raw file has every entry in full.

**Status.** The source gives no status word. Each was found by running the cards as printed; "The as-printed engine keeps all of it", and an optional repaired engine changes five cards [S391](../sources/S391-swmm1-engine-app-md-v3-15.md).

| ID | Fault, with the cards | Repaired engine |
|---|---|---|
| F-0015 | Storage with an orifice or weir outlet converts DT from minutes to seconds twice (`STRA 16`, then `SROU 17` and `PLUG 21`) and stops in `INTERP`; pumped outlets work | repaired |
| F-0016 | TRCHEK tests DT with no COMMON card for it (`TRCH104`, `TRCH106`); every deck with high-rate filters is refused | repaired (COMMON card added) |
| F-0017 | STRAGE's cards marked TEMPORARY (`STRA 88` to `STRA 99`) drive the start depth negative when inflow exceeds the pump rate with the pump off, and the run stops | not repaired |
| F-0018 | SWQUAL rewinds the hydraulics file inside the restart-tape loop (`SWQU143`, `SWQU144`), so the tape holds NQCYC copies of the first quality cycle's flows | as printed |
| F-0019 | Transport reads `JPLOT` and never uses it | as printed |
| F-0020 | GRAPH reads a title card (`GRAP 30`) and then overwrites it with the tape's title (`GRAP 35`) | as printed |
| F-0021 | HIGHRF keeps an ASSIGNed GO TO label across calls: f2c runs it, GNU Fortran stops | as printed |
| F-0022 | `TREA887` sets `KNTOF = 10**12` (integer overflow) | as printed |
| F-0023 | `KILL` divides by inflow suspended solids (NaN when zero) | as printed |
| F-0024 | Runoff's continuity check omits `WAREA(J)` on pervious storage (`HYDR137`; flows unaffected) | as printed |
| F-0025 | Storage reads tape pollutants in another order than Transport writes them (`STOR103`-`104` against `TRAN497T`-`498`), so with two or more outfalls on the tape Storage takes coliforms as suspended solids | as printed |
| F-0026 | A full basin has no spill: `INTERP` stops the run | as printed |
| F-0027 | `HYDR 26` sets `NRANVL = 200` and `HYDR 51` to `HYDR 55` clear 200 elements of arrays dimensioned 160; in the f2c build every word touched is read or computed again before use, so nothing is corrupted in the full-program engine; the hand-translated workbench engine was not examined | as printed |
| F-0028 | Receiving Water prints a stability limit `0.75*L/SQRT(32.2*(R+2))` (`INDA314T`); the manual's printout used `L/SQRT(32.2*(R+5))`, and the manual example's 300 s step exceeds the listing's limit in 9 channels | as printed |

"Repaired" means the optional engine changes the card: `SROU 17` and `PLUG 21` are removed, `SROU 74` and `PLUG192` become `9999 CONTINUE`, and `COMMON /TBLK/DT,NDT,KDT` is added to TRCHEK. The source adds that the five repaired cards are "a 2026 judgement of what the authors meant", and no person has reviewed them [S391](../sources/S391-swmm1-engine-app-md-v3-15.md).

F-0024 is the case on [The continuity error as a measurement](continuity-error-as-a-measurement.md): 17.76170 % printed on the Cincinnati deck, 0.07075 % with the factor added [S01](../sources/S01-swmm1-engine-app-md.md). How the rebuilt engine is scored is on [Verification against printed runs](verification-against-printed-runs.md).

**Found in the build notes, not numbered.** Claude's working notes from the rebuild list six more things the summaries leave out; each was read from the cards, and none has a status word or an F number yet (Q150) [S453](../sources/S453-note-swmm1-engine-build-notes.md):
- `DPSI 67` divides by 0.01 for a central difference taken at plus and minus 0.0005; SWMM 4 has 0.001.
- The circular-pipe depth table `DNORM` is not monotonic in rows 0.02 to 0.34 (0.05273, 0.08574, 0.24194, 0.41581, 0.15280, ...) and differs from SWMM 4.4H's; the manual's Table 4-9 prints the same 1971 values.
- `TSTC 45` is a computed GO TO with 8 labels, so ISTOUT = 9 falls into the pump section and divides by QPUMP*DT, which is 0 for a weir and orifice unit.
- `TRTD566` and `STRD402` test KFLAG, which TRTDAT never sets.
- `TREA776` uses 28.3 where `TREA303`, `TREA307` and `TREA781` use 28.32.
- Pi is typed 3.1415965 at `DEPT 73` (also in SWMM 4.4H) and 3.1417 and 3.141597 in RADH.
