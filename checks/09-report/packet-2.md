# Packet 2

## 1
**Finding:** The filter matters.** Over 584 tools, a meaning-based filter beat the whole list, and [keyword filtering was worse than no filter].
**Sources:** https://arxiv.org/abs/2606.17519
**Stands under:** How should it choose?

## 2
**Finding:** Hand-written skills matched to the task raised success by [18 points with one skill, 19 with two or three, 10 with four or more]. 13 of 87 tasks got worse.
**Sources:** https://arxiv.org/abs/2602.12670
**Stands under:** Do skills help at all?

## 3
**Finding:** Instruction files that are always loaded [added about a fifth to the cost] and didn't raise success in general.
**Sources:** https://arxiv.org/abs/2602.11988
**Stands under:** Do skills help at all?

## 4
**Finding:** Fifteen models picking from 10 to 500 skills all lost accuracy steadily, [about 3 points per doubling]. There was no cliff.
**Sources:** https://arxiv.org/abs/2605.16508
**Stands under:** How big can the list get?

## 5
**Finding:** Harm rarely comes from an off-topic skill. It comes from [advice that sounds right and is wrong], or from extra steps.
**Sources:** https://arxiv.org/abs/2608.11888
**Stands under:** Do skills help at all?

## 6
**Finding:** Five strong judges voting were [less accurate than the best one]. Nine judges were worth [about two].
**Sources:** https://arxiv.org/abs/2612.11523 https://arxiv.org/abs/2605.29800
**Stands under:** Do several choosers that agree do better?

## 7
**Finding:** Your own tool search. [Claude Code has one], on by default.
**Sources:** https://code.claude.com/docs/en/agent-sdk/tool-search.md
**Stands under:** Don't build

## 8
**Finding:** Descriptions are [always in the context], cut at 1,536 characters each. Once the list passes 1% of the context window, the descriptions of the least-used skills are dropped, and only their names stay.
**Sources:** https://code.claude.com/docs/en/skills
**Stands under:** In Claude Code

## 9
**Finding:** 5. **"None" is a normal answer.** Strong models [reach for skills they don't need]. *Evidence.
**Sources:** https://arxiv.org/abs/2608.04828
**Stands under:** 12 to 60 procedures

## 10
**Finding:** An agent searching in several steps | Full text changed little, 1 to 2 points | [2604.04323]
**Sources:** https://arxiv.org/abs/2604.04323
**Stands under:** What should the chooser see?

## 11
**Finding:** Letting it learn from use** (a "bandit") doesn't suit one person. Trying each of 60 procedures 90 times takes 5,400 jobs, nine months at 20 a day. A trained chooser of working methods gained [only 2.8 points over the best fixed one].
**Sources:** https://arxiv.org/abs/2604.06753
**Stands under:** What the index costs
