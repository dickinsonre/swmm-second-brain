---
title: "S496: OpenSWMM threads with Robert Dickinson, full text, 1995 to 2026 (held outside the repository)"
type: source
raw: raw/openswmm/full-text-export-2026-11-05.held-out.md
kind: data
author: Robert Dickinson and the other posters, each named with the post
published: 2026-11-05
ingested: 2026-12-23
coverage: partial
read: [87, 89, 689, 737, 808, 812, 837, 839, 840, 841, 842, 844, 859, 862, 865, 870, 871, 872]
tags: [openswmm, forum, swmm4, extran, xp-swmm, swmm-history, held-out]
reviewed: no
---
**What it is.** Every post in the 2,879 openswmm.org threads Bob posted in: 12,443 posts, 4,014 filed under his name and 8,429 by other people, 20,001,359 bytes. The file is not in this repository. Bob keeps it out because it holds other people's posts ([S495](S495-note-openswmm-export-digests-only.md)). What stands in `raw/` is a stub with the file's size, SHA-256 and counts: [raw/openswmm/full-text-export-2026-11-05.held-out.md](../../raw/openswmm/full-text-export-2026-11-05.held-out.md). Each claim below links to its thread on openswmm.org, where the post can be read in full.

**How it was written.** Forum posts, each by the person named. The counts match the thread list in [S09](S09-openswmm-thread-list.md): 2,879 threads, 4,014 posts under Bob's name, 12,443 posts in all, 135 threads he started. A post has no date of its own; every post carries its thread's start date.

