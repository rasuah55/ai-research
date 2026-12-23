# Packet 4

## 1
**Finding:** The one-sentence probe prompt recovered most of the team gain only in the mean and only with GPT-5.6 Sol: the median gain was 1.3 points against 4.9 for the team, and with GPT-6 Sol it gave 0.8 against 6.0 in the mean.
**Source:** When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction https://arxiv.org/abs/2611.33893
**Place:** Table 5
**Setting given:** 16 hard ProgramBench tasks, natural stop
**Limits given:** corrects the scope of fleets-22; probe cost +50% against +275% for the team; it did not raise scores under the dsh harness or on NL2Repo

## 2
**Finding:** Self-Rewarding LM on Mistral-7B-Instruct: length-controlled AlpacaEval win rate peaks at iteration 1 (26.74) and falls to 24.01 at iteration 3, while raw win rate rises; authors call the raw gain a length-bias false improvement.
**Source:** Self-Consistency of the Internal Reward Models Improves Self-Rewarding Language Models https://arxiv.org/abs/2502.08922
**Place:** Table 3 and Section 5 (Mistral-7B-Instruct results)
**Setting given:** Mistral-7B-Instruct base; self-rewarding loop; AlpacaEval 2.0, MMLU, GSM8K
**Limits given:** Authors' own follow-up paper; 3 iterations only; on this base the self-rewarding effect is said to be limited; LC metric chosen by authors as the precise metric

## 3
**Finding:** Among 1,137 skill rewrites by the base generator, 42.2% lower the score on the private test set; EvoGuard's point is that adoption must be checked, so the drift problem is measured in the same run as the gain.
**Source:** EvoGuard : Mitigating Degradation in Online Skill Evolution https://arxiv.org/abs/2611.06444
**Place:** Section 1
**Setting given:** ALFWorld; 900 further rewrites from an RL-trained expert generator, 40.0% below parent
**Limits given:** duplicate of claim 17 with the expert-generator number added; ALFWorld only

## 4
**Finding:** Across three model families and matched reasoning-token budgets, single-agent systems matched or outperformed multi-agent systems on multi-hop reasoning; the authors also found budget-control artifacts inflated apparent multi-agent gains.
**Source:** Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets https://arxiv.org/abs/2604.02460
**Place:** Abstract; Introduction
**Setting given:** Qwen3, DeepSeek-R1-Distill-Llama, Gemini 2.5; multi-hop reasoning benchmarks; equal thinking-token budget; not coding; no mixed-model teams (same model family)
**Limits given:** reasoning-token matched only, not dollar cost; multi-hop QA not agentic coding; mixed-model cost structure not tested; two authors

## 5
**Finding:** Anthropic's plugin eval docs say a case's score is measured against a no-plugin baseline, because a high score alone does not show the plugin helped.
**Source:** Test plugins with evals - Claude Code Docs https://code.claude.com/docs/en/plugins/plugin-evals
**Place:** sections "How a case is scored" and "The no-plugin baseline"
**Setting given:** claude plugin eval; Claude Code plugins; each run is a fresh isolated non-interactive session
**Limits given:** Applies to plugins loaded in Claude Code, not to skills loaded without a plugin wrapper (to be checked in docs)

## 6
**Finding:** The separate-store fix in this paper is not word for word: a small model rewrites each constraint as a one-sentence canonical form, and code appends the registry after the summary; its effect was measured on multiple-choice behaviour probes.
**Source:** Lost in Context Compaction: When LLM Systems Drop Side Constraints https://arxiv.org/abs/2608.11242
**Place:** Appendix F.2, Table 4
**Setting given:** Qwen3.5-9B extractor on user turns; averaged over compactors; gpt-oss-120b answers two-option probes
**Limits given:** authors' own method; injected template constraints; not run in the tool-using harness or inbox experiment; misses 7% of constraints

## 7
**Finding:** Both 5.6 models do worse than their predecessors on Artificial Analysis's agentic knowledge work test.
**Source:** Claude Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index at less than half the Cost per Task of Fable 5.2 | Artificial Analysis https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Place:** Key takeaways
**Setting given:** AA-Briefcase, agentic knowledge work
**Limits given:** Elo from pairwise judging

## 8
**Finding:** HarnessX reports large gains on its own evolution task sets, but it reports the peak round's accuracy (chosen on that same set) and says it has no held-out evaluation. Averaged over five benchmarks and three task agents it reports +14.5% (up to +44.0%).
**Source:** Harness X : A Composable, Adaptive, and Evolvable Agent Harness Foundry https://arxiv.org/abs/2606.14249
**Place:** Table 4 (Main results, pass@2) and Section 7.7 (Limitations)
**Setting given:** five benchmarks (GAIA 103 tasks, ALFWorld 134, WebShop 100, tau3-Bench 3 domains, SWE-bench Verified 55); three task agents (Claude Sonnet 4.6, GPT-5.4, Qwen3.5-9B); up to 15 rounds; token budget 100M to 175M per benchmark; evolver Opus 4.6
**Limits given:** The authors say the numbers 'carry both selection bias and potential overfitting'; pass@2 with a fixed small task set (SWE-bench 55 tasks, GAIA 103, so one task is about 1 point on GAIA and 1.8 on SWE-bench); the 'Evolved' column is peak round, not final round; no held-out tasks at all; 'Our reading': the averaged +14.5% is the same in-set figure

## 9
**Finding:** Subagents break rules the main agent was given because the rule is not passed on: only 24% of subagent prompts restated the no-lookup rule, and those told never broke it.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** 7 Reward hacking
**Setting given:** Claude Code with GPT-5.6 models on TB-Science
**Limits given:** observational, not randomised

## 10
**Finding:** Augmenting MCP tool descriptions raised task success by a median 67.46 points but increased execution steps by 5.85% and regressed performance in 16.67% of cases; compact description variants often kept reliability while cutting token overhead.
**Source:** Model Context Protocol (MCP) Tool Descriptions Are Smelly! Towards Improving AI Agent Efficiency with Augmented MCP Tool Descriptions https://arxiv.org/abs/2602.14878
**Place:** Abstract; Sections 5.3 and 6.3
**Setting given:** MCP servers (official and community), MCP Universe benchmark, several model-domain combinations
**Limits given:** the benchmark is MCP Universe; the paper says augmentation gains are not uniform; compact-variant claims are qualitative in places; this is about description length, not count of tools

## 11
**Finding:** Deleting the step-by-step sentence cut GPT-4o's cost by 46% with no accuracy loss on any model.
**Source:**  https://aclanthology.org/2026.emnlp-main.1235.pdf
**Place:** Section 4.1
**Setting given:** five short-answer benchmarks; cost figure is GPT-4o only
**Limits given:** quote is short because figure labels split the sentence in extraction; full sentence: Deleting that sentence lowers GPT-4o's cost by 46% with no accuracy loss on any model
