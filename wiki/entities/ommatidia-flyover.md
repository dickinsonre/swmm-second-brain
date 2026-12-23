---
title: "Ommatidia Flyover (app)"
type: entity
updated: 2026-12-23
sources: [S359, S487]
tags: [apps, swmm5, out-reader, 3d]
reviewed: 12/1/2026
changed_after_review: "2026-12-23 (S487 ingest): Added paragraph: version 1.4.2"
---
Bob's app Ommatidia Flyover: a compound-eye organism that flies over a SWMM model to where flow is peaking. Version 1.4.1, 2026-11 [S359](../sources/S359-ommatidia-flyover-summary.md). Its `links:` line names no live Netlify address [S359](../sources/S359-ommatidia-flyover-summary.md).

**A caution about its source.** The page ships no technical summary. [S359](../sources/S359-ommatidia-flyover-summary.md) was written by Claude on 18 November 2026 from the page, with nothing rerun, and Bob marked it reviewed on 18 November 2026 (Q116, settled).

**What the summary says** [S359](../sources/S359-ommatidia-flyover-summary.md)
- A compound-eye creature that flies over a SWMM model and goes where flow is peaking. The map outside its lenses is the model; the picture inside each lens is the run: bright dots for a parcel running off, dashes for moving water, line width for the share of a pipe filled, white dashes for a full pipe, orange for a flooding node, and two numbers in feet (the nearest node's invert over the nearest pipe's length). It works as a page and as one file to add to other apps.
- Its .out reader matched 8,875,800 values across four models (the Bellinge test network included) against the SWMM Results Kit reader with 0 wrong; 5 of 5 lens depths matched the .out with 0 ft difference; 400 printed lens numbers and 448 node and 448 pipe labels matched a separate .inp parser. A regression suite of 31 cases built from an outside review: version 1.3 passes 0, version 1.4 passes 31.
- .out reader: 8,875,800 values across four models, 0 wrong. Lens readings: 5 of 5 depths with 0 ft difference.
- Regression suite: 31 cases from the outside review (1.3 passes 0, 1.4 passes 31).
- Numbers in the lenses: 400 at the default size on four models, 0 wrong (Bellinge is metric and its labels convert to feet; the smallest text is 7.7 px). Full labels at a 36 px lens: 448 node and 448 pipe labels, 0 wrong, none of 1,792 rows overflowing. ID tags on the map: 362, 0 wrong, 0 overlaps, 0 off the map.
- Size: in normal flight on a 1,200 px map, the fly spans 11.1% to 18.1% of the model's long side across the four models; a separating-axis test on all 676 convex parcels.

**How to use it, as the summary puts it.** Use it to see where a model's runoff and flow peak, as a pointer. A bright lens gives no depth on the ground; the track is an average of votes and can sit over a block with no pipe; between saved reports the app draws a straight line. [S359](../sources/S359-ommatidia-flyover-summary.md)

**What it does not show.** As the page lists it: no depth on the ground from a bright lens; the track is a pointer, not a path; lens numbers belong to the node and pipe nearest the +, which can sit just outside the patch a lens shows; ID tags skip any that would overlap, so one pass does not show every ID; between saved reports the app interpolates, and SWMM computed nothing there. [S359](../sources/S359-ommatidia-flyover-summary.md)

See [Apps summarized on 18 November 2026: papers, AI and films about the work](../concepts/apps-from-pages-papers-ai-and-films.md), [SWMM Results Kit](swmm-results-kit.md), [Bellinge (app)](bellinge-app.md).

**Added 23 December 2026: version 1.4.2.** The app now ships its own summary and has a live address, https://ommatidia-flyover.netlify.app [S487](../sources/S487-ommatidia-flyover-app-md-v1-4-2.md). Its synthetic demo town, run in EPA SWMM 5.2.4 with 2.7 in of rain, floods 46 nodes when the storm walks to the outfall and 147 when the rain falls at once (1.2 against 14.5 ac-ft) [S487](../sources/S487-ommatidia-flyover-app-md-v1-4-2.md). The engine and `ommatidia.js` are those of 1.4.1 [S487](../sources/S487-ommatidia-flyover-app-md-v1-4-2.md).
