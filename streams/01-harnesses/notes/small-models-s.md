# What weak, cheap models need from a harness (small-models-s)

Claim IDs are 01-small-models-s-NN (written as sNN). `python3 tools/claim.py list 01 --helper small-models-s --long`

## What exists
- Whole-harness comparisons across capability: Freehand 2612.02442 (s08-s10), 2609.32459 (s21-s23), GAIA 2606.08529 (s12, s13), HEAT-24 2605.26731 (s11).
- Small-model harnesses with ablations: Keel 2612.27703 (s01-s03), Mingbird 2610.02001 (s04-s06), Harness-Zero 2609.24974 (s19, s20).
- Single parts: edit format (s14, s15), tool shortlist (s24-s26), output format (s27), action-checking code (s16), cheap subagent (s17).

## What works for weak models
- Moving deterministic decisions into code: Keel dates, typed tool status, verifier; AutoHarness legality checks.
- Executable completion checks (Mingbird, +0.152 artifact score). The best-controlled single-part estimate found, but one 2B-class model and the authors' own benchmark.
- A harness tuned to the model (Qwen3.5-9B +18 points) while generic strong-model harnesses went below bare bash (s19).
- First-party heavy harness over shell-only for lower tier, including DeepSeek V4.1 Flash (+5.1, s08). Same harness loses on frontier models.
- Fewer or better-ordered tools for very small models; better edit format for weak coders.

## What does not, or depends
- Single mechanisms in Mingbird, including argument repair, showed no significant effect (s05).
- More context raised hallucination in small models (s02). A rigid typed interface broke a question class at 4B (s03).
- Structured scaffolds: planner-executor halved Haiku at GAIA L1 while helping Gemini and GPT-5.5 (s12; Opus also fell on the primary score, partly from errored runs); the most capable Claude gained most from scaffolds at L2 (s13).
- Compression and general subagents hurt two strong open models (s23).
- Edit format change helped most models but hurt DeepSeek V3.2 (s15).
- Floor effect: Haiku 4.5 passed 0% of TB4 under all three general harnesses (s07). Our reading: below some level on hard long tasks, harness choice cannot matter.
- Review by the same weak model without written guidance did not help (s20).

## Surprises
- "Weaker model" does not predict harness sensitivity monotonically (s11, s13, s22). Gemma4:e2B was flat across harnesses while other small models swung widely.
- "Lower tier" in Freehand means Sonnet 5.5 and GPT-6 Sol, so the crutch-to-cage flip happens high up, not only at small-model scale.
- Our reading: for the planner plus DeepSeek worker design, do not give workers the planner's harness or assume minimal is best. Test each part (edit format, tool list, completion checks) on the actual worker model and task set.

## Still open
- No controlled, part-by-part ablation with both a Flash/Haiku-class and a frontier arm was found. The weak/strong contrasts are mostly whole-harness or across different papers.
- No controlled before/after success rate for tool-call format repair on DeepSeek Flash; only vendor posts.
- Step limits and forced planning for weak models: no good isolated numbers (only small planning gains on strong models in 2609.32459).

## Not opened or only seen in search summaries
- https://venturebeat.com/ai/deepseeks-top-ranked-v4-flash-stumbles-on-real-agent-tasks-as-its-prices-surge/
- https://thenewstack.io/deepseek-harness-cleanup-benchmark/ (HTTP 403)
- https://hackernoon.com/how-i-integrated-deepseek-into-nanoagent-and-why-i-built-a-repair-layer-for-real-coding-agents (repair layer)
- https://arxiv.org/abs/2611.27443 (post-training a small model to ask a strong advisor)
