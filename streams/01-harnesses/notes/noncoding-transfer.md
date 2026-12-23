# scout01 notes: does the harness matter outside coding, with the model fixed?

Claims: streams/01-harnesses/claims/scout01.jsonl (26 records, IDs 01-scout01-01 to 01-scout01-26). Helper name: scout01. No claims were saved under "noncoding-transfer"; this note is also copied to notes/noncoding-transfer.md at the coordinator's request.

## What exists
Recent non-coding harness comparisons: LongMemEval-S memory QA (2605.15184), Harness-Bench general and multimodal work tasks (2605.27922), HAL (2510.11977), Harvey's legal agent benchmark via the Parthenon harness (2606.04602), PatentAgentBench (2610.35031), HERCULEAN finance (2605.14355), ShellBench everyday tasks (2611.32946), kw-bench SAP finance reconciliation (2610.36405), AARRI-Bench research lifecycle (2606.07462), EvoCowork office tasks (2610.14828), Beaver scientific curation (2606.21005), NTSB aviation event extraction (2612.04222), and an AI R&D study (2608.13417).

## What works, what does not
- Harness effects are large in some non-coding tasks. Memory QA: Opus 4.6 scored 93.1 with a custom harness (Chronos) and 76.7 with Claude Code (01-scout01-03). Office tasks: Claude Code 42.25 vs OpenCode 25.04 and OpenHands 22.21 (01-scout01-23). Curation: Beaver 81.0 vs Codex 58.6 (01-scout01-24).
- Harness effects are small or absent in others. ShellBench: spread across models median 47.9 points vs 8.3 across harnesses (01-scout01-18). Aviation extraction: 39.02 to 40.54 across three harnesses, within noise (01-scout01-01, -02). AI R&D: harnesses mainly change reliability, not best-of-3 or model order (01-scout01-25).
- A general coding harness on a legal task is not clearly worse. Parthenon beats Codex or Claude Code by 7.4 to 13.8 points with the same solver (01-scout01-11), but the strongest baseline (Claude Code, Sonnet 4.6) is close to Parthenon on all-pass (11.8 vs 11.99; 01-scout01-12).
- Model choice often moves scores as much as harness choice (01-scout01-13, -14).

## Surprises
A coding CLI on a non-home model can score zero: Claude Code and Codex on DeepSeek v4.1 Flash both scored 0.00 on kw-bench, while OpenCode scored 0.542 (01-scout01-20).

## Caveats
Most headline harness wins come from the authors' own harness, which is a conflict (Parthenon, Beaver, ShellBench where OpenClaw maintainers are authors). Many runs are single runs with wide intervals (about ±5 points on aviation). Some derived gaps are our arithmetic and are labelled "derived" in the limits field.

## Still open
- No same-model harness ablation found for GDPval, BrowseComp or long-form writing.
- HAL's GAIA result (generalist wins in 12 of 16 models) appears only in a secondary blog; not verified in the paper.
- Licences: verified MIT or Apache 2.0 for gpt-researcher, storm, MetaGPT (with Data Interpreter), DB-GPT, OpenContracts, smolagents, open_deep_research and harness-bench. camel-ai/owl LICENSE was not retrievable (404), so it is unverified. Lavern, nao, Agentic Data Scientist, dsagent, DeepAnalyze and PAKTON are from search snippets only.

## Sources not opened
- Live browsing: https://arxiv.org/abs/2605.28721 and https://arxiv.org/abs/2606.00408 (LiveBrowseComp leads)
- GAIA scaffold study: https://arxiv.org/abs/2606.08529 (a near-duplicate was already saved by another helper)
- Our reading: the harness effect is task- and model-dependent. Non-coding harnesses matter most for memory, finance and curation, and least for everyday or extraction tasks.
