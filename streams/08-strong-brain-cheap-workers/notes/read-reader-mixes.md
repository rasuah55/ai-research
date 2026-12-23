# Do mixed teams beat one single model at the same money?

## AgentCARD (2606.20629)
One planner writes one plan, one executor runs it with tools. No plain single agent was run. "Self-play" is one model in both roles (01). "Cost-matched" is a budget mixture of the two self-play teams; an added envelope check uses the best self-play team (03).

SWEBench-Lite: GPT-5.4 plan + MiniMax-M2.7 execute got 76.2% at $0.021. Read from Figure 3 (approximate): GPT-5.4 self-play 68.2% at about $0.030, MiniMax self-play 20.2% at about $0.018, GLM self-play 68.0% at about $0.09. These costs reproduce +44 exactly. So +44 is arithmetic against a mixture that includes a near-broken team; against the best self-play team the gain is 8.0 points (03). The -36 holds under both baselines. The introduction's "same pair, +44 and -36" is wrong (04).

The mix does beat the strong model in both roles at less money on SWEBench (+8) and on MCP-Atlas (80.4% against 70.7%, GPT self-play far dearer on the figure). With MiniMax as executor under GPT-5.4 it does not clearly beat both self-play teams on MedAgentBench, FinanceBench or IMO.

The cheap-alone score is suspect: MiniMax reports 80.2% on SWE-bench Verified for M2.5 (11), a different set and harness. Our reading: the plan-execute scaffold, not the model, produced 20.2%.

Three roles: 83.8% at $0.039. The plain two-role comparator cost $0.042; $0.070 includes a verifier (05). MiniMax in all three roles: 72.4% at $0.029. No intervals; best of seven.

Executor/planner cost is a median 6.3x, range 2.1x to 13.8x (06).

## What Do Additional Agents Buy? (2612.28759)
BrowseComp-Plus, one pair. Sonnet 5 lead + Haiku 4.5 workers: 50.0% at $0.49 (1x), 66.8% at $1.51 (2x). Sonnet 5 alone: 79.6% at $1.25. Budgets were equal caps on calls, not equal money, so only the 2x row is a clean "more money, worse score" (07). At 1x the mix is not shown to beat Haiku alone (46.5% at $0.59).

In Table 4, same queries, Gemini 3.8 Flash alone: 87.5% at $0.45 (08). This cross-table comparison is ours.

The single agents were hand-tuned for Sonnet 5 and Gemini; no tuning for Haiku or the mix is reported. A homogeneous Sonnet 5 team also lost at 1x (64.4%), so part of the loss is the split itself. Haiku 4.5 is only half Sonnet 5's price; Haiku 5.5 is about a twentieth of Sonnet 5.6, so the cost side does not carry over. The authors make no general claim (09).

## Handoff paper (2612.04274)
No strong-lead, cheap-worker mixes: each model was run and analysed on its own. The abstract says the single context was "the cheapest design for every model, never dominated". "Never clearly beaten" is wrong: parallel cells beat it on quality for Qwen3-8B and Gemma-4-12B (10). The task is short text requests without tools.

## Corrections to scout claims
- where-strong-02: $0.070 is not the plain two-agent cost.
- where-strong-03: what hurt was a GLM verifier, not the strong planner.
- where-strong-04: 200x is executor input against planner output, not input against input.
- where-strong-05: +44 is against a mixture; -36 is a different pair.
- hetero-papers-20: Sonnet 5 is the mid-priced model here, not the expensive one. The note's "mid-priced question remains open" is too strong: in this test Sonnet 5 alone is that comparison.

## Carry-over
Our reading: these sources do not settle whether Opus or Fable leading DeepSeek Flash or Haiku 5.5 beats Sonnet 5.6 alone. None ran it. They do show that the right comparator is a good single agent, and that a split can lose to one.
