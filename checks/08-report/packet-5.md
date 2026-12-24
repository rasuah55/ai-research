# Packet 5

## 1
**Finding:** M4 Step up on failed checks | Yes | Yes, with a real check | `keep` | [Low first, failures at high]. No test compares it directly with stepping up on confidence.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What this means for the plan

## 2
**Finding:** Don't make the split the default.** Nobody we found has shown it beating one good mid-priced model at the same money. In the closest direct test, Sonnet 5 leading Haiku 4.5 workers got 66.8% for $1.51 a question. Sonnet 5 alone got [79.6% for $1.25].
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** In short

## 3
**Finding:** F2 Where the strong model sits | Partly | Depends on the job | `test` | No study moves one strong model through all the roles at a fixed budget. In [one study] the planner mattered most in medical tasks and the doer in finance.
**Sources:** https://arxiv.org/abs/2606.20629
**Stands under:** What this means for the plan

## 4
**Finding:** [Code fixes] | GPT-5.4 + MiniMax: 76.2%, $0.021 | GPT-5.4 in both roles: 68.2%, about $0.030 | Split | No plain single agent
**Sources:** https://arxiv.org/abs/2606.20629
**Stands under:** Matched comparisons

## 5
**Finding:** F5 Effort, not caps | Yes | Yes | `keep` | The model [can't see a cap], so it doesn't economise. Cut-off work is still billed.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What this means for the plan

## 6
**Finding:** Works sometimes: a strong plan for a cheap doer in code.** GPT-5.4 planning for MiniMax-M2.7 solved 76.2% of tasks, against [68.2% for GPT-5.4 in both roles], for less money. But no plain single model was tested, and this was the best of 64 pairings. Another pairing, Opus 4.6 planning for GLM-5.1, lost 36 points against an equal-cost blend. The match matters, and you can't guess it in advance.
**Sources:** https://arxiv.org/abs/2606.20629
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** The +80.8% result** compares [teams with single agents], not strong leads with cheap workers.
**Sources:** https://arxiv.org/abs/2512.08296
**Stands under:** Corrections to the plan

## 8
**Finding:** Our reading: the split competes with the effort dial.** Both trade score for money. A split earns its place only when it beats every effort setting of one model. Anthropic gives [the same rule]. Most published wins compare against one expensive setting. *Wrong if* tests with full effort curves show splits ahead on jobs that fit in one session.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Our analysis

## 9
**Finding:** Mixed: asking a stronger adviser.** Sonnet 4.6 with an Opus adviser scored [2.7 points more for 11.9% less]. In newer tests the adviser was often never asked. It then added [12 to 25% to the cost for nothing].
**Sources:** https://claude.com/blog/the-advisor-strategy https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** The last column is where the split stops being cheaper than Sonnet alone. For Opus 5.6 alone at low effort, use the Sonnet column as a rough guide. On one public index it costs [the same as Sonnet at high effort, $1.42 against $1.40, and scores higher, 59 against 54].
**Sources:** https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Stands under:** Break-even sums

## 11
**Finding:** In a small mixed-model test, a Sonnet 5 coordinator with parallel Haiku 4.5 workers beat 20.4x Haiku 4.5 alone by +2 points, but cost 0.39x and 0.56x of the Sonnet 5 single agent while scoring much lower, and the Sonnet 5 single agent beat the 2x mixed MAS on both accuracy and cost.
**Sources:** https://arxiv.org/html/2612.28759
**Stands under:** Section 4.2 "Mixed-capability MAS." (Appendix E.3)
