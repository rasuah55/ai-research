# Do the three "harness matters a lot" studies hold up?

## 2609.05736 (Airbnb, optimised prompts and middleware)
Comparison arm: unmodified Deep Agents `create_deep_agent` with the benchmark's default prompt, running GPT-5.4-mini. A generic framework, not a mature product. Telecom baseline 6.1% pass4 / 25.0% pass1. The paper's limitations section calls its baselines "strong human harnesses", while section 4.2 explains the low score partly by the "unmodified generic harness".
Tuning: scored on held-out splits (600 BFCL, 74 per tau2 domain), 4 splits x 4 repeats, paired intervals. This is the best-controlled of the three.
Gains: PRISM (authors' method) +14.2 / +14.9 / +10.1. Mean over all 24 optimiser arms about +5.7 (derived). Some arms lose.
Which part: middleware matters on BFCL (prompt-only 5.8) and Retail (1.8). Telecom PRISM produced no middleware, yet differed from prompt-only by 3.3 points, which the paper puts down to different search paths (Our reading: a noise floor of a few points). Routing and the edit-pattern constraint carry the ablation.
Models: GPT-5.4 gained 12.0 on BFCL and 3.4 [-4.7, 10.1] on Retail; nano, Qwen3-32B, OSS-20B near zero or negative. The Retail mini row in Table 4 duplicates a Table 5 row, so treat that comparison with care.
Cost: search cost only; deployment tokens per task not reported.
Verdict (Our reading): real held-out gain over a generic default on narrow tool-calling tasks with a small model. Not evidence about mature coding agents.

## 2606.08529 (one independent author, GAIA)
Comparison arm: inspect_evals ReAct default, a generic evaluation-framework solver. It also had a different browsing tool and no text editor.
Tuning: no sign the structured scaffolds were tuned on the scored questions, but pilot runs existed. 53 + 86 questions, 3 attempts, question-clustered intervals.
The 28 points is the "robust" slice, which drops SDK-bug errors from s2/s3 only. Every attempt counted: 14 points for that cell. Between the two same-tool scaffolds, Opus L2 differs by 1 to 4 points.
Average over 10 model-level cells (derived, primary): s2 over ReAct +5.0, s3 over ReAct +1.1. Planner-executor lost 23 points on Haiku L1.
Models, best minus ReAct, primary, L1 / L2: Haiku 0 / +11; Sonnet +7 / +10; Opus 0 / +14; Gemini +6 / +17; GPT-5.5 +4 / +6.
Cost: Opus L2 s2 1.9x total spend; Gemini s3 cheaper than ReAct.
Verdict (Our reading): structure and tools can add success over a generic ReAct loop on hard GAIA questions. It does not show 28 points, nor that loop structure alone did it.

## 2605.15184 (PwC, grep in different harnesses)
Comparison arm: Claude Code, Codex CLI, Gemini CLI calling search scripts through bash, against the authors' own LangChain harness with category-specific prompts and a preloaded top-15 vector block. 116 questions, no repeats, no intervals, no token or cost figures.
Table 1 and Table 2/3 report the same full-haystack condition differently. Haiku in Claude Code with grep: 55.2 vs 81.9. Opus in Claude Code: 76.7 vs 94.0 (beating Chronos at 89.7). Table 1 inline grep gap averaged over five models is +10.0; Table 2 (four models) +6.0 (both derived). The Haiku vector gap does repeat (44.0 in both, against 76.7 / 87.9), but the harnesses differ in preloaded context.
Verdict (Our reading): not usable as evidence for the size of a harness effect. The 28-point figure should be dropped.

## Carrying over
None of the three compares against a mature product on its home task (coding) with a tuned-elsewhere addition. They support "a weak or generic default can be beaten", not "a mature agent harness can be improved by 10 to 30 points".
