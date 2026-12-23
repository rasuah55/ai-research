# Stream 05, short-reasoning: how far reasoning can be shortened

## What exists
- Prompt-level shortening: Chain of Draft (2502.18600), concise-instruction sweeps (2503.01141, 31 prompts), prompt token budgets (TALE, 2412.18547), and a 2026 function-calling study (2604.02155).
- Effort and budget controls: Anthropic effort levels (docs), thinking budgets (budget is a target, not a cap), and measured effort sweeps on GPT-5, o-series, gpt-oss, Gemini 2.5 and Claude Sonnet 4 (2509.06861, 2608.03401, 2608.26235).
- Measurement papers on over- and underthinking: 2507.04023, 2508.13141, 2501.18585.

## What works
- Chain of Draft on GSM8K with few-shot examples, Claude 3.5 Sonnet: 91.4% at 39.8 tokens against CoT 95.8% at 190.0 tokens (Table 1). Savings on math are large.
- TALE prompt budget: 67% fewer tokens for under 3 points of accuracy on average (GPT-4o-mini). Brief reasoning (32 tokens) helped a 1.5B function-calling model: 44.0% to 64.0%.
- Anthropic's Opus 4.5 launch: medium effort matched Sonnet 4.5 on SWE-bench Verified with 76% fewer output tokens (vendor claim).

## What does not, and when
- Zero-shot CoD on Claude 3.5 Sonnet: 65.5% against CoT 90.4% (Table 5). Small models under 3B lose 15 to 20 points against CoT (Table 6).
- Software tasks: Baseline CoD used 55.4% of CoT tokens, not 7.6% (2506.10987).
- Knowledge recall: more effort adds tokens and rarely accuracy; o4-mini had over 8x reasoning tokens with almost no change (2509.06861). Hallucination rose with longer reasoning on SimpleQA.
- Tight hard limits: Gemini 2.5 cut off before finishing at low budgets; LLMThinkBench reports accuracy 72% to 44% at a 1,024-token cap for one model family (2507.04023, v3).
- The strongest single result: 2608.03401 finds that with a deadline, low effort and concise prompts look better mainly because they finish earlier; with high effort allowed to finish, accuracy comes back.

## Surprises
- Effort does not shorten visible answers on Opus 5 (vendor), so effort is mainly a thinking control.
- Lower effort on long agent prompts makes the model skip searches and checks (Haiku 5.5 vendor guidance).
- Ares (2603.07915): switching all steps to low effort on gpt-oss-20b cost nearly 20 points; per-step routing kept most accuracy with up to 52.7% fewer tokens.

## Open
- No replication of Chain of Draft on current reasoning models (R1, Qwen3, Claude 5) was found.
- No independent test of Anthropic effort levels with accuracy and token counts on Claude 5 models. The docs give no numbers.
- Our reading: for factual or retrieval-like tasks, effort above medium buys little; for multi-step math or code, the trade is task-specific and must be measured with the team's own evals.

## Promising sources not opened
- 2509.25243 (RL-guided CoD for code; its abstract is about multi-candidate billing, not reasoning length).
- 2604.04930 (early stopping via confidence dynamics; Qwen3 and R1 budget numbers).
- 2505.11274 SelfBudgeter (ICLR 2026).
- 2604.19780 BCAE budget scheduling (reports 34% fewer tokens; author list unusual).
- Anthropic Effort docs: https://platform.claude.com/docs/en/build-with-claude/effort.md
