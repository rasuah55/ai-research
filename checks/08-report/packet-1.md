# Packet 1

## 1
**Finding:** The 5.3% figure isn't about confidence.** It is how often the bigger model [turns a right answer wrong] if you always step up. It fixes 12.4%.
**Sources:** https://arxiv.org/abs/2609.07786
**Stands under:** Corrections to the plan

## 2
**Finding:** F8 Search the full record | Yes | Promising, thin | `keep` | Without the rule, agents skipped the search on [48 to 89% of questions]. One author, own product, 50 questions.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** What this means for the plan

## 3
**Finding:** F3 What comes back | Finding, exact quote, source, and a line saying whether the search worked. That line cut made-up values from [14.10% to 0.87%]. | Evidence
**Sources:** https://arxiv.org/abs/2609.14758
**Stands under:** Design sheet, for when you do split

## 4
**Finding:** F9 Checks in code | Yes | Needed, not enough | `keep` | Rules in code caught [27 of 55 cheats]. A model reading the record caught all 55.
**Sources:** https://arxiv.org/abs/2611.23335
**Stands under:** What this means for the plan

## 5
**Finding:** Verbatim quotes are easy for models to produce but often do not support the claim; a quote-presence check alone would pass them. Claude Opus 5 attached quotes to 37.1% of its claims but fully substantiated only 98.0%.
**Sources:** https://arxiv.org/abs/2609.15964
**Stands under:** Abstract

## 6
**Finding:** The 52% figure isn't about when to step up.** It measures whether a model [knows to call a tool at all].
**Sources:** https://arxiv.org/abs/2609.26532
**Stands under:** Corrections to the plan

## 7
**Finding:** M7 Fixed or free roles | Yes | Unsettled | `keep` fixed | The evidence is [two models, 8 runs each]. Fixed roles helped the weaker one.
**Sources:** https://arxiv.org/abs/2603.28990
**Stands under:** What this means for the plan

## 8
**Finding:** [Coding, 134 tasks] | Opus 5.5 + Haiku 5.5: 67.9%, $3.27 | Opus alone: 72.1%, $4.78 (medium); 63.0%, $1.84 (low) | Tie with lower effort | Vendor, no Sonnet
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Matched comparisons

## 9
**Finding:** [Database rebuild] | Opus 4.8 planner + cheap workers: $1,339, about 85% at 4 hours | Grok 4.5 in both roles: $1,928, 80% | Split, narrowly | Vendor, one run, read from charts
**Sources:** https://cursor.com/blog/agent-swarm-model-economics
**Stands under:** Matched comparisons

## 10
**Finding:** Our reading: worker quality sets the ceiling on reading jobs.** Under the same Opus lead, swapping Haiku for Sonnet workers added 0.154. Swapping the Opus lead for Fable 5.2 over Haiku workers added [0.039]. A brain can't judge what a worker didn't notice. *Wrong if* a second worker pass closes the gap for less than the price of better workers.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Our analysis

## 11
**Finding:** The 48 to 89% figure** comes from [2611.39334], not Compact-Bench.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** Corrections to the plan

## 12
**Finding:** [Coding, 50 tasks] | GPT-6.1-Sol + Qwen: 29, $0.81 | Sol alone, high: 29, $2.11 | Split | No low-effort rival
**Sources:** https://arxiv.org/abs/2611.33098
**Stands under:** Matched comparisons
