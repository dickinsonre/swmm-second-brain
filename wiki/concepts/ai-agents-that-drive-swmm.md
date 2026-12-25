---
title: AI agents that drive SWMM (published work, 2026)
type: concept
updated: 2026-12-08
sources: [S426, S427, S429]
tags: [ai, ai-agents, mcp, swmm5, calibration]
reviewed: 2026-12-25
---
Four works published in 2026 put a language model in front of EPA SWMM. A Claude answer cited them to argue that Bob need not build this plain-English layer again (AI-written passage) [S427](../sources/S427-note-formal-proofs-claude-answer.md). What each source says was then read and checked [S426](../sources/S426-note-formal-proofs-citations-checked.md).

| Work | What it does | Numbers | How far it was checked |
|---|---|---|---|
| SWMM-Agentic, Journal of Environmental Management | One tool-augmented agent calls documented functions to configure, run and analyze SWMM | Astlingen benchmark, 60 tasks (20 static, 20 dynamic, 20 scenario), three models, 180 runs: DeepSeek-V3.2-Exp 59 of 60 (98.3 %), Qwen3-236B 58 of 60 (96.7 %), Qwen3-14B 45 of 60 (75.0 %) | read through a published summary, not the journal page |
| SWMM-MCP, HIC 2026 | An MCP server built with Fast-MCP on the SWMM-API and pySWMM libraries: query, edit, run and visualize models in natural language. KWR's report names Meagan Tobias, University of Michigan | three LLM configurations on one benchmark model; "LLM selection significantly affects task efficiency" | abstract and KWR post read |
| Agentic SWMM, AI for Engineering (MDPI), published 9 June 2026 | A "verification-first" framework in which "agents can coordinate tasks, while model execution stays deterministic" | none taken | the project's own pages; the paper not read |
| Multi-agent calibration, Water Science and Technology (doi 10.2166/wst.2026.365) | Calibration through a supervisor and three specialist agents, per the answer | none | page not reached; not confirmed (Q133) |

All rows from [S426](../sources/S426-note-formal-proofs-citations-checked.md). A HIC 2026 abstract by Katharina Teuber also reports a multi-agent framework that calibrates EPA-SWMM models about as well as an automatic calibration routine; whether it is the same work as the last row is not known [S426](../sources/S426-note-formal-proofs-citations-checked.md).

**What they measure.** The answer's reading: "From their abstracts, these score how well the agent drives SWMM, not whether the engine is right. That is your lane." (AI-written passage) [S427](../sources/S427-note-formal-proofs-claude-answer.md). The numbers that were confirmed are of that kind: tasks completed, and task efficiency by model [S426](../sources/S426-note-formal-proofs-citations-checked.md). Whether the engine itself is right is the subject of [Formal proofs for SWMM](formal-proofs-for-swmm.md) and [Agreement Is the Null](../entities/agreement-is-the-null.md).

**One rule they share with Bob's apps.** In Agentic SWMM the numbers come from the deterministic engine, not from the language model [S426](../sources/S426-note-formal-proofs-citations-checked.md). Bob's apps on the same layer: [Socratic Engine Chat (app)](../entities/socratic-engine-chat.md) and [OpenSWMM MCP Repo Viewer (app)](../entities/openswmm-mcp-repo-viewer.md).

See [What the AI raised that Bob did not have in mind](ai-raised-findings.md), [Calibration, validation and uncertainty](calibration-validation-uncertainty.md).

**A guide rather than a driver.** [Openswmm-mentor (SWMMVis plugin)](../entities/openswmm-mentor.md), announced by HydroCouple on 8 December 2026, puts an assistant beside the SWMMVis workspace that "only guides" and "never touches your model"; it explains, answers questions (its "Ask Bob" mode draws on this second brain), flags doubtful settings before a run and records the session as an SOP [S429](../sources/S429-press-openswmm-mentor-post.md). The four works above have the model run SWMM; this one leaves the running to the person.
