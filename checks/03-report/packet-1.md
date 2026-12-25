# Packet 1

## 1
**Finding:** OnlineTune (SIGMOD 2022) tunes a live cloud database online with a safety rule: each iteration's performance must stay at or above a threshold set to the vendor default configuration's performance; it reports 91.0-165.3% fewer unsafe recommendations than prior tuners while gaining 14.4-99.5% cumulative performance.
**Sources:** https://arxiv.org/abs/2203.14473
**Stands under:** Abstract

## 2
**Finding:** The check sets the quality, not the worker.** In numerical computing, a rough solver plus a precise check ends up [as accurate as the check, whatever the solver's precision]. The same logic holds for a cheap model.
**Sources:** https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf
**Stands under:** In short

## 3
**Finding:** The check sets the end quality** ([source]) | The check is precise and tasks are within the worker's reach | Tasks are too hard, or the check leaks | Spend on the check before the worker | A better check helps more than a better cheap model
**Sources:** https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf
**Stands under:** The principles, one row each

## 4
**Finding:** 2. Two numbers predict what another try is worth.** Take *p*, the share right on the first try, and *r*, how strongly two tries on the same question succeed or fail together. With *s* = (1 − r) ÷ r, the chance that the next try is right after *k* wrong ones is about **p × s ÷ (s + k)**. We took *p* and *r* from [one study's tables] and predicted 15 results it reports after three or ten failures. The average gap was 0.7 points and the largest 3.0, [with nothing tuned](../../evidence/analysis/code/retry_or_step_up.py). The curve is a standard one from statistics; using it as a stopping rule is ours.
**Sources:** https://arxiv.org/abs/2612.32959
**Stands under:** Our analysis

## 5
**Finding:** Turning weak learners into a strong one.* It needs learners better than chance on every reshuffled version of the problem. Even [1% wrong labels can break it].
**Sources:** http://www.schapire.net/papers/explaining-adaboost.pdf
**Stands under:** Which comparisons hold

## 6
**Finding:** A 2026 study put it well: the bottleneck is [not which skills are in the library, but which skills each task should see].
**Sources:** https://arxiv.org/abs/2606.15390
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** Compiled guidance goes stale. A program tuned with six-month-old usage data ran [3.5% faster where 13% was possible].
**Sources:** https://arxiv.org/abs/2401.17168
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** Long relays wear documents down. GPT-5.4 scored [80% on keeping the content intact after 10 edits, 73% after 20 and 59% after 100].
**Sources:** https://arxiv.org/abs/2604.15597
**Stands under:** What works, what doesn't, and when

## 9
**Finding:** Works for form, not meaning. Rules beat a model on fixed formats [(79 against 75) and lost where meaning matters (48 against 57)]. Written in one go, the meaning rules scored 7. Testing and repairing took them to 48.
**Sources:** https://arxiv.org/abs/2607.01293
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** The best feedback is one concrete failing example. Returning the first one cut the programs needed [sevenfold].
**Sources:** https://arxiv.org/abs/2605.16142
**Stands under:** What works, what doesn't, and when

## 11
**Finding:** A program-writing system that built its own library beat the same search without one by [0.5, 0.3 and 11 points] in three small fields. Routines without names and descriptions made it worse.
**Sources:** https://arxiv.org/abs/2310.19791
**Stands under:** What works, what doesn't, and when
