# Packet 3

## 1
**Finding:** Why this split:** Claude Code does not natively give its helpers a different provider. A relay or OpenCode can, but a Claude plan login may not be [used through other tools], so the brain would need paid API access. Calling Pi as a command should keep Claude on its normal login (our reading).
**Sources:** https://code.claude.com/docs/en/legal-and-compliance
**Stands under:** The recommended base

## 2
**Finding:** Changing only the claim contract (what the agent must report as done) with identical feedback changed silent failures from 5 of 156 to 14 of 156, and claim precision from 68% to 96%; the authors attribute the effect to the contract, not to the feedback.
**Sources:** https://arxiv.org/abs/2611.10063
**Stands under:** Abstract

## 3
**Finding:** Don't build a harness.** Swapping one finished harness for another mostly changes the bill. Across 7,092 runs, the typical spread in success was 1.8 points between harnesses and 15.9 between models ([HarnessTax]). For a single model the study could only see gaps of about 12 points or more.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** In short

## 4
**Finding:** P7 Mixing frameworks through an index | Plugins and rule folders do the mechanics | We found no test of mixing, for or against | `drop` | Upkeep with no shown benefit. Even single skill libraries gave a significant gain in only 9 of 54 settings ([2612.26833]). Copy a single useful part by hand when needed.
**Sources:** https://arxiv.org/abs/2612.26833
**Stands under:** What this means for the plan

## 5
**Finding:** Toolkit | LangGraph with [Deep Agents] | Active | Yes | Saves state; you write code
**Sources:** https://raw.githubusercontent.com/langchain-ai/deepagents/HEAD/README.md
**Stands under:** The harness map

## 6
**Finding:** P1 Small index, skills on demand | Yes: Claude Code [skills] and path-scoped rules | The mechanism works; success gains are uneven | `reuse` | Nothing to build. Repeating must-follow rules next to the task is cheap and may help.
**Sources:** https://code.claude.com/docs/en/skills.md
**Stands under:** What this means for the plan

## 7
**Finding:** Time limits can pass for skill.** A 20-point gap between two harnesses fell to about zero when both got up to 32 times longer. With a smaller model, 5 of 30 points remained ([2611.08417]).
**Sources:** https://arxiv.org/abs/2611.08417
**Stands under:** In short

## 8
**Finding:** 1. **Missed evidence.** We found no tested check for AI agents that asks "was something relevant left unread?" Document review has one worth borrowing: read a random sample of the leftovers to estimate what was missed ([2108.12746]).
**Sources:** https://arxiv.org/abs/2108.12746
**Stands under:** Real gaps

## 9
**Finding:** Open | **OpenCode** | [MIT], 1.19.6 | Yes | A different provider for each helper
**Sources:** https://raw.githubusercontent.com/anomalyco/opencode/HEAD/LICENSE
**Stands under:** The harness map

## 10
**Finding:** Swing side.** LangChain moved one model from 52.8 to 66.5, but tuned on the test it reported ([LangChain]). ForgeCode's 81.8% fell to about 71.7% without files that held answers ([DebugML]). In 21 settings, overfitting explained 54% of the gains from automatic harness tuning ([2610.22466]).
**Sources:** https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering https://debugml.github.io/cheating-agents/ https://arxiv.org/abs/2610.22466
**Stands under:** The conflict: no difference, or 13 to 21 points?

## 11
**Finding:** F6 The brain's diary | Partly: Claude Code keeps [memory files] and resumes sessions | Handoff notes save effort; patches, data format and backup plans are unproven | `change` | Notes cut prompt tokens by 42 to 63%, against handing over the files alone; the raw log did as well ([2606.02875]). Keep one short handoff file.
**Sources:** https://code.claude.com/docs/en/memory.md https://arxiv.org/abs/2606.02875
**Stands under:** What this means for the plan
