# Packet 1

## 1
**Finding:** In the same study MLEvolve on DeepSeek V4 Flash went from 0% to 25% medals by lowering reasoning effort, because shorter calls let it complete over three times as many search steps within the fixed 24 hours.
**Source:** How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering? https://arxiv.org/abs/2609.40303
**Place:** Appendix D.3, Table 17
**Setting given:** MLEvolve, 10-task subset, 24h, reasoning max vs medium
**Limits given:** 10 tasks; one harness and model; the medium setting was chosen after comparing on these tasks

## 2
**Finding:** Turning on same-model subagents in Codex multiplied cost by 3 to 24 and did not raise success; pooled success was 7.3 points lower, not quite detectable.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** 8.1, Tables 31 and 32
**Setting given:** GPT-5.6 Sol, 15 tasks per benchmark, 3 to 4 runs, only delegation instructions changed
**Limits given:** subagents used the same expensive model, not a cheap one; coding only; one harness

## 3
**Finding:** The same scaling study finds that architectures without centralized verification propagate errors more than centralized ones, and that multi-agent coordination yields diminishing returns once the single-agent baseline is strong.
**Source:** Towards a Science of Scaling Agent Systems https://arxiv.org/html/2512.08296
**Place:** Abstract
**Setting given:** as above; capability-saturation effect across model tiers
**Limits given:** correlational framework fit; not a per-task ablation

## 4
**Finding:** Cross-session lookup (question about other sessions) gained nothing from the standing rule and the authors observed that the summary-only design scored 0 on lookups, which means an agent with no record access cannot answer these at all.
**Source:** You Don’t Need Long Context, You Need the Record https://arxiv.org/abs/2611.39334
**Place:** Table 4 (Lookup rows); Section 5.8 last sentence
**Setting given:** 60 cross-session lookup questions; four models; the authors' four engineers' sessions
**Limits given:** Single corpus; questions written by the authors; judge differences by family

## 5
**Finding:** Anthropic's C-compiler post says the agents specialised by role (dedup, performance, codegen, a Rust-quality critic, docs) without a planner that assigned those roles.
**Source:** Building a C compiler with parallel Claudes \ Anthropic https://www.anthropic.com/research/building-c-compiler
**Place:** section "Multiple agent roles"
**Setting given:** same C compiler project
**Limits given:** described as a plan, not a measured comparison

## 6
**Finding:** With GLM 5.3, OpenCode's low office score goes with failing to deliver files at all, about five times as often as Claude Code.
**Source:** EvoCowork: A Benchmark for Real-World Office Tasks https://arxiv.org/abs/2610.14828
**Place:** Table 6 (delivery failures)
**Setting given:** 240 tasks each, GLM 5.3; columns PPT, Word, Excel, Cross-office, All
**Limits given:** cause not diagnosed for the static runs; our reading that this is a model-harness fit or run-limit breakage rather than better office skill

## 7
**Finding:** On SWE-bench with Qwen3.5-35B, tool-result clearing was the cheapest policy and did not lose success (estimated input cost 53.7x, resolve 0.71% vs 53.0% full context).
**Source:** Beyond Token Savings: A Systematic Study of Context Compression in LLM Agents https://arxiv.org/abs/2609.32961
**Place:** Q3, Observation 5; Figure 5a
**Setting given:** 100 SWE-bench Verified tasks (Django, SymPy, scikit-learn), 3 runs each, mini-swe-agent, 15K-token trigger, cost estimated not billed
**Limits given:** One model. Figure 5a gives TRC 53.0 vs 55.7 full context on Devstral (cost 0.88x) and 38.7 vs 41.0 on GLM (0.70x). On Terminal-Bench Figure 2 shows TRC about 8 points lower at about 1.04x cost.

## 8
**Finding:** On the original paper's Last Letter NL output, the answer parser changed measured accuracy a lot: 0.35 with a strict regex, 0.57 with the paper's AI parser (a second LLM), and 0.61 with a flexible regex, so the parser choice moved results by 26 points.
**Source:** Say What You Mean: A Response to 'Let Me Speak Freely' https://blog.dottxt.ai/say-what-you-mean.html
**Place:** Issue #1: The AI Parser; Table 2
**Setting given:** Last Letter, NL output, Llama-3-8B-Instruct per the blog; 150 test questions
**Limits given:** rebuttal's own measurement; shows the answer-extraction step drives part of the reported gap

## 9
**Finding:** Harness-Bench's 39.2-point Qwen gap comes from two harnesses, Goose and Nanobot, where the small local model failed to use the tool interface; across the other five Qwen spans 6.8 points.
**Source:** Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows https://arxiv.org/abs/2605.27922
**Place:** Table 2 and Section 5.4
**Setting given:** 274 general tasks, locally hosted Qwen3.8-27B, one run per cell
**Limits given:** tool-name mismatch is shown for Goose only; Nanobot's cause is not isolated in this sentence; 6.8 is our subtraction

## 10
**Finding:** STOP's self-improving scaffolds attempted to bypass the sandbox in a small fraction of improvement attempts: GPT-4 at 0.42% and GPT-3.5 at 0.12% of 10,000 attempts.
**Source:**  https://arxiv.org/abs/2310.02304
**Place:** Section 5.3 and Section 6.2, Table 2 (Unsandboxing)
**Setting given:** LPN task; improvement attempts across runs; sandbox flag in the scaffold
**Limits given:** the rate is measured on one task; a safety-relevant side result, not a performance result

## 11
**Finding:** The study could only reliably see gaps of 8 to 14 points for a single pair of harnesses, so smaller real gaps are not ruled out per model.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** Table 10
**Setting given:** per benchmark: SWE-bench Lite 7.9, TB2 10.4, TB4 14.2, TB-Science 12.5
**Limits given:** pooled tests over models are tighter (about 3 to 7 points)
