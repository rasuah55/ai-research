# Packet 3

## 1
**Finding:** In the ETH study the adviser-only arm beat the Anthropic-style mix by 20.7 points at 2.1 times the cost, and the only mid-strength comparisons were routing and cascades; the cheap executor was fixed at low effort and no mid-priced model or higher-effort executor was run alone.
**Source:**  https://arxiv.org/pdf/2610.13870
**Place:** Models paragraph, Table 2, Table 12
**Setting given:** SWE-bench Verified-Mini 50 tasks, 3 seeds; cost is mean per 50-task run
**Limits given:** one model pair; Heuristic is the authors' reconstruction; authors promote their own method ARIA

## 2
**Finding:** Capping each tool output at 2,000 tokens cut cost 26% with the cheap model and 14% with the strong one with no detectable loss.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** 8.3
**Setting given:** Codex, 30 Terminal-Bench 2 tasks, 3 runs
**Limits given:** Sol success -5.6 [-14.4, +2.2], so a loss is not excluded

## 3
**Finding:** Repeating the same GEPA optimization under 3 seeds gave held-out gains of +0.079, +0.130 and +0.112 (mean +0.107, sd 0.021), all with bootstrap CIs excluding zero, but the validation-minus-test gap ranged from 0.034 to 0.160.
**Source:** Reflective Prompt Optimization of a Deep-Research Agent: A Topic-Disjoint, Multi-Seed Protocol for Measuring Transferable Gains and Prompt-Level Overfitting https://arxiv.org/abs/2610.12601
**Place:** Section 4.3, Table 6
**Setting given:** same agent and 500-task topic-disjoint test set; 3 independent optimization seeds
**Limits given:** only 3 seeds; the validation-test gap is unstable, so validation scores over-state the gain by an uncertain amount

## 4
**Finding:** On CORE-Bench v1.1, Opus 4.5 scored the same 82.1% on two scaffolds (CORE-Agent and OpenCode) yet the two disagreed on 12 of 39 capsules (31%), and an oracle router choosing the best scaffold per task reached 100%, so a harness swap can leave the headline score unchanged while changing which tasks succeed.
**Source:** Life After Benchmark Saturation: A Case Study of CORE-Bench https://arxiv.org/abs/2606.26158
**Place:** Section 3.3 (Decoupling model and scaffold), result 1
**Setting given:** CORE-Bench v1.1 (computational reproducibility); Opus 4.5, Opus 4.6, GPT-5.4 each on three of four scaffolds; 20 agent runs mentioned in intro; 390 logs classified with Docent
**Limits given:** Small task count (39 capsules in this comparison); no CI reported in this passage; scaffolds include a vendor-built one (Claude Code) and open-source ones; the paper reads this as complementarity rather than a ranking

## 5
**Finding:** Harness-Bench runs every task once; its own paired interval for two harnesses on DeepSeek Flash is about plus or minus 3 points, which implies a best-minus-worst gap of roughly 3.4 points can appear among seven equal harnesses from noise alone (our calculation).
**Source:** Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows https://arxiv.org/abs/2605.27922
**Place:** Table 17 and Appendix A
**Setting given:** 274 general tasks, DeepSeek V4 Flash, 3,000 task-paired bootstrap resamples
**Limits given:** floor is derived by us assuming independent equal-variance harness errors (SE of a difference 1.73, per harness 1.22, expected range of 7 normals 2.7 sigma); covers task sampling and one-run noise on this suite only

## 6
**Finding:** DeepSeek's Anthropic endpoint forces tool_choice behaviour: tool (a named tool) returns 400 in thinking mode, and any returns 400 in thinking mode when only client tools are declared.
**Source:** Using the Anthropic API | DeepSeek API Docs https://api-docs.deepseek.com/guides/anthropic_api
**Place:** tool_choice table
**Setting given:** DeepSeek Anthropic-compatible API; thinking mode
**Limits given:** a planner that forces a named tool call while thinking is on will fail

## 7
**Finding:** Free-text notes of why a rule was added gave almost no reduction in bloat; the gain came from a structured record that also tracked the outcome.
**Source:** Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding https://arxiv.org/abs/2608.11095
**Place:** Table 15
**Setting given:** synthetic worlds, 64, 15 rounds, one seed; fields include failure, hypothesis, ruled-out hypotheses, subsequent performance, restore quote
**Limits given:** One seed; removing any single field is not resolved from zero; the protocol was picked by an automated search over several earlier variants

## 8
**Finding:** On short tasks almost all of Claude Code's extra cost over Pi is tool definitions and instructions; most tools were never called.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** 6.2
**Setting given:** Fable 5, SWE-bench Lite
**Limits given:** default settings; later versions defer tools

## 9
**Finding:** For six open-weight models of 3B to 32B, format-requesting prompts lowered accuracy, and generating freely first then reformatting in a second call mostly removed the loss at about double the tokens.
**Source:** The Format Tax https://arxiv.org/abs/2604.03616
**Place:** Section 4.3, Table 5
**Setting given:** open-weight models, GPQA, MATH-500, ZebraLogic, four formats; comparison is one-pass structured output
**Limits given:** open-weight only; limitations section says roughly doubled token consumption and relatively simple schemas; many tests, no correction reported

## 10
**Finding:** Google and Cambridge-affiliated scaling study (arXiv 2512.08296) across 260 configurations finds coordination yields diminishing returns once single-agent baselines are already strong, and multi-agent overhead on tool-heavy tasks.
**Source:** Towards a Science of Scaling Agent Systems https://arxiv.org/abs/2512.08296
**Place:** Abstract
**Setting given:** six agentic benchmarks, five architectures (single plus four multi-agent), three LLM families; standardized tools and prompts
**Limits given:** authors' own predictive model with modest fit (R^2 0.37); the paper is about the architecture, not about cheap-worker cost versus a cheaper model alone; cost figures not yet pulled from it

## 11
**Finding:** DeepSeek's API pricing page lists deepseek-flash (DeepSeek-V4.1-Flash-1214) at $0.15 input cache-miss and $0.6 output off-peak, and $0.3 input and $1.2 output at peak; cache-hit input is $0.003 off-peak and $0.006 peak.
**Source:** Models & Pricing | DeepSeek API Docs https://api-docs.deepseek.com/quick_start/pricing
**Place:** Model Details table and footnote (2)
**Setting given:** DeepSeek first-party API; flash model is the cheapest of its line; 1M context
**Limits given:** vendor page; time-of-day pricing means the price depends on UTC hour; V4.1 Flash is the non-Pro model in the family
