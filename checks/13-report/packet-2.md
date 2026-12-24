# Packet 2

## 1
**Finding:** A judge can fail through its wiring.** In a live system, the pass or fail gate flagged [none of 100 rounds] in which people confirmed 23 defects.
**Sources:** https://arxiv.org/abs/2606.10315
**Stands under:** When an AI judge is good enough

## 2
**Finding:** Claude's `plugin eval` | Plan allowance or API key | Runs each case [three times, with and without] | No cost cap unless set
**Sources:** https://code.claude.com/docs/en/plugins/plugin-evals
**Stands under:** Ready tools

## 3
**Finding:** More computing power alone moved one score by [6 points].
**Sources:** https://anthropic.com/engineering/infrastructure-noise
**Stands under:** How much a result can move by itself

## 4
**Finding:** Find where a run broke by replaying it, not by reading it.** The best of six models named the first mistake in only [27 to 32% of long runs]. Replaying from a suspected step with a fix [did better on all four tests].
**Sources:** https://arxiv.org/abs/2609.17930 https://arxiv.org/abs/2606.09071
**Stands under:** In short

## 5
**Finding:** Accuracy falls with length: [94% on short runs, 50% on long ones], with planted errors.
**Sources:** https://arxiv.org/abs/2607.09996
**Stands under:** Finding where a run broke

## 6
**Finding:** DeepEval | [Free] | Ready-made measures | Comparing runs needs its hosted service
**Sources:** https://raw.githubusercontent.com/confident-ai/deepeval/main/README.md
**Stands under:** Ready tools

## 7
**Finding:** For ordinary programs that fail the same way each time, automatic narrowing works very well: [896 lines to one in 57 tests].
**Sources:** https://www.st.cs.uni-saarland.de/publications/files/zeller-tse-2002.pdf
**Stands under:** Finding where a run broke

## 8
**Finding:** Let code or a person decide pass or fail.** An older AI judge passed failed work in [40% of all episodes]. A stronger one, once given the rules, failed 40 of 55 correct ones.
**Sources:** https://arxiv.org/abs/2611.14581
**Stands under:** In short

## 9
**Finding:** Formatting sways them more than order or length.** Markdown was the [largest bias] across five judges.
**Sources:** https://arxiv.org/abs/2604.23178
**Stands under:** When an AI judge is good enough

## 10
**Finding:** Six coding setups ran the same benchmark ten times each. A single run's score moved by [2.2 to 6.0 points] depending only on which run was looked at.
**Sources:** https://arxiv.org/abs/2602.07150
**Stands under:** How much a result can move by itself

## 11
**Finding:** Against human labels on customer-service agent runs, a GPT-4.1-mini judge wrongly passed failed work in 1.8% of all episodes and wrongly failed good work in 39.9%, so it agreed with people on task correctness 58.4% of the time.
**Sources:** https://arxiv.org/abs/2611.14581
**Stands under:** Section 5.2 and Table 5 (page 13, version 2 of 15 Dec 2026)
