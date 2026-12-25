---
title: "Comparing models: what the comparison assumes"
type: concept
updated: 2026-12-08
sources: [S428, S424, S425, S426, S273, S399, S185, S192, S41, S431]
tags: [model-comparison, verification, validation, swmm5, ai]
reviewed: 2026-12-25
---
Bob's claim, in paraphrase: people do not know how to compare models, because they make too many assumptions and engage in wishful thinking [S428](../sources/S428-note-comparing-models-assumptions.md). At his request Claude made the argument from this wiki's pages; the claim is his, the argument below is Claude's synthesis, and each case cites where it comes from. Seven habits, each with a case.

**1. Agreement taken for truth.** Five translations of EPA SWMM 5.2.4 match it byte for byte on 38 of 38 models [S424](../sources/S424-note-gate38-fast-ports.md). That proves they copy EPA, not that EPA is right: in EPA's own `xsect.c`, a 1.5 ft triangle in a 1 ft rect-triangular section runs with no warning and a full area of 0.50 ft2 against 0.667 ft2 [S425](../sources/S425-swmm5-xsect-lean-readme.md) [S426](../sources/S426-note-formal-proofs-citations-checked.md). Agreement between engines that share code is regression testing [S273](../sources/S273-agreement-is-the-null-summary.md).

**2. A clean continuity error taken for a right answer.** In [Quiet Failure](../entities/quiet-failure.md), five broken models report continuity errors of -0.027 to -0.062 percent with no warnings, while 58.8 to 88.2 percent of conduits move past a tenth of their peak in the three worst faults; halving the RDII gives the error closest to zero [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md).

**3. "The same options" taken on trust.** Two of the 2006 report's SWMM 4 against SWMM 5 differences came from different assumptions, among them Type 1 pump wet wells, which SWMM 4 never lets flood and SWMM 5 does [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). A weir surcharge flag moves EXTRAN4's peak depth from 12.03 to 20.28 ft [S192](../sources/S192-swmm-qa-report-bench-app-md.md). SLOT against EXTRAN surcharge moves the median conduit 1.06 %, between the 0.509 % and 1.25 % of raising Manning's n by 2 % and 5 % [S273](../sources/S273-agreement-is-the-null-summary.md); about 4 % in n (our interpolation).

**4. Summaries read as the answer.** The medians in [Agreement Is the Null](../entities/agreement-is-the-null.md) hide the worst instants; one conduit moved 80 % [S273](../sources/S273-agreement-is-the-null-summary.md).

**5. A run that finishes taken for a valid model.** At the 2006 report's large steps SWMM 4 finished with continuity errors of 34.4 %, over 800 % and 619 % [S192](../sources/S192-swmm-qa-report-bench-app-md.md).

**6. Wishful thinking in the tools.** The first version of the [SWMM QA Report Bench](../entities/swmm-qa-report-bench.md) drew synthetic curves; version 2.0.0 removed every generator after Bob asked why the charts did not match the paper [S192](../sources/S192-swmm-qa-report-bench-app-md.md). Published SWMM agents are scored on tasks done, 59 of 60 for the best model on Astlingen, and LLM-written specifications for buggy code tend to follow the bug [S426](../sources/S426-note-formal-proofs-citations-checked.md). See [AI agents that drive SWMM](ai-agents-that-drive-swmm.md).

**7. No null control and no positive control.** Three Quiet Failure runs are byte-identical, so its noise floor is zero [S399](../sources/S399-quiet-failure-app-md-v1-1-0.md). A Fortran build allowed fused multiply-add differs from EPA on 87 of 480 models, which shows the gate can see a one-rounding change [S41](../sources/S41-swmm5-go-readme.md). See [Gate blind spots](gate-blind-spots.md).

**What a comparison needs** (Claude's list, from the cases above): the expected answer written before the run; every option named, defaults included; a null control and a positive control; `.out` compared, not only `.rpt`; differences put on one scale, such as the equivalent change in Manning's n; the worst element as well as the median; a statement of what it does not show. Validation needs observations [S273](../sources/S273-agreement-is-the-null-summary.md).

**Where the argument stops.** It has been done properly: Rossman's 2006 report ran twenty networks with equivalent options, judged them on flow balances, scatter plots and time series, and traced each difference to its assumption [S185](../sources/S185-epa-swmm5-qa-report-dynamic-wave-2006.md). See [SWMM 4 against SWMM 5: the 2006 quality assurance tests](swmm4-versus-swmm5-qa-2006.md).

**Added 8 December 2026.** Quiet Failure 1.2.0 tests the assumption that one engine is the truth. Against an analytical channel, EPA and OpenSWMM 6 dynamic wave are within 0.02 in (0.4 mm; conversion ours) and kinematic wave is 3.60 ft (1.097 m) off; against a second code, EXTRAN 4.4H, the ranking of methods holds but the two codes part on pumps [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). Its own limit: "All of this is agreement with EPA dynamic wave, not accuracy" [S431](../sources/S431-quiet-failure-app-md-v1-2-0.md). See [How far each routing method gets you](routing-methods-how-far-each-gets-you.md).

See [Continuity is not validation](continuity-is-not-validation.md), [Formal proofs for SWMM](formal-proofs-for-swmm.md).
