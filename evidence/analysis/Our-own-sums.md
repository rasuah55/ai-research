# Our own sums

What we worked out ourselves, beyond what the sources say. Prices are list prices of 23 December 2026. All code can be rerun.

## 1. Where does the money go?

From this project's own logs ([code](code/where_the_money_went.py)):

| Who | Cost | Storing new text | Re-reading old text | Writing answers |
|---|---|---|---|---|
| 7 topic sessions, mostly on Opus | $33 | 57% | 25% | 18% |
| 62 Sonnet helpers | $30 | 54% | 21% | 26% |
| 122 Haiku helpers | $6 | 25% | 47% | 28% |
| The one long chat that directed it all | $75 | 52% | 22% | 26% |

Every topic session began with about 84,000 tokens before doing anything: $0.67 on Opus, $0.34 on Sonnet. A helper inside a session began with about 8,000.

**So:** fewer sessions, fewer loaded tools, and nothing read that isn't needed. *Wrong if* sessions elsewhere load much less.

## 2. When to shorten a long chat

Shortening costs one full re-read plus a new summary. After that every turn is cheaper. The cheapest point ([code](code/compaction_timing.py)): Opus and Sonnet at 80,000 to 130,000 tokens, Fable at 110,000 to 184,000, Haiku at 60,000 to 97,000. It pays back after about 10 turns on Opus. **This is price alone, and the curve is nearly flat.** The one direct test found that shortening early costs more and lowers success, so the advice is to [keep the default](../../streams/05-shrinking-ai-context/report.md). *Wrong if* the summary drops something that later needs a second reading.

## 3. Do more voters help?

Little, because models make the same mistakes ([code](code/correlated_votes.py)). Take voters that are each right 75% of the time, with an error overlap of 0.4. Three voters reach 77.6%, five 78.5%, and no number passes 80.4%. *Wrong if* the voters' mistakes are nearly unrelated.

## 4. Cheap first, then step up

With a real test, this about halves the cost at no loss once the cheap model gets 55% right ([code](code/step_up.py)). With an AI judge that passes 30% of wrong answers, it loses 2 to 13 points. On look-ups, [our test](../results/Tests-1-and-2.md) lost nothing with Haiku as the judge.

## 5. Ask the cheap model again, or step up?

If it failed *k* times, the chance that the next try is right falls in a predictable way ([formula and code](code/retry_or_step_up.py)). Checked against 15 published results, it was off by 0.7 points on average and 3.0 at most. With a perfect check, three to seven cheap tries pay. If the check lets 5% through, two or three. At 15%, one.

**Tested since:** for Haiku 5.5 the formula was 10 points too optimistic, so the rule is dropped there. Step up after the first failed check ([test 2](../results/Tests-1-and-2.md)).

## 6. How good must a check be?

For "low effort first, redo failures at high", the check must catch at least [82% of the failures](../../streams/08-strong-brain-cheap-workers/analysis/redo_check.txt). Otherwise high effort throughout solves more.

## 7. What is a win on a small test worth?

If ideas help as rarely as at Google and Bing (about 15%), only 28% of the rules that win on 8 cases run once are truly good. Screening on 8 and confirming on 20 new cases, three runs each, [raises that to 71%](../../streams/04-other-fields-improve/analysis/what_a_win_means.txt).

## 8. Repairs and general changes need different tests

A repair works on one kind of task, so random cases rarely show it. In [our simulation](../../streams/02-self-improving-ai/analysis/repair_or_general.txt), 20 random cases missed 59% of the true repairs. Fourteen chosen ones missed 18%, with fewer runs.

## 9. Does price still speak for decision models?

No. Sorting 1,000 items of 800 tokens with Haiku 5.5 costs about 9 cents. A cheaper scorer saves only cents. It would have to be more accurate, or better at knowing when it is unsure. *Wrong if* the items run into the millions.
