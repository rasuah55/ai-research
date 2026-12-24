# Packet 1

## 1
**Finding:** Doesn't work: assuming "wide reading" is enough.** On a wide-search test, one agent with a notebook beat a tuned team by [3.3 to 6.9 points] with all four models, though one gap was not clear. The team used one model throughout. So wide reading alone is no reason to split.
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** The 48 to 89% figure** comes from [2611.39334], not Compact-Bench.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** Corrections to the plan

## 3
**Finding:** M7 Fixed or free roles | Yes | Unsettled | `keep` fixed | The evidence is [two models, 8 runs each]. Fixed roles helped the weaker one.
**Sources:** https://arxiv.org/abs/2603.28990
**Stands under:** What this means for the plan

## 4
**Finding:** The goal-over-guidelines result is a maths test** on a [very small model]. It doesn't show how to brief workers.
**Sources:** https://arxiv.org/abs/2506.11578
**Stands under:** Corrections to the plan

## 5
**Finding:** Our reading: helper quality matters where a miss stays invisible.** In coding, a tiny model that solved 0 of 30 tasks alone was [as good a helper] as one that solved 5. A failed test shows itself. In the fault search, Haiku instead of Sonnet workers cost 0.154, while a stronger lead over Haiku workers added only [0.039]. A brain can't judge what a worker didn't notice. *Wrong if* a second worker pass closes the gap for less than the price of better workers.
**Sources:** https://arxiv.org/abs/2611.33098 https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Our analysis

## 6
**Finding:** A brain that only reads reports does badly.** In another study the lead model had no tools of its own. Sonnet 5 leading Haiku 4.5 got 66.8% for $1.51 a question; Sonnet 5 alone got [79.6% for $1.25].
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** In short

## 7
**Finding:** Permissions:** check each action against the person's original request. Strong leads with cheap workers overstepped in [12.5% of tasks, against 0.6%] for all-strong teams.
**Sources:** https://arxiv.org/abs/2608.07556
**Stands under:** Design sheet, for when you do split

## 8
**Finding:** The 5.3% figure isn't about confidence.** It is how often the bigger model [turns a right answer wrong] if you always step up. It fixes 12.4%.
**Sources:** https://arxiv.org/abs/2609.07786
**Stands under:** Corrections to the plan

## 9
**Finding:** Step-level SLM-to-LLM collaboration (RADA) reports that existing collaboration methods decide by response-level confidence or fixed rules, and its adaptive method improved average math accuracy for Gemma3 4B-12B from 42.70% (STEER) to 38.37%, a gain of 4.33 points.
**Sources:** https://arxiv.org/abs/2612.07094
**Stands under:** Section 4.2 Main Results; Abstract

## 10
**Finding:** [Database rebuild] | Opus 4.8 planner + cheap workers: $1,339, about 85% at 4 hours | Grok 4.5 in both roles: $1,928, 80% | Split, narrowly | Vendor, one run, read from charts
**Sources:** https://cursor.com/blog/agent-swarm-model-economics
**Stands under:** Matched comparisons

## 11
**Finding:** [Shorter coding, 75 and 50 tasks] | Same: 63, $0.27 and 46, $0.14 | Sol alone, high: 63, $0.62 and 46, $0.24 | Split | As above
**Sources:** https://arxiv.org/abs/2611.33098
**Stands under:** Matched comparisons
