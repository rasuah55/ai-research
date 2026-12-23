# Deep-research harnesses: what the ablations say (helper research-harnesses)

Claims saved: 01-research-harnesses-01 to -25 (all quotes verified by claim.py).

## What exists and what was measured
- **Anthropic multi-agent research post** (anthropic.com/research/multi-agent-research-system). The 90.2% gain is Opus 4 lead with Sonnet 4 subagents against single-agent Opus 4. The model is not held fixed, and the eval is internal, so it cannot isolate architecture. The post gives 4x tokens for agents and 15x for multi-agent, both against chat, not against an equal-budget single agent. It also says token usage alone explains 80% of BrowseComp variance (claims 01-03).
- **PANINI-DR** (2610.15208) is the only paper here with a clean fixed-backbone ablation (gpt-oss-120b throughout). Plan plus persistent state: 41.3% to 58.0% on BrowseComp-Plus (BCP). Verifier and citation checks: +16.0 points. An 8-run SLEUTH majority vote with 1.12x compute reached 64.7% against 73.3% (claims 04-06).
- **STORM** (2402.14207): removing simulated conversation cut outline entity recall from 40.52 to 31.98 (GPT-3.5); removing the outline stage cut ROUGE-1 from 45.82 to 26.77. Writing-side evidence, not final-report quality (claims 07-08).
- **MiroFlow** (2602.22808, GPT-5): multi-agent beat single-agent on BC-200 (68.3 vs 63.9) and HLE-200, but lost on GAIA-Val (71.9 vs 74.8). Retry and message normalisation cost 2 to 3 points and raise variance (claims 14-16).
- **DAGent** (2609.39154, Qwen3-32B): planning timing alone is worth 5.3 to 4.0 points; no replanning costs another 8.7 to 6.0; the context components cost 2 to 12.6 (claims 21-22).
- **ODR+** (2508.10152): ablations on 20 questions, 25% full against 0 to 5% per removed module. Too small to rank modules (claim 23).
- **RE-TRAC** (2602.02486): o3 Pass@1 54.9 to 69.8 with sequential rounds, above majority vote over 8 runs (64.3). Distillation alone 1.0 to 15.7; the RE-TRAC prompt on that model adds only 0.5, but training on RE-TRAC trajectories reaches 30.0 (claims 24-25).
- **Tongyi DeepResearch Heavy Mode** and **Kosmos** report headline numbers only, with no equal-budget or per-part ablation (claims 13, 19). **Denario** reports module costs but no ablation (claim 20).
- **EvidenceTree** (2612.02770) is about false-support control, not report quality: resetting the e-value raises false support to 53.98% against 2.28% (claim 12).
- **Equal-budget evidence against multi-agent**: 2604.02460 (SAS matches or beats MAS at matched reasoning tokens, multi-hop QA, not deep research) and 2606.13003 (automatic MAS underperform CoT-SC on BrowseComp-Plus at up to 10x cost; claims 09-11).

## What works, what doesn't
Planning with persistent state and checking findings before reuse have the most support (PANINI-DR, DAGent, STORM outline). Multi-agent delegation is mixed: it helps on breadth tasks (BC-200) and hurts on sequential ones (GAIA). The cleanest equal-budget tests point against multi-agent designs. Harness parts seem to need training to pay off for small models (RE-TRAC).

## Surprises
Most published "harness gains" compare different models or ignore token cost. Anthropic's headline gain is the least controlled number in this set.

## Still open
- No deep-research ablation found that holds tokens and model fixed for a research-writing task.
- Licence and last release: I could not query the GitHub API (no access). GPT Researcher (Apache-2.0) and DeerFlow (MIT) are from READMEs only; Open Deep Research and STORM licences were not confirmed in their READMEs; AI Scientist-v2 ablation not found.
- PANINI-DR's 150-question sample gives roughly plus or minus 7 points at 95% (Our reading, not in the paper).

## Promising sources not opened
- AI Scientist-v2, arXiv 2504.08066 (no tree-search ablation located).
- COMPASS (ACL 2026), aclanthology.org/2026.acl-long.152.pdf (ablation table on meta-thinking and context).
- Open Deep Research, github.com/langchain-ai/open_deep_research (no paper).
- Yunque DeepResearch, arxiv.org/html/2601.19578.
- MiroThinker v1.0, arXiv 2511.11793 (interaction-scaling figure).
