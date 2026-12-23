# Lead notes, stream 08

- 23 Dec 2026. Wave 1: 22 scouts started, one per sub-question (names: minions, aider-architect, advisor, openrouter-vendors, anthropic-multiagent, cursor-planners, equal-budget, where-strong, hetero-papers, rlm, session-shape, effort-caps, handoff, format-roles, code-checks, escalation, compiler, human-supervision, human-management, negatives, prices-scores, fanout-fit).
- Decision: the central test of every source is "was one mid-priced model alone in the comparison, and was money equal?" Most published gains fail this.
- Suspicion to test: at Dec 2026 prices the brain is nearly the whole bill, so the split saves money mainly by keeping raw text and long output away from the brain, and Sonnet 5.6 alone (half of Opus's price) is a hard rival.
- Break-even sums: `analysis/breakeven.py`. Token counts there are assumptions until replaced by measured ones.
- openrouter-vendors back: in the OpenRouter test Haiku 5.5 ALONE was tested and also got 10/10 at $0.0044, against $0.020 for Sonnet + Haiku workers and $0.087 for Sonnet alone. So that test does not support the split: the cheap model alone wins. Vals AI (50 apps): teams cost 1.8x to 5.1x solo, one significant gain. To give a reader: Vals AI, Devin Fusion chart, the Cambridge/Google preprint (only seen via press; find the original).
- To add to breakeven.py: Sonnet lead + Haiku workers, and cheap lead + cheap workers, as rivals.
