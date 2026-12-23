# Packet 5

## 1
**Finding:** Up to 16 parallel workers.** Splitting work does not always save time: subagents made runs 24% longer in one test ([HarnessTax]).
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** Corrections to the plan

## 2
**Finding:** Tongyi DeepResearch's "Heavy Mode" runs n parallel agents and then a synthesis model over their compressed reports; the report gives headline scores (HLE 58.1%, BrowseComp-ZH 38.3%) but no matched single-agent-at-equal-compute comparison in this section.
**Sources:** https://arxiv.org/abs/2510.24701
**Stands under:** Section 4.3 Heavy Mode

## 3
**Finding:** The rival to beat is one cheap model alone.** In a small reading test, Sonnet with DeepSeek workers cost $0.017 a task against $0.087 for Sonnet alone. Haiku alone cost $0.0044, with the same perfect score ([OpenRouter]; 10 questions, 3 runs).
**Sources:** https://openrouter.ai/blog/tutorials/subagents/
**Stands under:** In short

## 4
**Finding:** A check pays when the checker knows something the worker doesn't:** a test, a script, a matching quote, a clearly stronger model. Same-strength second opinions gave +0.7 to +6.2 points ([2609.33987]).
**Sources:** https://arxiv.org/abs/2609.33987
**Stands under:** In short

## 5
**Finding:** F9 Checks in plain code | Yes: [Claude Code hooks] run them | Yes, if they report rather than block on doubt | `keep` | In one small study every repair came from a plain-code check and none from the second model ([2612.31933]).
**Sources:** https://code.claude.com/docs/en/hooks https://arxiv.org/abs/2612.31933
**Stands under:** What this means for the plan

## 6
**Finding:** Finish check | A stronger checker on a weaker worker: +3.4 to +6.5 ([2609.33987]); no cost given | Worth it when the checker is better
**Sources:** https://arxiv.org/abs/2609.33987
**Stands under:** What each part earns
