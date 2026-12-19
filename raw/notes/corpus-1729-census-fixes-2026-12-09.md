# Census fixes, 9 December 2026

Branch `census-fixes-2026-12-09`. The census of this corpus against the EPA SWMM 5.2.4 input reader (Bob's second brain, source S434) found decks that EPA reads differently from what they say, or refuses. This branch fixes the cases that have one clear answer and lists the rest below. Each pass was checked in EPA SWMM 5.2.4 (tag v5.2.4, commit 7952ca8, through swmm-toolkit 0.17.0); the checks are below.

Left untouched, as Bob asked: `OpenSWMM_Code_Review_2026/`, `OpenSWMM_Engine_Test_Decks/`, and `EPA_PYSWMM_Additions/` (upstream copies).

177 decks changed. `census_fixes_2026-12-09.csv` has one row per edit (one row per deck for the map cleanup and the SI conversions) with the check each got. `git log eb6e08d..census-fixes-2026-12-09` has one commit per pass.

## Regenerate .rpt and .out

Results change in 30 decks; regenerate these first:

- `Greenville/Greenville_all_SWMM5_Features_SI_Units.inp`
- `Hydrology/GW_INTERACTION.inp`
- `Hydrology/RUNOFF26_SW5.inp`
- `Hydrology/RUNOFF30_SW5_KW.inp`
- `Hydrology/RUNOFF37_SW5.inp`
- `Hydrology/RUNOFF8_SW5.inp`
- `Hydrology/SubArea_Routing.inp`
- `LEW_update_v5113/739300 with Storage.inp`
- `LEW_update_v5113/backinflow.inp`
- `NCIMM_Training/EPA-5.1.013-Hydraul/Hydraulic_a.inp`
- `Orifices/extran3_bottom_orifice_si_units.inp`
- `Orifices/extran3_bottom_rect_orifice_si_units.inp`
- `Orifices/extran3_side_open_close_orifice_si_units.inp`
- `Orifices/extran3_side_open_close_rect_orifice_si_units.inp`
- `Orifices/extran3_side_orifice_si_units.inp`
- `SWMM5_NCIMM/1199_H&H_Elements.inp`
- `SWMM5_NCIMM/132_Nodes_96_Subs.inp`
- `SWMM5_NCIMM/4500_Nodes_1100_Subs.inp`
- `SWMM5_NCIMM/4610_H&H_Elements.inp`
- `SWMM5_NCIMM/505_H&H_Elements.inp`
- `SWMM5_NCIMM/RUNOFF29_SW5.inp`
- `SWMM5_NCIMM/kedric_model.inp`
- `Semi_Real_Models/505_H&H_Elements(2).inp`
- `Simon_EPA/Exported_ICM_SWMM_Session80_user4.inp`
- `VRough_Tests_EPA/sa_a511c502-68e3-4fac-af03-c26b5a471782_218_69_robert_dickinson_20200324_100459sim_job.inp`
- `Weirs/extran3_bottom_orifice_si_units.inp`
- `Weirs/extran3_bottom_rect_orifice_si_units.inp`
- `Weirs/extran3_side_open_close_orifice_si_units.inp`
- `Weirs/extran3_side_open_close_rect_orifice_si_units.inp`
- `Weirs/extran3_side_orifice_si_units.inp`

In the other 147 changed decks EPA 5.2.4 gives the same results as before, or refuses the deck as before; their .rpt files can differ only where an error message quotes a line number or an error is gone.

## What was fixed

| Pass | What | Edits | Decks | Results |
|---|---|---|---|---|
| M | Leftover git merge conflicts in `LEW_update_v5113/`: kept the incoming side (commit 137ece6c), removed the markers and the HEAD copy | 18 | 18 | EPA had refused all 18 (ERROR 207, every object twice) |
| G | Rain gage recording interval set to its series' shortest step (WARNING 09 or ERROR 159) | 17 | 16 | change |
| B1 | Culvert code written as -1.18323e-091 (ERROR 211): 0 | 39 | 1 | deck still refused (below) |
| B2 | `[REPORT]` names no object has (ERROR 209): dropped | 5 | 2 | one deck now runs |
| B3 | Map lines for objects the deck does not define: 29,556 `[POLYGONS]`, 14,351 `[COORDINATES]` | 43,907 | 30 | same (EPA does not read map sections, input.c:631) |
| A1 | Ellipse/arch with Geom2 = 0, so EPA reads Geom1 as a size code: the code in Geom3, its dimensions in Geom1 and Geom2 | 440 | 72 | same |
| A2 | Size code given with other dimensions: the code's dimensions | 218 | 5 | same |
| A3 | Rect-round or mod-baskethandle radius below Geom2/2: Geom2/2, the value EPA uses | 101 | 20 | same |
| A5 | `[DWF]`/`[INFLOWS]` constituent FLOW_xxx, read as FLOW: FLOW | 16 | 2 | same |
| A6 | Earlier repeated FLOW rows for one node, which EPA discards | 4,802 | 7 | same |
| A7 | Earlier second rows for one object in `[XSECTIONS]`, `[SUBAREAS]`, `[INFILTRATION]`, `[LOSSES]`, `[COORDINATES]`, `[SYMBOLS]` | 435 | 7 | same |
| S | SI-labeled decks holding US numbers: converted field by field | 11 decks | 11 | change |

### Checks

- **A (same-run cleanups).** EPA 5.2.4 before and after on all 108 decks: 78 give byte-identical .out and .rpt (51 full runs, 27 runs of the first 6 hours for decks over 0.3 MB); 30 do not run in this checkout (rain and hotstart files are not in it, or other input errors) and stop with the same errors before and after.
- **G (rain gages).** Runoff-only runs (IGNORE_ROUTING YES on both sides, for the check only). VOLUME and CUMULATIVE gages keep their totals; the two INTENSITY gages now deliver what their series hold: `Hydrology/SubArea_Routing.inp` 1.000 to 4.000 in (hourly 0, 1, 2, 1, 0 in/hr), `Simon_EPA/Exported_ICM_SWMM_Session80_user4.inp` 0.257 to 1.283 in. `SWMM5_NCIMM/4610_H&H_Elements.inp` 36.000 to 35.937 in: the run ends at 23:45, and the 0.25 in recorded for 23:00 now spreads over the hour, so 0.063 in falls after the end. Not checked by a run: `SWMM5_NCIMM/1199_H&H_Elements.inp` (external rain files not in this checkout) and `SWMM5_NCIMM/4500_Nodes_1100_Subs.inp` (refused for ERROR 235, below). Four of the G decks (RUNOFF8, 26, 30 and 37) are refused in a full run for ERROR 141 and 145, which they were before.
- **S (SI conversions).** Each converted deck against the same deck with FLOW_UNITS set back to CFS: worst peak link flow and node depth differences 4.1e-8 to 1.5e-7 relative (single-precision .out); continuity identical. Factors are the ones EPA uses (swmm5.c Ucf and Qcf: 0.3048, 0.02832, 28.317, 25.4, ...); curves are converted by what reads them, not by their declared type.
- **All changed decks.** EPA 5.2.4 input check (open only) on every changed deck, as it was at eb6e08d and as it is now:

| Before | After | Decks |
|---|---|---|
| reads clean | reads clean | 108 |
| ERROR 205 207 | ERROR 205 | 16 |
| ERROR 235 | ERROR 235 | 7 |
| ERROR 207 | ERROR 207 | 7 |
| ERROR 331 | ERROR 331 | 6 |
| ERROR 317 | ERROR 317 | 6 |
| ERROR 205 | ERROR 205 | 5 |
| ERROR 209 | ERROR 209 | 5 |
| ERROR 141 145 | ERROR 141 145 | 4 |
| ERROR 361 | ERROR 361 | 3 |
| ERROR 207 | reads clean | 2 |
| ERROR 211 | ERROR 211 | 2 |
| ERROR 134 | ERROR 134 | 1 |
| ERROR 203 209 | ERROR 203 209 | 1 |
| ERROR 209 211 | ERROR 209 211 | 1 |
| ERROR 209 | ERROR 317 | 1 |
| ERROR 159 | ERROR 159 | 1 |
| ERROR 209 | reads clean | 1 |

ERROR 317, 331 and 361 are rain, hotstart and time series files that are not in this checkout; on a full clone those decks may run.

## Choices Bob may want to reverse

1. **LEW merge conflicts: kept the incoming side.** It is the HEAD side plus `RULE_STEP 00:00:00` and `CROWN_CUTOFF 96` in 16 decks. EPA 5.2.4 refuses CROWN_CUTOFF (ERROR 205), so those 16 still do not run in 5.2.4. Deleting that one line in each makes them run.
2. **Greenville SI snowmelt.** The melt coefficients are written so EPA 5.2.4 reproduces the US twin (US x 25.4 / 1.8), with a comment in `[SNOWPACKS]`. In the manual's units (mm/hr/deg C) they would be US x 45.72. See EPA finding 1.
3. **Rain gages: interval = shortest series step**, the test gage.c applies. Where a series has one short step among longer ones this picks the short one.

## Not fixed: the list

Counts are from the census rerun on this branch, over 3,814 decks outside the three folders left alone. Each needs a modeler's answer, not a rule.

### References to objects that do not exist (EPA ERROR 209)

| What names the missing object | EPA | Lines | Decks |
|---|---|---|---|
| dry weather pattern | ERROR 209 | 210,654 | 21 |
| subcatchment rain gage | ERROR 209 | 182,830 | 31 |
| from node | ERROR 209 | 112,670 | 16 |
| to node | ERROR 209 | 94,634 | 15 |
| transect | ERROR 209 | 6,250 | 1 |
| subcatchment snow pack | ERROR 209 | 5,329 | 5 |
| subcatchment outlet | ERROR 209 | 1,325 | 10 |
| unit hydrograph group | ERROR 209 | 924 | 5 |
| gage time series | ERROR 209 | 402 | 3 |
| pump curve | ERROR 209 | 249 | 6 |
| storage curve | ERROR 209 | 120 | 2 |
| unit hydrograph rain gage | ERROR 209 | 83 | 5 |
| outlet rating curve | ERROR 209 | 68 | 5 |
| custom shape curve | ERROR 209 | 36 | 3 |
| control premise node | ERROR 209 | 25 | 4 |
| inflow node | ERROR 209 | 23 | 4 |
| outfall stage series | ERROR 209 | 21 | 3 |
| co-pollutant | ERROR 209 | 18 | 4 |
| RDII node | ERROR 209 | 14 | 2 |
| dry weather pollutant | ERROR 209 | 13 | 2 |
| dry weather node | ERROR 209 | 9 | 5 |
| control action pump | ERROR 209 | 8 | 1 |
| cross-section link | ERROR 209 | 7 | 1 |
| subcatchment | ERROR 209 | 7 | 2 |
| inflow baseline pattern | ERROR 209 | 5 | 1 |
| groundwater node | ERROR 209 | 1 | 1 |
| inlet | ERROR 209 | 1 | 1 |
| inlet capture node | ERROR 209 | 1 | 1 |

### Cross sections EPA refuses

| Kind | EPA | Lines | Decks |
|---|---|---|---|
| refused: Geom1 (depth or diameter) <= 0 (211) | ERROR 211 | 12,539 | 27 |
| refused: unknown shape keyword (205) | ERROR 205 | 2,769 | 7 |
| refused: arc taller than the section (211) | ERROR 211 | 16 | 6 |
| refused at validation: force main roughness <= 0 (119) | ERROR 119 | 7 | 3 |
| refused: geometry not a number (211) | ERROR 211 | 2 | 1 |
| refused: barrels below 1 (211) | ERROR 211 | 2 | 1 |

### Other refusals

| Kind | EPA | Lines | Decks |
|---|---|---|---|
| duplicate name | ERROR 207 | 675 | 8 |
| unknown keyword CROWN_CUTOFF | ERROR 205 | 16 | 16 |
| unknown keyword AREAWEIGHT | ERROR 205 | 5 | 5 |
| unknown keyword BYPASS | ERROR 205 | 5 | 5 |
| unknown keyword DWF_GLOBAL | ERROR 205 | 5 | 5 |
| unknown keyword HYDRAULICWEIGHT | ERROR 205 | 5 | 5 |
| unknown keyword MAX_ITERATIONS | ERROR 205 | 5 | 5 |
| unknown keyword MIN_ITERATIONS | ERROR 205 | 5 | 5 |
| unknown keyword RDII_GLOBAL | ERROR 205 | 5 | 5 |
| unknown keyword RELAXATION | ERROR 205 | 5 | 5 |
| unknown keyword TOLERANCE | ERROR 205 | 5 | 5 |
| unknown keyword MAX_PROCESSORS | ERROR 205 | 4 | 4 |
| unknown keyword THETASTORAGE | ERROR 205 | 4 | 4 |
| unknown section | ERROR 205 | 4 | 3 |
| unknown keyword SAVEALLDATA | ERROR 205 | 2 | 2 |

Duplicate names here are defined by lines that differ, so which definition is meant is not clear.

### Rain gages left as they are

- `Hydrology/My_Lake.inp`: series NONE holds no rain
- `SWMM5_NCIMM/1100_H&H_Elements.inp`: series RG1 holds no rain
- `SWMM5_NCIMM/4430_Nodes_700_Subs.inp`: irregular tipping-bucket series: shortest step 1 s, typical steps minutes apart
- `SWMM5_NCIMM/Test7_continuous.inp`: series RG3 holds no rain
- `Semi_Real_Models/1100_H&H_Elements.inp`: series RG1 holds no rain

### SI-labeled decks not converted

- `VRough_Tests/vrough_tests_All_si_units.inp`: refused by EPA 5.2.4 before conversion (ERROR 205 at line 1897), as is its US twin, so a conversion cannot be checked by a run.
- `SWMM5_NCIMM/2YEAR_vsp_master_4.inp`, `XPSWMM/RAFTS.inp`, `SWMM5_NCIMM/usgs_5_pollutants.inp`, `Hydrology/RUNOFF37_SW5.inp`: each differs from its twin in more than the unit label, so which numbers are in which units is not clear from the files.

### Curves read as a type other than the one declared

EPA 5.2.4 checks a curve's type only for pumps (link.c:1494); storage units, dividers, outlets, custom shapes and weirs read whatever curve they name. 11 curves in 11 decks:

- `Matt_Anderson_Teams/greenville_exported_from_OlderSWMM5.inp`: curve 1114 declared PUMP1, read as STORAGE
- `RED_Files/sa_a511c502-68e3-4fac-af03-c26b5a471782_218_99_robert_dickinson_20200423_125407sim_job.inp`: curve 1114 declared PUMP1, read as STORAGE
- `Hydrology/Greenville_6LIDControls_All_LID_Usage.inp`: curve 1114 declared PUMP1, read as STORAGE
- `Greenville/Greenville_all_SWMM5_Features.inp`: curve 1114 declared PUMP1, read as STORAGE
- `Greenville/Greenville_all_SWMM5_Features_SI_Units.inp`: curve 1114 declared PUMP1, read as STORAGE
- `SWMM5_NCIMM/Gov_run.inp`: curve OUTLET declared PUMP4, read as RATING
- `SWMM5_NCIMM/405_H&H_Elements.inp`: curve 1114 declared PUMP1, read as STORAGE
- `SWMM5_NCIMM/Greenville_SI_1_Month.inp`: curve 1114 declared PUMP1, read as STORAGE
- `SWMM5_NCIMM/Greenville_EPA.INP`: curve 1114 declared PUMP1, read as STORAGE
- `SWMM5_1_014_Bug_Examples/10yearExportedInfoSWMM.inp`: curve 1114 declared PUMP1, read as STORAGE
- `Simon_EPA/Session25_Greenville_6LIDControls_All_LID_Usage.inp`: curve 1114 declared PUMP1, read as STORAGE

Curve 1114 in the Greenville family has volumes (multiples of 35.31 ft3) on its x axis, so the storage curve meant for node 1114 may be another curve.

### Still refused after the fixes, among the changed decks

- `Hydraulics/100_Control_Rules.inp`: ERROR 235: invalid infiltration parameters
- `Hydraulics/Sewer Model.inp`: ERROR 207: duplicate ID name DEVLIN
- `Hydrology/Greenville_6LIDControls_All_LID_Usage.inp`: ERROR 205: invalid keyword 
- `Hydrology/RUNOFF26_SW5.inp`: ERROR 141: Outfall 7 has more than 1 inlet link or an outlet link.
- `Hydrology/RUNOFF30_SW5_KW.inp`: ERROR 141: Outfall Node7 has more than 1 inlet link or an outlet link.
- `Hydrology/RUNOFF37_SW5.inp`: ERROR 141: Outfall Node7 has more than 1 inlet link or an outlet link.
- `Hydrology/RUNOFF8_SW5.inp`: ERROR 141: Outfall 7 has more than 1 inlet link or an outlet link.
- `LEW_update_v5113/739300.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/739300_with_storage.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/EXAM80_SW5.INP`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example1.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example1a.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example2a.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example2b.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example2c.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example3.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Example4.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Extran4mod.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/Jutras.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/LidRmvls.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/LidRmvls1.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/PP-Regen.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `LEW_update_v5113/SubcatchAdjust.inp`: ERROR 205: invalid keyword CROWN_CUTOFF
- `Matt_Anderson_Teams/greenville_exported_from_OlderSWMM5.inp`: ERROR 205: invalid keyword GENERAL
- `NCIMM_ROUTING/1000_H&H_Elements.inp`: ERROR 209: undefined object 2250
- `NCIMM_ROUTING/2D.inp`: ERROR 209: undefined object 2250
- `NCIMM_ROUTING/don.inp`: ERROR 207: duplicate ID name VCL
- `NCIMM_ROUTING/large_rivers.inp`: ERROR 207: duplicate ID name 125
- `NCIMM_Training/Session_4_50_Examples/Session38_100_Control_Rules.inp`: ERROR 235: invalid infiltration parameters
- `OWA_EXTRAN/EXAM1_ICM.inp`: ERROR 207: duplicate ID name 16009.1
- `OWA_USER/user2_custom_shape.inp`: ERROR 209: undefined object CustomShape
- `OWA_USER/user2_dummy.inp`: ERROR 134: Node TW08010 has illegal DUMMY link connections.
- `SWMM5_NCIMM/11030_Nodes.inp`: ERROR 203: too few items
- `SWMM5_NCIMM/1190_Nodes.inp`: ERROR 209: undefined object 2931518C#1
- `SWMM5_NCIMM/1405_Nodes.inp`: ERROR 209: undefined object MYSUBCATCHMENT
- `SWMM5_NCIMM/23754_Nodes.inp`: ERROR 235: invalid infiltration parameters
- `SWMM5_NCIMM/40_Subs_327_Links.inp`: ERROR 235: invalid infiltration parameters
- `SWMM5_NCIMM/4406_Nodes.inp`: ERROR 211: invalid number 
- `SWMM5_NCIMM/4430_Nodes_700_Subs.inp`: ERROR 159: recording interval greater than time series interval for Rain Gage DELHIMAINT.
- `SWMM5_NCIMM/4500_Nodes_1100_Subs.inp`: ERROR 235: invalid infiltration parameters
- `SWMM5_NCIMM/505_Nodes.inp`: ERROR 207: duplicate ID name DEVLIN
- `SWMM5_NCIMM/510_Nodes.inp`: ERROR 207: duplicate ID name DEVLIN
- `SWMM5_NCIMM/6070_Nodes.inp`: ERROR 209: undefined object 1.0
- `SWMM5_NCIMM/A5.inp`: ERROR 211: invalid number -0.320000
- `SWMM5_NCIMM/somerville.inp`: ERROR 207: duplicate ID name 125
- `Training/Exercise8_100_Control_Rules.inp`: ERROR 235: invalid infiltration parameters
- `Training/Exercise_40_Subs_327_Links.inp`: ERROR 235: invalid infiltration parameters
- `VRough_Tests/vrough_tests_All.inp`: ERROR 205: invalid keyword 
- `VRough_Tests/vrough_tests_All_si_units.inp`: ERROR 205: invalid keyword 
- `z1000Years/HALF_A_MiLLION.INP`: ERROR 205: invalid keyword MAX_PROCESSORS

### Census rows that remain by design

- 658 cross sections carry a size code in Geom3 with dimensions in Geom1 and Geom2. The census flags every such row; after A1 and A2 the dimensions are the code's own (pass A finds nothing left to change in all 77 decks).

## Two EPA SWMM 5.2.4 findings from this work

**1. SI snowmelt coefficients are read 3.24 times too strong.** snow.c, lines 305-306, as they are at v5.2.4:

```c
        Snowmelt[j].dhmin[k]     = x[0] * UCF(TEMPERATURE) / UCF(RAINFALL);
        Snowmelt[j].dhmax[k]     = x[1] * UCF(TEMPERATURE) / UCF(RAINFALL); 
```

UCF(TEMPERATURE) is 1.8 in SI (swmm5.c line 114, "deg C --> deg F"). A coefficient per deg C becomes a coefficient per deg F by dividing by 1.8; this line multiplies. Run check: Greenville converted with US x 25.4 / 1.8 reproduces the US runoff to 5.5e-8 relative; converted with the manual's US x 45.72 it does not.

**2. A transect's full-depth geometry depends on the last bit of a 50-step sum.** transect.c, as it is at v5.2.4:

```c
    dy = (ymax - ymin) / ((double)(transect->nTbl) - 1);     // line 278
    y = ymin;
    for (i = 1; i < transect->nTbl; i++)
    {
        y += dy;                                              // line 282
```

```c
        if ( Elev[k] >= y ) findFlow = TRUE;                  // line 443
```

After 50 additions the top level lands a few units in the last place above or below ymax. Below, the end walls count as above water and split the conveyance; above, they do not. The same transect in US units (RCV-2 from Greenville, 30 stations, in a one-conduit test deck) gives full hydraulic radius 4.46 ft and full flow 14,632.69 cfs; written in meters it gives 1.28 m (4.20 ft) and 397,159.45 L/s (14,025 cfs, 4.1% lower). Scaling by 2, which is exact in binary, keeps the result. `y = ymin + i * dy` with the last level set to ymax would remove it. In the Greenville SI conversion, 3 of its 11 transects (RCV-2, RCV-3, RCV-6) land on the other side of this test; their channels run at 11 to 15% of full depth in that deck, so the converted deck still matches its US reading to 1.5e-7.

## AI use

Claude (Anthropic) wrote the census and fix scripts, ran every check in EPA SWMM 5.2.4, made the edits and wrote this file, at Bob Dickinson's request. Bob is responsible for what is published.