**Coverage: partial.** Read in full on 23 December 2026: the 18 threads dated 1995 to 1997 (70 posts, 22 of them filed under Bob's name, 52,868 characters). Not yet read: 2,861 threads. `python3 tools/openswmm.py --file PATH list --unread` lists them.

**Checked at ingest.** Nothing here was rerun. Three things were compared.
- Two of the 22 posts filed under Bob's name end with the signature "Tony Kuch, Software Applications Engineer" (threads 808 and 812). The account name is not proof of who wrote a post (Q162).
- One post filed under Bob's name (thread 865, post 3) only repeats the question. Thread 689 holds one reply by Reinhard Sprenger three times.
- Thread 89, dated 15 February 1995, says Bob "is presently at WP in Canberra". Bob dates his Canberra stay November 1991 to December 1992 ([S91](S91-note-q64-answers-canberra-barrels-post-link.md)). See Q161.

**Claims worth keeping, by thread**

*1995*
- [Thread 87](https://www.openswmm.org/Topic/87), "Extran". Mingchuan Ruan had enlarged SWMM 4.3 to 500 junctions; Runoff ran, Extran did not on 406 junctions and 445 conduits. Bob's answer: Extran's element count is conduits plus weirs, pumps, orifices and outfalls, so raise NW, NG and NEE in Tapes.inc to 600.
- Same post: XP Software had an Extran that "can run up to 40,000 conduits on a 16 MB machine"; the biggest model Bob had seen run was about 2,900 conduits. A 900-conduit model with a 4-hour hydrograph took 35 minutes on a P60, and a 600-conduit model with a one-day storm took 1 hour. He signs "WP and XP Software".
- [Thread 89](https://www.openswmm.org/Topic/89), "Interface files". Bill James asked how a SWMM binary interface file written by one compiler (Ryan-McFarland, the USEPA issue of Runoff) can be read by a program built with another (Watcom). Bob: XP-SWMM had a utility that read interface files from Ryan-McFarland, Lahey, Microsoft 16-bit, Microsoft 32-bit and Watcom. Anthony Kuch: XP converted through an ASCII file, with the batch file CONVTINT.BAT.

*1997: instability, surcharge and continuity in EXTRAN*
- [Thread 689](https://www.openswmm.org/Topic/689), "Fun with extran !", 13 posts. Ronald Kilmartin: a conduit on zero slope gave transients of 300 to 500 cfs on the rising limb while the flow was still free surface; they stopped once the pipe was under pressure.
- Bob's seven choices in that thread besides adding slope: lower the time step ("not just a function of the courant time step but of the filling 'speed' of the nodes"); change the maximum surcharge iterations and the surcharge tolerance; ramp the inflow hydrograph; set initial flows on the C1 line; use a hot start; put a small drop at the downstream end; try the enhanced explicit option on the B0 line.
- Kilmartin's report back: cutting the step from 20 s to 2 s changed nothing; changing iterations and tolerance by 50 percent either way changed nothing of note; a 0.2 ft step at the end of a 9 ft conduit set off a negative spike of about 400 cfs that travelled up six 9 ft conduits; taking the step out and raising Manning's n to make up for the added slope removed the transients; the enhanced explicit option made the spikes larger.
- Reinhard Sprenger, same thread: Runoff and Extran lose water on the rising limb and make water on the falling limb, so the printed continuity error is too small. His check: run until flows are near zero, note the time of peak, rerun and stop at that time.
- Sam Shamsi, same thread: each large Extran model needs its own set of control values; general rules about time step and tolerance do not carry from one model to the next.
- [Thread 841](https://www.openswmm.org/Topic/841), "Extran instabilities", started by Bob. He proposed a variable time step for Extran: "the logic is already set up in subroutine transx for the isol=2 solution" and could serve ISOL 0 and 1. The cause he names: one step sized for the smallest conduit at its highest velocity. XP-SWMM already had a variable step and scaled the change-of-area term by the ratio of this step to the last.
- Same post: Bob proposed a Preissmann slot for Transport. Transport defines a conduit shape with 51 numbers; "an extra 3 or 4 numbers" would add a slot, and Transport could then carry pressure flow as a screening model for Extran.
- [Thread 842](https://www.openswmm.org/Topic/842), "SWMM44 runtime error". Kilmartin's 380-conduit network, 24-hour run at a 2 s step, stopped near hour 13:30 with an overflow at XROUTE line 56. Michael Gregory and Bob both said to switch to ISOL = 1 (YROUTE); Bob: its conduit flows "are implicit and usually more stable". The ISOL = 1 run finished, at a 5 s step with SURTOL 0.02.
- Same thread, Bob: velocity is bounded at 50 ft/sec, so the overflow more likely came from an instability corrupting areas; set INTER to 1 to find where; the surcharged-node code in XROUTE and YROUTE needs a check for a zero denominator.
- [Thread 808](https://www.openswmm.org/Topic/808), "Extran continuity". The post filed under Bob's name and signed Tony Kuch: Extran's total outflow is the flow at outfalls plus the flow lost at the top of flooded manholes, not the sum of every node's outflow.

*1997: weirs, pumps and losses*
- [Thread 837](https://www.openswmm.org/Topic/837), "Surcharged weirs". Charles Moore: before SWMM 4.4 Extran took the surcharged weir's orifice coefficient from the flow at the step before surcharge, which could be near zero. SWMM 4.4 sets it so the orifice flow with a free outfall equals the weir flow when the depth reaches the top of the weir.
- Bob, same thread: he added Moore's change to XP-SWMM under the keyword MOORE_QCAL. On Dan Christian's test model the flow through the surcharged weir rose "from aroung 100 cfs to plus 1000 cfs".
- [Thread 870](https://www.openswmm.org/Topic/870), "Suggested new features for EXTRAN". Kilmartin asked for pump control by the head at a remote node and for a stage-discharge outfall. Bob: both were in XP-SWMM; the remote pump control was written by David Crawford and Virgil Adderly of CH2M Hill, who gave the code to Wayne Huber and to him; he would give the stage-discharge code and the changed Pump5 to Huber for SWMM 4.5.
- Moore, same thread: SWMM 4.4 has a pump type 4, a depth against flow rating curve with more than 3 points, and variable orifices that open or close on the head at any node.
- [Thread 871](https://www.openswmm.org/Topic/871). Bob: Extran's design flow and design velocity come from Manning's equation. In SWMM 4.4 the roughness is raised once, at the start, for entrance and exit losses; XPSWMM32 put the losses in the momentum equation at each step, and "this feature should be epa swmm version 4.5". Extran does not treat culverts differently from other conduits.

*1997: XP-SWMM and EPA SWMM side by side*
- [Thread 840](https://www.openswmm.org/Topic/840), started by Bob. DOS xp-swmm was built with PowerStation 1.00 and wrote real*4 binary interface files; Windows xp-swmm32 was built with PowerStation 4.00, then Digital Visual Fortran 5.0, and wrote real*8 files. A DOS interface file does not run in xp-swmm32. With every variable double precision, "if the error was 1 percent in the dos version it will be near 0.1 percent in the windows version". Wayne Huber's reply: EPA CEAM would use Lahey Fortran 90, and he would use what EPA used.
- [Thread 839](https://www.openswmm.org/Topic/839) and [thread 844](https://www.openswmm.org/Topic/844). Sam Shamsi asked for a way to write an EPA SWMM input file from XP-SWMM. Bob sent a DOS converter for SWMM 4.4, `epaconv xpswm.dat`, which wrote `xpswm.epa`; it did not convert the statistics and rainfall data files. Shamsi then proposed that an interface run EPA's own executable; Bob said that was possible in the `solve=dos` mode of xp-swmm32 with a few changes.
- [Thread 737](https://www.openswmm.org/Topic/737), "Modeling sealed manholes". Bob: xp-swmm had three bolted-manhole variations, set by `boltmh`, `boltmh1` or `boltmh2` on the swmmd line of xpswm.bat; the third uses the raised water surface as the hydraulic grade line and "is best for force mains".
- [Thread 859](https://www.openswmm.org/Topic/859), "XP-SWMM EXTRAN pollutant routing". Bob's procedure: pollutant data go in Transport's global data, the Transport and Extran layers are solved together with the setting EXTRANWQ, and it works only with a Runoff interface file that carries pollutant loads. Hydraulics are read in the Extran layer and pollutants in the Transport layer.
- [Thread 862](https://www.openswmm.org/Topic/862). Bob: the manhole radius boxes on the conduit profile dialog are for plotting only.
- [Thread 865](https://www.openswmm.org/Topic/865), "Looking for EPA SWMM 4.0". Bob: "I have copies of versions 4.04 and 4.05 from 1989 and 1990"; he kept no 4.0, which he remembers as "somewhat transitory".
- [Thread 872](https://www.openswmm.org/Topic/872), started by Bob. He wrote `g14rain.for` to read a newer EarthInfo rainfall export and sent it to Wayne Huber; the EarthInfo formats kept changing in station-number digits and decimals per line.
- [Thread 812](https://www.openswmm.org/Topic/812). Filed as started by Bob, signed Tony Kuch: in continuous simulation Horton's maximum rate may not fully recover between storms, so users cut the Horton rate to half or less of an event value; the writer preferred Green-Ampt.

**Feeds:** [OpenSWMM.org (the forum)](../entities/openswmm-forum.md), [Continuity is not validation](../concepts/continuity-is-not-validation.md), [Weirs and outlets](../concepts/weirs-and-outlets.md), [EXTRAN's three solvers: XROUTE, YROUTE, ZROUTE](../concepts/extran-solvers-xroute-yroute-zroute.md), [Preissmann slot and surcharge](../concepts/preissmann-slot-and-surcharge.md), [SWMM version history, 1969 to 2026](../concepts/swmm-version-history.md), [Block architecture and interface files](../concepts/block-architecture.md), [Open questions](../open-questions.md).
