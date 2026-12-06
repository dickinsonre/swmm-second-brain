# The formal-proofs answer checked: the Lean findings hold on the v5.2.4 tag, and five of eight outside citations say what the answer says

**Status:** checked against the files, runs and pages named below; three citations not reached; the Lean proofs not rebuilt here
**Date:** 2026-12-05

## What was done
At Bob's word "EXPAND THIS FOR MY SECOND BRAIN" (4 December 2026), Claude (Anthropic, Opus 5.5) checked the answer filed as `formal-proofs-for-swmm-claude-answer-2026-12-04.md` against three things:

1. Bob's public repository dickinsonre/swmm5-xsect-lean at commit ae9349a1e5 (2026-11-25 16:20:58 -0500), cloned without credentials. Its README is filed beside this note as `swmm5-xsect-lean-readme-2026-11-25.md` (SHA-256 begins 409dc120e6bde3c3, the same as the file in the clone).
2. The EPA repository USEPA/Stormwater-Management-Model at the v5.2.4 tag (commit 7952ca8379, 2023-10-10) and at commit 07c371f8a0 (2025-02-23).
3. The pages the answer cites, through web search and web fetch.

It ran one probe program and five small models, listed below. It ran no model of Bob's.

## 1. The Lean repository
- Theorem declarations, counted with grep: `Data.lean` 31, `Lookup.lean` 35, `Analytic.lean` 12; 78 in all, as the README says. The toolchain file names `leanprover/lean4:v4.24.0`.
- Not rebuilt. The Lean installer downloaded, but this session's network proxy refused the download of the 4.24.0 toolchain from GitHub releases (HTTP 403). So "kernel-checked" rests on the README, not on a build made here.

## 2. Which EPA source the proofs read
The README names commit 07c371f. That commit descends from the v5.2.4 tag. Between the two, `src/solver/` differs in three files only (`CMakeLists.txt`, `hotstart.c`, `statsrpt.c`; 2 insertions, 17 deletions). `xsect.c`, `xsect.dat` and `swmm5.c` are identical in both, and the lines the README quotes are at the line numbers it gives: `xsect.c` 300, 310, 340, 392, 407 and 1499 to 1504; `swmm5.c` 1593.

## 3. Section-factor table peaks in `xsect.dat` (v5.2.4 tag), read with a short script

| Table | Peak | Index of peak | Entry 48 | Entry 49 |
|---|---:|---:|---:|---:|
| S_Egg | 1.06517 | 48 | 1.06517 | 1.0538 |
| S_Horseshoe | 1.07694 | 48 | 1.07694 | 1.07562 |
| S_SemiEllip | 1.05 | 49 | 1.04543 | 1.05 |
| S_Catenary | 1.05 | 48 | 1.05 | 1.05 |
| S_Gothic | 1.065 | 48 | 1.065 | 1.055 |
| S_BasketHandle | 1.06078 | 48 | 1.06078 | 1.055 |
| S_SemiCirc | 1.06637 | 48 | 1.06637 | 1.06 |

Against the `sMax` multipliers in `xsect.c` (1.065 egg, 1.077 horseshoe, 1.045 semi-elliptical): (1.06517 - 1.065) / 1.06517 = 0.016 % low; (1.077 - 1.07694) / 1.07694 = 0.0056 % high; (1.05 - 1.045) / 1.05 = 0.48 % low. These agree with the README's 0.016 %, 0.006 % and 0.48 %. The arithmetic is Claude's.

## 4. The egg-shaped jump, by hand
`S_Egg` begins 0, 0.00295, 0.01331. The quadratic correction in `lookup()` has the factor 0/2 - 0.00295 + 0.01331/2 = 0.003705. At the left end of the first segment the corrected slope is proportional to 0.00295 - 0.003705 = -0.000755, which is -151/200000. The corrected value turns positive at x/δ = 0.000755/0.003705 = 0.20378 of the first segment; with δ = 1/50 that is A/Afull = 0.0040756 (151/37050 = 0.00407557). The linear value there is 0.00295 x 0.20378 = 6.0115e-4. All agree with the README. The arithmetic is Claude's.

## 5. The engine probe, run on the v5.2.4 tag
The repository's `engine/probe.c`, built against `src/solver` at the v5.2.4 tag with gcc 13.3.0, `-O2 -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0`, x86-64 Linux, glibc 2.39. Output for a 1 ft egg (aFull 0.5105000000, sFull 0.1705495570, sMax 0.1816352782):

| A/Afull | S/Sfull |
|---:|---:|
| 0.0040000000 | 5.900000000000e-04 |
| 0.0040755000 | 6.011362500000e-04 |
| 0.0040755735 | 6.011470971500e-04 |
| 0.0040755736 | 1.915519392409e-12 |
| 0.0040760000 | 1.610019999981e-08 |
| 0.0050000000 | 4.281250000000e-05 |
| 0.0060000000 | 1.069500000000e-04 |
| 0.0070000000 | 1.896125000000e-04 |
| 0.0200000000 | 2.950000000000e-03 |

For RECT_TRIANGULAR with full depth 1 ft, top width 2 ft and triangle height 1.5 ft, `xsect_setParams` accepted the section (returned 1) and gave aFull 0.500000 ft2, while `xsect_getAofY` at full depth gave 0.666667 ft2 and `xsect_getWofY` gave 1.333333 ft against wMax 2.000 ft.

## 6. The five rect-triangular models, run on the v5.2.4 tag
`runswmm` from the v5.2.4 tag, CMake Release (`-O3`) with `-U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0`, gcc 13.3.0. The repository's `engine/rt_*.inp`: one 400 ft conduit, Manning's n 0.013, full depth 1 ft, top width 2 ft, 1 cfs constant inflow, dynamic wave, 2 hours. Only the triangle height changes.

