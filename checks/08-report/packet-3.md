# Packet 3

## 1
**Finding:** Works sometimes: a strong plan for a cheap doer in code.** GPT-5.4 planning for MiniMax-M2.7 solved 76.2% of tasks, against [68.2% for GPT-5.4 in both roles], for less money. But no plain single model was tested, and this was the best of 64 pairings. Another pairing, Opus 4.6 planning for GLM-5.1, lost 36 points against an equal-cost blend. The match matters, and you can't guess it in advance.
**Sources:** https://arxiv.org/abs/2606.20629
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** The split also pays when the material is too big for one session.** On 22 million tokens of code with planted faults, Opus 5.5 with Sonnet 5.5 workers matched Opus alone at medium effort (0.831 against 0.827, where 1 is perfect) for [$139 instead of $200]. With Haiku 5.5 workers it fell to 0.677 but cost only $47.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** In short

## 3
**Finding:** [Long documents] | GPT-4o + small local model: 0.709, $0.042 | GPT-4o alone: 0.724, $0.233 | Split | Worker counted as free
**Sources:** https://arxiv.org/abs/2502.15964
**Stands under:** Matched comparisons

## 4
**Finding:** In a small mixed-model test, a Sonnet 5 coordinator with parallel Haiku 4.5 workers beat 20.4x Haiku 4.5 alone by +2 points, but cost 0.39x and 0.56x of the Sonnet 5 single agent while scoring much lower, and the Sonnet 5 single agent beat the 2x mixed MAS on both accuracy and cost.
**Sources:** https://arxiv.org/html/2612.28759
**Stands under:** Section 4.2 "Mixed-capability MAS." (Appendix E.3)

## 5
**Finding:** The last column is where the split stops being cheaper than Sonnet alone. For Opus 5.6 alone at low effort, use the Sonnet column as a rough guide. On one public index it costs [the same as Sonnet at high effort, $1.42 against $1.40, and scores higher, 59 against 54].
**Sources:** https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Stands under:** Break-even sums

## 6
**Finding:** F5 Effort, not caps | Yes | Yes | `keep` | The model [can't see a cap], so it doesn't economise. Cut-off work is still billed.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What this means for the plan

## 7
**Finding:** Workers:** 2 to 4 at first. In one study speed gains were nearly [flat from two to eight]. Go higher only when the parts are fully separate.
**Sources:** https://arxiv.org/abs/2612.30721
**Stands under:** Design sheet, for when you do split

## 8
**Finding:** M4 Step up on failed checks | Yes | Yes, with a real check | `keep` | [Low first, failures at high]. The check must catch [at least 82% of failures](analysis/redo_check.txt). No test compares it directly with stepping up on confidence.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What this means for the plan

## 9
**Finding:** F2 Where the strong model sits | Partly | Depends on the job | `test` | No study moves one strong model through all the roles at a fixed budget. In [one study] the planner mattered most in medical tasks and the doer in finance.
**Sources:** https://arxiv.org/abs/2606.20629
**Stands under:** What this means for the plan

## 10
**Finding:** [Fault search, 22M tokens] | Opus 5.5 + Sonnet 5.5: 0.831, $139 | Opus 5.5 alone, medium: 0.827, $200 | Split | Vendor, one test set
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Matched comparisons

## 11
**Finding:** F9 Checks in code | Yes | Needed, not enough | `keep` | Rules in code caught [27 of 55 cheats]. A model reading the record caught all 55.
**Sources:** https://arxiv.org/abs/2611.23335
**Stands under:** What this means for the plan
