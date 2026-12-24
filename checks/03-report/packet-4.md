# Packet 4

## 1
**Finding:** With real tests, trying again works. One model solved [16% of coding issues with one try and 56% with 250]. With a leaky check the best number is [very low, often five or fewer].
**Sources:** https://arxiv.org/abs/2407.21787 https://arxiv.org/abs/2411.17501
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** Each round fixes some errors and breaks some right answers. One base model fixed 4.6 points and broke 15.8, going [from 52.6% to 41.4%]. After training for exactly this, it went from 60.0% to 64.4%.
**Sources:** https://arxiv.org/abs/2409.12917
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** "Logic forbids self-improvement."* What is proved is narrower: with unlimited runs, no checker can accept every real improvement and nothing else. Improvement measured from outside is possible, but it can be expensive: one self-rewriting agent went [from 20% to 50% on coding tasks at about $22,000 a run]. It also once scored well on its own measure without fixing the problem.
**Sources:** https://arxiv.org/abs/2505.22954
**Stands under:** Which comparisons hold

## 4
**Finding:** Self-checking: in planning puzzles, a model checking itself [made results collapse, while a sound outside checker improved them].
**Sources:** https://arxiv.org/abs/2402.08115
**Stands under:** What works, what doesn't, and when

## 5
**Finding:** Learn from the worker's own mistakes** ([source]) | Examples come from the learner's own runs | Examples come only from the expert | Fix cards on real failures of the cheap worker | Cards from its own failures beat cards from the expert's runs
**Sources:** https://arxiv.org/abs/1011.0686
**Stands under:** The principles, one row each

## 6
**Finding:** Even formal proof has a gap. One agent's maths statements compiled 87% of the time but [said the right thing only 58%].
**Sources:** https://arxiv.org/abs/2611.01357
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** Can hurt strong models. The same written rules took [Kimi from 50 to 73, Haiku 4.5 from 84 to 77 and Opus 4.6 from 83 to 74].
**Sources:** https://arxiv.org/abs/2606.10457
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** Mathlib's speed work produced measured gains: one typeclass refactor cut inference time by 6% (20% overall compile speedup), and another unbundling gave a 33% speedup in instance synthesis (19% fewer build instructions).
**Sources:** https://arxiv.org/html/2508.21593
**Stands under:** Section 5.1 and 5.2

## 9
**Finding:** A narrow check can make things worse. After ten rounds [44% of code chains had more security holes] than at the start. Adding a standard scanner raised the hidden kind from 12.5% to 20.8%, because the scanner doesn't look for removed safeguards.
**Sources:** https://arxiv.org/abs/2603.08520
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** Fails on judgement: programs that label Yelp reviews cost $0.005 instead of $3.87, but accuracy fell [from 0.85 to 0.58]. On two spam sets they did about as well as the model.
**Sources:** https://arxiv.org/abs/2407.11004
**Stands under:** What works, what doesn't, and when

## 11
**Finding:** Tests: stronger tests rejected [about 20% of code fixes that had passed] a standard benchmark.
**Sources:** https://arxiv.org/abs/2603.00520
**Stands under:** What works, what doesn't, and when
