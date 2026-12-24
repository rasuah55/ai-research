# Packet 5

## 1
**Finding:** Real AI checks leak a lot.** GPT-4o as a judge, shown only the answers, passed [37 to 66% of the wrong ones] in hard maths contests. A frontier model passed [14% of claims its source didn't support, a cheap one 23%].
**Sources:** https://arxiv.org/abs/2510.01591 https://arxiv.org/abs/2610.20634
**Stands under:** In short

## 2
**Finding:** Small coding models did [as well or better starting fresh than repairing their own failed program] (0.749 against 0.688 for the smallest). Seeing the failed attempt hurt them.
**Sources:** https://arxiv.org/abs/2607.26117
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** Rules written by a strong model don't work for a cheap one until tested on it.** One skill left a small model at [26 to 27% with or without it, and at 44% once adapted].
**Sources:** https://arxiv.org/abs/2611.18624
**Stands under:** In short

## 4
**Finding:** Programs that drop to a slower mode when an assumption fails.* The useful part: [a counter stops endless back-and-forth].
**Sources:** https://drops.dagstuhl.de/storage/00lipics/lipics-vol074-ecoop2017/LIPIcs.ECOOP.2017.30/LIPIcs.ECOOP.2017.30.pdf
**Stands under:** Which comparisons hold

## 5
**Finding:** Judges from another model family [help more than the same family].
**Sources:** https://arxiv.org/abs/2512.02304
**Stands under:** What works, what doesn't, and when

## 6
**Finding:** An LLM judge (GPT-4o, answer only) accepted most wrong solutions from a 4B math model on AIME 2025, rejecting only 65.6% of them (false accept 34.4%) while passing 85.1% of right ones.
**Sources:** https://arxiv.org/abs/2510.01591
**Stands under:** Table 1

## 7
**Finding:** It works only while the problem isn't too hard for the rough solver. The solver's error times the problem's difficulty must stay [well below 1]. Beyond that, more rounds don't help.
**Sources:** https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** Don't choose rules by reading them. A model picking the better of two skills was [right 46% of the time, and 16% when the gap was large]. With a checklist that had itself been tested: 74%.
**Sources:** https://arxiv.org/abs/2605.23899
**Stands under:** What works, what doesn't, and when

## 9
**Finding:** F10** No self-tuning while running | Yes | Yes | `keep`, sharper | Each acceptance needs new cases. Live tuning was made safer in databases with a floor at default performance: [91 to 99.5% fewer unsafe settings].
**Sources:** https://arxiv.org/abs/2203.14473
**Stands under:** What this means for the plan

## 10
**Finding:** Revising without an outside check settles; it doesn't improve.** Asked to correct itself twice, GPT-4 went from [95.5% to 91.5% to 89.0%] on school maths.
**Sources:** https://arxiv.org/abs/2310.01798
**Stands under:** In short

## 11
**Finding:** Large test sets survive reuse. About 120 public contests showed [little serious overfitting]; trouble came with very small ones, such as 90 cases.
**Sources:** https://proceedings.neurips.cc/paper_files/paper/2019/file/ee39e503b6bedf0c98c388b7e8589aca-Paper.pdf
**Stands under:** What works, what doesn't, and when
