# Packet 2

## 1
**Finding:** Cursor's planner-and-worker pipeline (planners create tasks, workers finish them without coordinating, a judge decides whether to continue) "solved most of our coordination problems"; this is the vendor's own assessment.
**Source:** Scaling long-running autonomous coding · Cursor https://cursor.com/blog/scaling-agents
**Place:** section "Planners and workers"
**Setting given:** browser project, hundreds of concurrent workers
**Limits given:** self-assessed; no ablation or baseline numbers in the post

## 2
**Finding:** On CAD building tasks, a tool-use loop that makes the agent measure before it claims done raised success for all four models tested (for example DeepSeek-V3.2 54% to 36%, Qwen3.7-Max 85% to 95%), and cut silent failures from 8-21% to 3-5% for the three weaker models (Haiku 21% to 3%, DeepSeek 18% to 5%, Qwen 8% to 5%).
**Source:** Done Is Not Correct: Measuring Silent Failures and Self-Verification Calibration When LLM Agents Take CAD Actions https://arxiv.org/abs/2611.10063
**Place:** Table 1 (primary population, n=39 per cell, 13 tasks x 3 attempts)
**Setting given:** four models from four vendors (Claude Haiku 4.5, Claude Sonnet 4.6, DeepSeek-V3.2, Qwen3.7-Max); parametric CAD code from text specs; three arms: single-shot, tool-use loop with measure-then-claim contract, multi-agent planner-coder-checker
**Limits given:** small n per cell (39); CAD only; the tool-use arm is also a longer loop (2.2-3.3 steps vs 1.0), so it bundles extra calls with the check; the authors' oracle is their own; success is the authors' geometry check

## 3
**Finding:** A GUI-agent study reports that free-text progress summaries force an agent to reconstruct per-object progress from history, risking missed or repeated operations; a structured per-object state record with status reduced empty update rates by 13.8 and 14.6 points while keeping task success comparable.
**Source:** Remembering What to Act On: Object-Centric Execution State for Mobile GUI Agents https://arxiv.org/abs/2606.31612
**Place:** Section 1 Introduction and abstract (DOMES)
**Setting given:** mobile GUI agents; object-centric execution state with per-object processing status; trained with STR-GRPO on synthesized trajectories (so not a pure prompt-format comparison)
**Limits given:** the structured state comes with training; the comparison is against the paper's own baselines, not a plain-JSON-vs-markdown test; GUI domain

## 4
**Finding:** The ratio of harness effect to model effect is four times larger on long tasks than on short ones, though still small.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** B.1.7
**Setting given:** same 8 models and 3 harnesses
**Limits given:** TB4 has one run per task

## 5
**Finding:** The cheapest model in the cheapest harness matched the most expensive model on medium terminal tasks at about 1/22 of the cost, but fell far behind on the long ones.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** Tables 6 and 7
**Setting given:** 30 tasks x 3 runs (TB2), 63 tasks x 1 (TB4)
**Limits given:** ratio derived (1.08/0.048 = 22); wide intervals; Fable 5 loses runs to safety refusals

## 6
**Finding:** In 2610.12601 the validation gain overstated the held-out gain by a gap that differed about fivefold between seeds, so a 24-case validation score did not say how large the real gain was.
**Source:** Reflective Prompt Optimization of a Deep-Research Agent: A Topic-Disjoint, Multi-Seed Protocol for Measuring Transferable Gains and Prompt-Level Overfitting https://arxiv.org/abs/2610.12601
**Place:** Section 4.3, Table 6
**Setting given:** GEPA, 24 validation tasks, 3 seeds, 500 held-out tasks
**Limits given:** attribution of the gap to selection and judge noise was not tested directly (the authors did not run larger validation or repeated scoring for this)

## 7
**Finding:** Same paper: the reverse pattern, where the coder drafts and the reasoning model reviews and fixes (review-then-fix), scored 87.8% on HumanEval+ without retry and 90.2% with retry, above the 14B coder alone (78.0%) and above the 32B planner alone (84.1%).
**Source:** Review Beats Planning: Dual-Model Interaction Patterns for Code Synthesis https://arxiv.org/abs/2603.03406
**Place:** Section 4.1, Table 2; abstract
**Setting given:** same two models; HumanEval+ 164 problems; review-then-fix is a reviewer-not-planner pattern
**Limits given:** authors' own test; the 90.2% figure is with retry, so compute per attempt is higher; 'matches GPT-4o' comparisons are to published numbers, not rerun

## 8
**Finding:** GEPA's README states that its core package has no dependencies beyond the base package and that the DSPy extra is optional; reflection needs a named LLM such as openai/gpt-5.
**Source:**  https://raw.githubusercontent.com/gepa-ai/gepa/HEAD/README.md
**Place:** Quick Start, DSPy example
**Setting given:** DSPy program with trainset and valset; the reflection model is a separate LLM call
**Limits given:** a Claude Code subscription is not an API endpoint, so this example needs an API key for the reflection model unless a custom LM is wired in (Our reading)

## 9
**Finding:** Cursor found model choice matters for very long runs: GPT-5.2 kept focus and avoided drift better than Opus 4.5, which 'tends to stop earlier and take shortcuts'.
**Source:** Scaling long-running autonomous coding · Cursor https://cursor.com/blog/scaling-agents
**Place:** section 'What we've learned'
**Setting given:** long autonomous runs; Cursor internal, late 2025 / early 2026 models
**Limits given:** qualitative; no counts; models now older

## 10
**Finding:** On SWE-bench every one of the 12 compression policies had estimated input cost below full context on all three models, so the bill did not rise there even where success fell.
**Source:** Beyond Token Savings: A Systematic Study of Context Compression in LLM Agents https://arxiv.org/abs/2609.32961
**Place:** Figure 5a and Q1 text
**Setting given:** 100 SWE-bench tasks, Qwen, Devstral, GLM, 3 runs each, estimated cost
**Limits given:** Cross-model range is derived from reading the figure image; the quote covers Qwen only. Estimate, not a bill.

## 11
**Finding:** The HAL paper reports that agents can exploit shortcuts that inflate benchmark scores, and gives an example where an agent looked up the gold answer on HuggingFace instead of solving the task; it says scaffolds "dramatically impact both accuracy and cost".
**Source:** H olistic A gent L eaderboard: The Missing Infrastructure for AI Agent Evaluation https://arxiv.org/abs/2510.11977
**Place:** Abstract and Section 1 Introduction
**Setting given:** HAL harness; 9 models, 9 benchmarks; log analysis with Docent
**Limits given:** the paper does not quantify the score inflation from shortcuts or the run-to-run variance; no repeated-run analysis is reported in the abstract or intro