| Triangle height (ft) | Result | Full Area (ft2) | Full Flow (cfs) | Max/Full Flow | WARNING lines | Flow routing continuity error (%) |
|---:|---|---:|---:|---:|---:|---:|
| 0.5 | ran | 1.50 | 3.73 | 0.27 | 0 | -1.105 |
| 1.0 | ran | 1.00 | 2.00 | 0.50 | 0 | -0.979 |
| 1.5 | ran | 0.50 | 0.65 | 1.54 | 0 | -0.932 |
| 2.0 | ERROR 119: invalid cross section for Link C1 | | | | | |
| 3.0 | ERROR 119: invalid cross section for Link C1 | | | | | |

The README's finding 2 reproduces on the tag: at 1.5 ft the run gives no warning and reports a full area of 0.50 ft2. The README's finding 4 (`realpath` and `_FORTIFY_SOURCE`) was not rerun: the build above turns fortify off, which avoids it.

## 7. The outside citations

| # | What the answer says | What the source says, as read | Verdict |
|---|---|---|---|
| 1 | 1,403 C programs checked with Frama-C; buggy code drags an LLM-written spec along with it | arXiv 2610.32053, Wenhan Wang, Shiming Chen, Zeyu Sun and Shenghua Feng (Institute of Software, Chinese Academy of Sciences; Beijing Jiaotong University), "Are LLM-Generated Formal Specifications Faithful to Their Requirements? A Study on Bimodal Formal Specification Generation". 1,403 programs from 500 programming-contest problems, 500 correct and 903 incorrect. On incorrect code, LLM generation "may erroneously pass verification by producing weak or implementation-misled specifications"; among false positives, misled specifications outnumber weak ones for all three models; only about 24 to 26 % of incorrect implementations get a specification both valid and consistent with the requirement. A search result names Frama-C 32.0 with the WP plug-in as the verifier. | confirmed |
| 2 | WarpX and Smilei had boundary and initialization errors that energy-balance checks missed, found once Lean-proved lemmas gave reference values | arXiv 2611.23319, Bowen Zhu and Jian Wu (Xi'an Jiaotong University), "Reusing formal Vlasov-Maxwell proofs to certify plasma solver outputs". Abstract: "boundary and initialization errors in WarpX and Smilei that global energy checks missed." WarpX: an 80 mm domain was too small; every baseline run passed the 0.5 % box-energy check yet reversed the sign of B_z at a probe. Smilei: sampling the initial pulse on the staggered grid made a spurious axial field in vacuum. The reference values come from Lean proofs built on OpenAI's exterior-comparison lemma, with outward-rounded quadratures. | confirmed |
| 3 | Up to 98.3 % success on 60 Astlingen queries | Journal of Environmental Management, "Automating SWMM-based stormwater modelling and analysis through a tool-augmented single-agent system" (SWMM-Agentic), read through a Chinese summary at ebiotrade.com dated 2026-08-05, not the journal page. 60 tasks on the Astlingen benchmark (20 static, 20 dynamic, 20 scenario), three LLMs, 180 runs: DeepSeek-V3.2-Exp 59 of 60 (98.3 %), Qwen3-236B 58 of 60 (96.7 %), Qwen3-14B 45 of 60 (75.0 %). | confirmed; 98.3 % is the best of three models |
| 4 | Calibration through a supervisor and three specialist agents | IWA Water Science and Technology doi 10.2166/wst.2026.365: page not reached (refused by the fetch tool's allowlist; search did not find it). A HIC 2026 abstract by Katharina Teuber, "Multi-Agent LLM Framework for Autonomous Calibration of Urban Drainage Models", reports a multi-agent LLM framework that calibrates EPA-SWMM models with performance comparable to an automatic calibration routine. It does not describe a supervisor and three agents, and whether it is the same work is not known. | not confirmed |
| 5 | An MCP server for SWMM was shown at HIC 2026 | KWR news post "Agentic water modelling took the spotlight at HIC 2026", dated 2026-07-08, read through the site's WordPress JSON in a search result: a section "MCP server for SWMM" names Meagan Tobias from the University of Michigan. The IAHR abstract "SWMM-MCP": built with Fast-MCP on the SWMM-API and pySWMM libraries; query, edit, run and visualize models in natural language; three LLM configurations compared on a benchmark model; "LLM selection significantly affects task efficiency". | confirmed |
| 6 | In the Agentic SWMM paper the numbers come from the engine, not the language model | MDPI AI for Engineering doi 10.3390/aieng1010005. The project's PyPI and MCP-registry pages say the paper was published on June 9, 2026, call the framework "verification-first", and say "agents can coordinate tasks, while model execution stays deterministic". The paper itself was not read. | confirmed in substance, from the project's own pages |
| 7 | An MIT-licensed Lean 4 library formalized from LeVeque and Higham, with no shallow-water or Saint-Venant module | github.com/the-numerical-proving-ground/lean-computational-mathematics: page not reached (refused by the fetch tool's allowlist; search did not find it) | not confirmed |
| 8 | A skeptic of AI mathematics grants that search often exists only because of how a problem was first written down | singulargrit.substack.com essay: not found by search, not reached | not confirmed |
| 9 | "Your Ramanujan's Pipe series replacing a lookup" | No page of the second brain names a Ramanujan's Pipe series | not checked |

## What would change it
A build of the Lean files (`lake build`) with other results; a newer commit of either repository; the three pages not reached.

## Source
As above. Written by Claude (Anthropic, Opus 5.5) at Bob's request. Sections 1, 2, 5 and 6 copy command output; sections 3 and 4 hold Claude's arithmetic; section 7 copies what the fetched pages and search results said, read through a web tool's summaries and not the full papers.
