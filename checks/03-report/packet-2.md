# Packet 2

## 1
**Finding:** In Hex, the search-guided policy network beat the vanilla MCTS baseline 56% of games, while doubling vanilla MCTS iterations gave only a 97% win rate.
**Sources:** https://arxiv.org/abs/1705.08439
**Stands under:** Section 5.1 Using the Policy Network

## 2
**Finding:** Asking the same model again is a weak second opinion.** After one wrong answer GPT-4o was right [21% of the time on the next try, and 7% after three].
**Sources:** https://arxiv.org/abs/2612.32959
**Stands under:** In short

## 3
**Finding:** Good versions notice this and hand over. In a test on 147 mostly nasty problems, [51 were beyond the rough solver, and the program switched to the precise one by itself].
**Sources:** https://hpcg.icl.utk.edu/files/publications/2006/icl-utk-273-2006.pdf
**Stands under:** What works, what doesn't, and when

## 4
**Finding:** Rounds multiply certainty only if each is freshly random** ([source]) | Each check draws new randomness | The same model checks twice | A second look needs a new angle, model or test | Same-model re-checks catch few of the misses
**Sources:** https://arxiv.org/abs/0912.3925
**Stands under:** The principles, one row each

## 5
**Finding:** "No free lunch means no method is better in general."* The theorem needs [a set of problems that real work doesn't form].
**Sources:** https://arxiv.org/abs/1507.00581
**Stands under:** Which comparisons hold

## 6
**Finding:** Tests written by AI: 50 per problem [often caught fewer than 60% of wrong solutions].
**Sources:** https://arxiv.org/abs/2507.06920
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** 3. Where a rewriting loop ends.** If each round fixes a share *f* of wrong answers and breaks a share *b* of right ones, quality heads for *f ÷ (f + b)*, wherever it starts. Others [published this first and matched it to real runs]. What we add is the use: a draft already better than *f ÷ (f + b)* should not go round again. With the base model above (fixes 10% of wrong answers, breaks 30% of right ones) that point is about 24%, so nearly any draft gets worse. *Wrong if* rates change a lot from round to round.
**Sources:** https://arxiv.org/abs/2508.16456
**Stands under:** Our analysis

## 8
**Finding:** Noise averages out, bias stays** ([source]) | Errors are random | The judge leans one way | Fix a leaning judge; more rounds won't | Rounds with a lenient judge level off below the truth
**Sources:** https://arxiv.org/abs/1902.00629
**Stands under:** The principles, one row each

## 9
**Finding:** Works: a coding agent wrote solvers for $0.85 to $2.00 once. Together they solved [85% of a hard puzzle set with no model calls], 16 points above repeated model calls.
**Sources:** https://arxiv.org/abs/2605.05485
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** M4** Step up on failed checks | Yes | Yes, if the check is good | `keep`, with a limit | Measure the check first. One confidence-based step-up matched the strong model at a third of the cost, but [stepping up at random did as well].
**Sources:** https://arxiv.org/abs/2610.20634
**Stands under:** What this means for the plan

## 11
**Finding:** Majority voting works for independent voters** ([source]) | Mistakes are unrelated | Mistakes overlap | More voters stop helping quickly | Votes 6 to 25 add under 2 points
**Sources:** https://arxiv.org/abs/2607.23931
**Stands under:** The principles, one row each
