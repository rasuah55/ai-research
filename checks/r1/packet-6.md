# Packet 6

## 1
**Finding:** The same OpenRouter test found the worker model made little difference: Haiku 5.5 and DeepSeek V4.1 Flash both scored 10 of 10 as workers, with cost per task close at $0.020 and $0.017, and Haiku 5.5 alone matched the perfect score at about a fifth of the delegated cost.
**Source:** Subagents: How They Work and When They Save Money https://openrouter.ai/blog/tutorials/subagents/
**Place:** section "Which model should a subagent use?" and Table 1
**Setting given:** Same OpenRouter test; reading task only
**Limits given:** Strong counterpoint: for this task a single cheap model beat the planner-plus-worker setup on cost and time; wording from the page's own summary

## 2
**Finding:** A policy checker (Chaperone, Qwen3-4B) reduced runs with executed policy violations from 11 to 2 in a 20-pair exploratory evaluation, while policy text in context alone still left violation rates of 29-38%.
**Source:** I Told You Not To: Coding Agents Break Owner Rules They Can Still See https://arxiv.org/abs/2612.09551
**Place:** Abstract
**Setting given:** OpenClaw harness with gpt-oss-120b; 1,138 runs; checker is a model classifier with confidence-based deferral, not plain code
**Limits given:** Exploratory, 20 pairs only; task-dependent violations hard to detect; the checker is a small model, not deterministic code

## 3
**Finding:** A counterbalanced re-run reproduced the Haiku penalty and reliability loss, and on the 48 cells both modes solved code mode still cost about twice as much.
**Source:** Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode https://arxiv.org/abs/2612.15434
**Place:** Section 7.1
**Setting given:** Claude Haiku 4.5, first suite, DeepSeek Harness, arm order counterbalanced
**Limits given:** later collection with drift; one small model

## 4
**Finding:** With gpt-5.4-mini fixed as the executing model, an automatically optimized prompt+middleware harness (PRISM-MW) beat the native Deep Agents baseline harness by 14.9 points on tau2-Retail (95% CI 8.4 to 19.9, 74 held-out cases, pass^4), and by 14.2 points on BFCL (600 cases, pass^1, CI 11.7 to 16.7); but on tau2-Retail the best-known alternatives (GEPA-MW 1.4, BH-PO 4.7) had CIs spanning zero.
**Source:** Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses https://arxiv.org/abs/2609.05736
**Place:** Table 2 (Main held-out results)
**Setting given:** inner model gpt-5.4-mini (executes tasks), outer proposer claude-opus-4.7; BFCL multi-round pass^1 and tau2 Retail/Telecom pass^4 with user simulation; baseline is native Deep Agents harness; 4 search seeds per arm; lift is paired on held-out scorecard cases
**Limits given:** Lift is from automatic search over prompts and tool-boundary middleware only (not arbitrary code); held-out scorecard is 74 cases for tau2 (so noisy); 4-run protocol; many optimizers (GEPA, MIPROv2, BH) gave much smaller or zero lift on the same tasks; authors note some Telecom rows used four simulator trials combined outside native path; run counts can fall below 16

## 5
**Finding:** Making Claude Code compact earlier raised cost 1.47 to 1.70 times and lowered success 13 to 24 points; never compacting did no detectable harm.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** 8.4
**Setting given:** Opus 5.5, 15 TB4 tasks
**Limits given:** 15 tasks; one model

## 6
**Finding:** In an add-only accept loop the phantom guardrail re-enters even without the failure-presupposing instruction, because the loop's keep-adding role survives; a fix for a failure that never happened is kept if it does not reduce the suppression score.
**Source:** Phantom Guardrails https://arxiv.org/abs/2607.13083
**Place:** Abstract
**Setting given:** add-only maintenance loop; accepted edits persist, nothing is removed
**Limits given:** abstract-level claim here; read section 4.5 for numbers before citing

## 7
**Finding:** The optimised-harness paper reports only the cost of searching for a harness, not what the returned harness costs per task when deployed.
**Source:** Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses https://arxiv.org/abs/2609.05736
**Place:** Appendix F, Interpretation
**Setting given:** PRISM search cost per run about $103 on BFCL, $13 Retail, $18 Telecom (inner-model calls only)
**Limits given:** none for this point

## 8
**Finding:** The custom Chronos harness preloads the top 15 vector search results before the agent loop, so its grep-only scores are not from grep alone and are not a like-for-like harness comparison with the command-line agents.
**Source:** Is Grep All You Need? How Agent Harnesses Reshape Agentic Search https://arxiv.org/abs/2605.15184
**Place:** Section 3.3.1
**Setting given:** Chronos (authors' own LangChain harness) against Claude Code, Codex CLI, Gemini CLI
**Limits given:** the paper does not say whether the preload is switched off in grep-only runs; no ablation

## 9
**Finding:** The +101% per task and +54% per solved task figures compare code mode with native tool calling for one model, Claude Haiku 4.5, in one harness on the first suite of 31 tasks with two seeds, where code mode solved 46 of 62 runs against 60.
**Source:** Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode https://arxiv.org/abs/2612.15434
**Place:** Section 7.1, Table 8
**Setting given:** DeepSeek Harness, 24 tool schemas against 1 run_code tool; billed cost with cache split
**Limits given:** one model, one harness; on the second suite Haiku per-task difference is +6.2% with interval including zero

## 10
**Finding:** External memory on ultra-long task streams reduced exploration cost but did not consistently improve task success; retaining experience did not consistently beat independent retries, and the benefit depended on model capability and verifier feedback.
**Source:** DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons? https://arxiv.org/abs/2612.10884
**Place:** Abstract
**Setting given:** six task suites (data science, finance/API workflows, ticketing, optimization, software); nine models; ICL vs external memory
**Limits given:** Benchmark authors; code release stated as "soon" in the arXiv listing; numbers in Table 2 not read

## 11
**Finding:** Opus 5.6 at low effort scores 59 on the Artificial Analysis Intelligence Index, above Opus 5.5 at max effort (55).
**Source:** Claude Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index at less than half the Cost per Task of Fable 5.2 | Artificial Analysis https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Place:** opening paragraph
**Setting given:** Artificial Analysis Intelligence Index v5.1, nine evaluations, $1.42 per task for Opus 5.6 low; Sonnet 5.6 high scores 54 at $1.40 on the same index
**Limits given:** one index of single-model tasks; both 5.6 models score below their predecessors on AA-Briefcase (agentic knowledge work)
