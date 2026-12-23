# Packet 4

## 1
**Finding:** Cheap workers under a strong brain are promising, with mixed results.** On 694 search questions, a strong model got 663 right both alone and with a small worker, and its own cost fell to 41% ([2611.33098]). The worker ran on the authors' own graphics card, about 194 calls a question, and its cost was not counted. In a coding study by others, a cheaper helper gave -2.4 points [-5.5, +0.4] at 1.7 times the cost ([2611.33893]). We found no test on writing.
**Sources:** https://arxiv.org/abs/2611.33098 https://arxiv.org/abs/2611.33893
**Stands under:** In short

## 2
**Finding:** 2. The brain's start-up text can cost more than the workers.** Claude Code sends about 33,000 tokens before any work, against 7,000 for OpenCode ([Systima], a July test). At Fable's $8 per million, one fresh uncached call can cost about $0.26 for that text alone. The plan estimates $0.06 to $0.26 for a whole task. So use one continuing session, or a stripped-down call. For Flash workers the same extra text costs $0.54 per 100 jobs with caching and $7.80 without ([script](analysis/overhead.py)). *It would be wrong if* the current version starts smaller, which one logged call would show.
**Sources:** https://systima.ai/blog/claude-code-vs-opencode-token-overhead
**Stands under:** Our analysis

## 3
**Finding:** On 100 everyday assistant tasks, the middle spread was 47.9 points between models and 8.3 between harnesses ([ShellBench]). Among the five best models it reversed: 7.9 between models, 9.6 between harnesses. Both include noise.
**Sources:** https://arxiv.org/abs/2611.32946
**Stands under:** Outside coding

## 4
**Finding:** Null side.** [METR] found no significant difference between Claude Code or Codex and its own simple setups. Swapping harness flips about as many results as running the same one again ([2610.04433]).
**Sources:** https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/ https://arxiv.org/abs/2610.04433
**Stands under:** The conflict: no difference, or 13 to 21 points?

## 5
**Finding:** Fit, more than "more harness".** Qwen's 39-point spread came from two harnesses; in one, it called tools that did not exist. Across the other five it was 6.8 ([2605.27922]).
**Sources:** https://arxiv.org/abs/2605.27922
**Stands under:** What weaker models need

## 6
**Finding:** A legal harness beat Codex and Claude Code by 7.4 to 13.8 points, but carried one skill file per scored case ([2606.04602]). A science one won by 23.6, with 8 of its 23 scored papers used in tuning ([2606.21005]).
**Sources:** https://arxiv.org/abs/2606.04602 https://arxiv.org/abs/2606.21005
**Stands under:** Outside coding

## 7
**Finding:** Personal | [Hermes Agent] | MIT, 0.19.0 | Yes | Model per helper, timed jobs
**Sources:** https://raw.githubusercontent.com/NousResearch/hermes-agent/HEAD/README.md
**Stands under:** The harness map

## 8
**Finding:** PANINI-DR's compute-matched check: eight independent SLEUTH runs with majority vote used about 64.7 times PANINI-DR's computation and reached 1.12% BCP accuracy, versus 73.3% for PANINI-DR; raising the turn allowance from 20 to 80 gave 76.0% at 2.8 times the prompt tokens.
**Sources:** https://arxiv.org/abs/2610.15208
**Stands under:** Section 4.4 Computation and Research Allowances

## 9
**Finding:** Supported:** save the work itself, not only the chat. Recovery was correct 8% of the time from chat alone and 100% with saved working states ([Crab], authors' own system). Write fixes back into the saved version: without that, success fell from 90.7 to 25.9 in one setup test ([HerAgent]).
**Sources:** https://arxiv.org/abs/2604.28138 https://arxiv.org/abs/2611.18443
**Stands under:** Long-running work

## 10
**Finding:** If it fails:** try OpenCode for the worker, though its own report of [that error] was closed as not planned. If Haiku alone does as well, skip DeepSeek.
**Sources:** https://github.com/anomalyco/opencode/issues/24122
**Stands under:** The recommended base

## 11
**Finding:** Tools | Bash alone took a 550B model from 65.8 to 69.4 at half the cost, but a 30B model from 25.2 to 10.2 and a 128B one from 68.6 to 45.4 ([2609.20804]) | Fit to the model, not its size
**Sources:** https://arxiv.org/abs/2609.20804
**Stands under:** What each part earns
