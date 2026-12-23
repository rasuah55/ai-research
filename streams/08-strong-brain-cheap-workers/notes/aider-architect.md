# Stream 08 - aider-architect: planner/executor pairs, pass rate and cost

## What exists
- Aider architect/editor leaderboard rows (architect.yml, polyglot_leaderboard.yml) carry pass_rate_2 and total_cost for pairs and for solo models. Costs are self-reported and come from different runs and dates.
- Aider blog posts: architect (Sept 2024, table with no cost column) and R1+Sonnet (Jan 2025, table with cost).
- arXiv: AgentCARD (2606.20629, May 2026) has SWE-bench-Lite plan-execute matrices and per-task dollars. 2505.20182 (strong-weak SWE-bench Lite study) has solo and pair rows with cost. 2603.03406 (Review Beats Planning) has HumanEval+ pass@1 with no dollars.
- Claude Code opusplan and Cline/Roo: documentation and usage data only. No pass rates found.

## What works, and when
- Pairs that were both better and cheaper than the strong model alone, in Aider's own runs: o1-preview + DeepSeek editor, 80.5% at $35.79 vs o1-preview alone 79.7% at $63.92 (claim 04); o1-preview + o1-mini (whole), 85.0% at $36.21 (claim 03). The solo o1-preview cost looks inflated, so the cost gap is weak evidence.
- R1 + Sonnet (Jan 2025): 64.0% at $13.29, vs Sonnet alone 51.6% at $14.41 (claim 10). It beat R1 alone (56.9%, $5.42) by 7 points for about 2.5x the cost (claim 15).
- AgentCARD: GPT-5.4 planning, MiniMax-M2.7 executing, SWE-bench-Lite: 76.2% at about $0.021 per task vs GPT-5.4 self-play 68.2% (claim 19). IMO: Claude-Opus planning, Qwen3.5-27B executing: 80.6% at $0.108 vs 80.2% at $1.283 self-play (claim 20).

## What does not work, and when
- o3 (high) planning, gpt-4.1 executing: 78.2% at $17.55 vs o3 (high) alone 81.3% at $21.23 (claim 13). Cheaper, 3 points worse.
- o1 paired with Sonnet did not beat o1 alone; the Jan 2025 post says other editors did not improve o1 or R1 (claim 11).
- Plan-then-code on HumanEval+: 75.6% vs coder alone 78.0% (claim 27). The reverse (review-then-fix) helped, +9.8 pp (claim 28).
- SWE-bench Lite, strong-weak study: o4-mini alone 45.33% at $33.33 vs Plan pairing 29.33% at $29.68 (claim 30). o3-mini alone 33.67% at $46.22 vs Plan pairing with Qwen 32B 25.33% at $28.59 (claim 31).
- planmode-bench (same-model plan modes in Claude Code): 87% vs 87%, cost $1.19 vs $2.65 (claim 24). Not a model split.

## Surprises
- Cheap-and-worse is common in the matched rows. Several planner-executor pairs cut cost by about 10 to 40% and lost 3 to 16 points.
- Direction matters. AgentCARD: the same pair reversed can lose 36 points (claim 21).
- Solo-model baselines in Aider's leaderboard are often from other runs, so pair-vs-solo margins are not clean.

## Open
- No matched pair in the Aider rows was measured in one run; solo and pair rows mostly come from different dates and formats.
- AgentCARD per-task dollars for the GPT-5.4 self-play SWE-bench cell are not in the text I read.
- The Strong LM First table rows of 2505.20182 were not found in the parsed tables.
- Unopened: PaT (planning-after-trial, ACL 2026, reports about 69% cost cut, search summary only); COPE, arXiv 2506.11578 (MBPP 66.4% vs GPT-4o 64.0%, about 75% cost cut, general collaboration); arXiv 2605.21902; Planner-Executor-Reviewer (MDPI, technologies14120850). Links: https://arxiv.org/abs/2506.11578 and https://www.microsoft.com/en-us/research/wp-content/uploads/2026/05/acl26_PaTCodeGen2.pdf.
- Our reading: the evidence says a cheap executor often keeps most of the strong model's pass rate, but a pair was better on both axes against the strong model alone only in the Aider and AgentCARD cases listed above, and those cost comparisons are not clean.
