# Stream 08, helper hetero-papers: expensive orchestrator with cheaper workers

## What exists
Few 2025 to 2026 papers test an expensive orchestrator with cheaper workers and report both cost and quality. Most that do compare against the orchestrator alone or the strongest model, not against one mid-priced model. Claims are saved in `streams/08-strong-brain-cheap-workers/claims/hetero-papers.jsonl` (20 claims).

## What works
- **Training-free delegation (2612.02273).** Haiku 4.5 or Kimi 2.6 orchestrating three cheap delegates cut median cost by 13.0% to 13.6% on SWE-Bench Pro and 44.8% to 82.6% on c-CRAB, with no significant change in resolve rate (n=100). Haiku 4.5 alone is itself a mid-priced single model, but the paper has no delegate-only arm.
- **ManagerWorker (2603.26458).** Sonnet 4.6 manager with GPT-5-mini worker resolved 62% against 60% for Sonnet alone, with about 90% of tokens on the cheap model. Single author, n=200, one run.
- **UniMASO (2610.31743).** Heterogeneous team scored 70.40 at token-weighted cost 30.92, against 66.68 at 31.50 for a single DeepSeek-V4-Pro agent. Costs are relative token units, not dollars.
- **RLM-Cascade (2606.22840).** Cheap draft plus Opus verifier cut API cost 45.8% against direct Opus (all-time) and 32.0% (current run). 64 to 70% of requests skip Opus. Quality 100% vs 95% on 20 tasks.

## What doesn't, and when
- **Mixed MAS loses on accuracy (2612.28759).** On BrowseComp-Plus at the 1x budget, Sonnet 5 coordinator with Haiku 4.5 workers scored 50.0% at $0.49, against 79.6% at $1.25 for Sonnet 5 alone. The authors call this "one pairing" and make no general claim.
- **Cheap-only manager (2603.26458).** Weak manager on weak worker, 42% vs 44% for weak alone (n=50).
- **Cascades vs strong model (2602.19509 v4).** With Llama-3.3-70B as the strong model, the GSM8K cascade scored 84.76% against 95.53% for always calling the strong model. Its cost was $0.208 per 1,000 questions against $0.035 for the cheapest small model alone.
- **Routers vs best single model (2601.07206).** Several routers, including OpenRouter, did not beat the Best Single model and did not reliably cut cost without losing quality.

## Surprises
- No paper found reports an orchestrator-plus-cheap-workers arm against one mid-priced model alone with dollar cost and quality. That gap is the main finding.
- In the ManagerWorker paper total tokens rose (about 67K vs 30K); savings came only from price difference.
- 2612.02273 and AgentRouter both report savings mostly from skipping expensive calls on easy steps, not from better delegation.

## Still open
- Withdrawn v3 of 2602.19509 is not used; only v4 numbers are cited, and v4 says they are not replacements for v3.
- Chain of Agents (2406.02818) gives only asymptotic token complexity, no dollar cost.
- AWX (2611.37962) ablation rows are ambiguous in extraction; not claimed. Its single-shot panel has no clear mid-priced arm. Its arXiv ID (2611) carries a Sep 2026 date, so check it before citing.
- Uno-Orchestra (2605.05007): the "Direct Claude Opus" row was not extracted, so its single-model comparison is unverified.

## Promising, not opened
- MinionS (local/cloud supervisor; not found in arXiv search): search by title.
- AgentOpt (2612.17228) and Which Model for Which Role (2610.26676): model-assignment search, not a split-vs-single test.
- Arize blog on cheap models and multi-agent economics (https://arize.com/blog/how-cheap-models-changed-multi-agent-economics/): secondary, unverified.
- Hybrid local/cloud RL (2612.01473): reversed direction (cheap orchestrator, expensive expert).

Our reading: the strongest evidence for the split is cost-only or on single benchmarks. The best-controlled negative (2612.28759) uses Haiku as the cheap arm, so the mid-priced question remains open.
