---
title: What EPA SWMM 5.2.4 reads differently from what a line says
type: concept
updated: 2026-12-09
sources: [S434]
tags: [swmm5, input, cross-sections, rainfall, verification]
reviewed: 2026-12-25
---
EPA SWMM 5.2.4 accepts some input lines and runs them as something other than what they say, with no error and no warning. The [1729 corpus census](corpus-census-against-epa-reader.md) found these readings in the 5.2.4 source and counted them in 4,540 decks; two were measured with runs [S434](../sources/S434-note-corpus-1729-census-epa524.md). Each is listed with the line of code that does it, as the source quotes it.

**An outfall's flap gate is dropped when the line names a route-to.** `outfall_readParams` reads the gate only when the line has exactly n tokens (`node.c:1392`, `if ( ntoks == n )`) and the route-to only when it has n + 1 (`node.c:1399`, `if ( ntoks == n+1)`), so a line with both never reads the gate [S434](../sources/S434-note-corpus-1729-census-epa524.md). In a one-conduit test against a fixed stage of 104 ft, the gate alone gave a minimum flow of 0.000 cfs and a maximum upstream depth of 2.000 ft; the same gate with a route-to gave -0.253 cfs and 4.685 ft, the same as no gate at all [S434](../sources/S434-note-corpus-1729-census-epa524.md). Only the two decks written to probe it carry it in the corpus, IO-09 of Caleb Buahin's code review among them [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**A constituent that starts with FLOW is read as FLOW.** In [DWF] and [INFLOWS], a constituent that names no pollutant goes to `match(tok[1], w_FLOW)` (`inflow.c:264`), which only checks that the word begins with FLOW. 8 FLOW_EXPANSION rows in one deck load as dry weather flow [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**A second row replaces the first.** Two rows read as FLOW for one node keep only the last; 4,747 nodes in 17 decks have more than one [S434](../sources/S434-note-corpus-1729-census-epa524.md). A second row for one object in [XSECTIONS], [SUBAREAS], [INFILTRATION] or [LOSSES] likewise leaves the last in place, 824 lines in 25 decks counting [COORDINATES] [S434](../sources/S434-note-corpus-1729-census-epa524.md). These two were read from the source, not run.

**An ellipse or arch with Geom2 = 0 becomes a standard pipe.** `xsect.c:553` (`if ( p[1] == 0.0 ) p[2] = p[0];`) copies Geom1 into the size-code slot, so Geom1 = 9.84 builds standard size 9 [S434](../sources/S434-note-corpus-1729-census-epa524.md). Greenville link 1307, written as a 9.84 ft vertical ellipse, runs as a 60 in by 38 in pipe [S434](../sources/S434-note-corpus-1729-census-epa524.md). 450 corpus lines in 75 decks do this, and 222 more give dimensions and a Geom3 size code, where the code wins [S434](../sources/S434-note-corpus-1729-census-epa524.md). See [Conduit cross-sections](conduit-cross-sections.md).

**A radius below half the width is raised to half.** For rect-round and modified baskethandle shapes, 101 lines in 20 decks [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**Barrels are an atoi stored in a char.** `link.c:253` to `255` read barrels with `atoi` and keep them as `(char)i`: 300 barrels runs as 44, and 200 becomes -56 and is refused at validation (IO-10 in the code review) [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**An asterisk is a name.** EPA reads `*` as "none" only for a divider's diverted link, a pump curve, a co-pollutant and an LID drain-to or report file; anywhere else it looks for an object named `*` and stops with ERROR 209 [S434](../sources/S434-note-corpus-1729-census-epa524.md). This is a refusal, not a silent reading, but it catches decks written for other readers: the OpenSWMM test decks write `*` for "no snow pack" [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**A refused shape is reported as a bad number.** When `xsect_setParams` refuses a section, `link.c:247` reports ERROR 211 "invalid number" with an empty string, so the message shows no number [S434](../sources/S434-note-corpus-1729-census-epa524.md).

**A gage that records faster than its series step loses rain.** EPA prints WARNING 09 and, with intensity data, applies each series value for one gage interval only [S434](../sources/S434-note-corpus-1729-census-epa524.md). Measured: a 15-minute gage on an hourly series received 1.000 in of 4.0 in [S434](../sources/S434-note-corpus-1729-census-epa524.md). 49 intensity gages in the corpus do this; Session 80 is the case already in [Closed balance, wrong answer: SWMM cases](closed-balance-wrong-answer-swmm.md).

**Limits.** Only the source at the v5.2.4 tag was read; whether any reading differs in other releases is not known from it [S434](../sources/S434-note-corpus-1729-census-epa524.md).
