# Packet 3

## 1
**Finding:** Time limits can pass for skill.** A 20-point gap between two harnesses fell to about zero when both got up to 32 times longer ([2611.08417]).
**Sources:** https://arxiv.org/abs/2611.08417
**Stands under:** In short

## 2
**Finding:** Swing side.** LangChain moved one model from 52.8 to 66.5, but tuned on the test it reported ([LangChain]). ForgeCode's 81.8% fell to about 71.7% without files that held answers ([DebugML]). In 21 settings, overfitting explained 54% of the gains from automatic harness tuning ([2610.22466]).
**Sources:** https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering https://debugml.github.io/cheating-agents/ https://arxiv.org/abs/2610.22466
**Stands under:** The conflict: no difference, or 13 to 21 points?

## 3
**Finding:** Packs | Superpowers, BMAD, Spec Kit, OpenSpec, GSD Core | MIT, active | Depends on the harness | One vendor test: 40 to 42 of 50 tickets against 36 without ([Uvik])
**Sources:** https://uvik.net/spec-driven-development-benchmark/
**Stands under:** The harness map

## 4
**Finding:** An advisor built on Claude Code's own advisor | Nothing: it [switches off on 5 January 2027]
**Sources:** https://code.claude.com/docs/en/advisor.md
**Stands under:** Don't rebuild

## 5
**Finding:** What gets thrown away as models improve:** long prompts, forced checklists, context resets, special tools. Anthropic kept the planner and says the useful combinations [move rather than shrink].
**Sources:** https://www.anthropic.com/research/harness-design-long-running-apps
**Stands under:** What weaker models need

## 6
**Finding:** A legal harness beat Codex and Claude Code by 7.4 to 13.8 points, but carried one skill file per scored case ([2606.04602]). A science one scored 81.0 against 57.4, with 8 of its 23 scored papers used in tuning ([2606.21005]). So their gain on new work is unknown.
**Sources:** https://arxiv.org/abs/2606.04602 https://arxiv.org/abs/2606.21005
**Stands under:** Outside coding

## 7
**Finding:** The rival to beat is one cheap model alone.** In a small reading test, Sonnet with DeepSeek workers cost $0.017 a task against $0.087 for Sonnet alone. Haiku alone cost $0.0044, with the same perfect score ([OpenRouter]; 10 questions, 3 runs).
**Sources:** https://openrouter.ai/blog/tutorials/subagents/
**Stands under:** In short

## 8
**Finding:** F6 The brain's diary | Partly: Claude Code keeps [memory files] and resumes sessions | Handoff notes save effort; patches, data format and backup plans are unproven | `change` | Notes cut prompt tokens by 42 to 63%, with small effects on success ([2606.02875]). Keep one short handoff file. Drop scenario plans until a failure calls for them.
**Sources:** https://code.claude.com/docs/en/memory.md https://arxiv.org/abs/2606.02875
**Stands under:** What this means for the plan

## 9
**Finding:** P1 Small index, skills on demand | Yes: Claude Code [skills] and path-scoped rules | The mechanism works; success gains are uneven | `reuse` | Nothing to build. Put must-follow rules next to the task as well.
**Sources:** https://code.claude.com/docs/en/skills.md
**Stands under:** What this means for the plan

## 10
**Finding:** Don't build a harness.** Swapping one finished harness for another mostly changes the bill. Across 7,092 runs, average success varied by 1.8 points between harnesses and 15.9 between models ([HarnessTax]). That study could only see gaps of about 12 points or more for a single model, so "no large difference" is the honest reading.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** In short

## 11
**Finding:** Anthropic's own audit commands, applied to eight planted anti-patterns on the toy benchmark, cut cost per ticket by about 0.8% with accuracy up about 23 points, and the author warns that the patterns were planted by themselves.
**Sources:** https://claude.dev/blog/unhobbling-agent-harnesses/
**Stands under:** section 'Applying this guidance' and Figure 10

## 12
**Finding:** Missing:** the quote check, a spending cap, a job log, and proof that DeepSeek's tool calls work through Pi. DeepSeek returns [an error] if its thinking text is not sent back.
**Sources:** https://github.com/anomalyco/opencode/issues/24122
**Stands under:** The recommended base
