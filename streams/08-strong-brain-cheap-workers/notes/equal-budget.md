# Equal-budget comparisons: multi-agent vs single agent (stream 08, helper equal-budget)

Claims are saved in `streams/08-strong-brain-cheap-workers/claims/equal-budget.jsonl` (18 verified).

## What exists
- **2512.08296 (Scaling Agent Systems)** confirmed: +80.8% (Finance, Centralized) and -70.0% (PlanCraft, Independent). 260 configurations, five architectures, three families. Says it fixes "identical task prompts, tools, and computational budgets". Its own budget evidence is weak: the per-token efficiency is 67.7 successes per 1K tokens for single agent vs 21.5 centralised (3.1x worse).
- Independent MAS amplifies trace-level errors 17.2x; centralised holds this to 4.4x. Factual-error view: Independent +4.6% amplification, centralised/hybrid -22.7% (error absorption).
- Capability ceiling: beta = -0.236, p = 0.004, above 45% single-agent accuracy MAS gains turn negative. SWE-bench (high baseline) shows all MAS below single agent.
- Mixed teams: one family (Anthropic) gained +31% with a weak orchestrator and strong sub-agents (0.42 vs 0.32, BrowseComp-Plus). The other families lost. The authors' own 13 heterogeneous runs were 12.6 points below strong homogeneous teams. Sub-agent capability mattered more than orchestrator capability.

## What works, and when
- Single agent wins under matched thinking tokens on multi-hop QA (2604.02460, Tran and Kiela). At 1000 tokens, SAS averaged 0.418 vs 0.379 (sequential MAS) and 0.388 (debate). The exception is the 100-token budget, where MAS wins.
- Equal inference cost, tau2-bench dual control (2610.27655): centralised MAS worse in 12 of 13 valid cells; at best level at 5.5x tokens with no ceiling.
- Token-budget theory (2610.23246): self-consistency matched or beat debate in 93% of 980 matched settings.
- Equal-cost, small model (2612.15580): no workflow beat the best self-consistency at equal or lower tokens, except thinking models where debate was cheaper than 8 samples.
- Meta-audit (2611.17610): sampling gap -0.036 across 72 cells; 53 of 123 gains vanish against a sampled baseline.
- Multi-agent gains with equal calls (2609.04217, ALFWorld): 0.769 vs 0.754, not separable, at 1.8x calls.
- Where MAS does help: RCI paper (2611.32606) reports that forwarding split facts beats pass@n at equal token budget (about a third higher at 27B), but prior debate/blackboard/orchestrator methods do not beat the compute-matched vote when agents share the same evidence.

## What surprised me
- The equal-budget claim is weaker than it looks: 2512.08296's "equal budget" is not token-matched in its headline numbers.
- Gemini API thinking-token counts were 4.7x visible text (2604.02460, App. G), so token matching on that API is unreliable.
- The 2512 mixed-team result is not robust across families.

## Still open
- Whether 2512.08296's 45% ceiling holds on frontier models with equal tokens (2610.27655 found the rule's prediction failed on tau2-bench, with the 45% cell being the only one with a MAS gain, under a second simulator).
- Theory parameters (beta, s in 2601.17311) have not been measured on LLM agents.

## Sources not opened
- https://arxiv.org/abs/2505.18286 (Single-agent or Multi-agent Systems? Why Not Both?)
- https://arxiv.org/abs/2603.26993 (On the Reliability Limits of LLM-Based Multi-Agent Planning)
- https://arxiv.org/abs/2606.30911 (HASTE, skills across tasks; not a budget test)
- Search for "skills" as the single-agent replacement returned no 2025-2026 controlled study in the arXiv index.
