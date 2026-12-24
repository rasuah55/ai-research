# Improvement by repetition: what maths and computer science already know

"A cheap model works, something checks it, a strong model steps in" is a loop. Mathematicians and programmers have studied loops like it for decades: rough solvers corrected by exact checks, compilers that build themselves, test sets that wear out. This report asks which of their rules carry over to AI work, and which don't.

## In short

- **The check sets the quality, not the worker.** In numerical computing, a rough solver plus a precise check reaches [an accuracy that doesn't depend on the solver's precision](https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf), as long as the problem isn't too hard for the rough solver. We think the same logic holds for a cheap model.
- **Real AI checks leak a lot.** GPT-4o as a judge, shown only the answers, passed [37 to 66% of the wrong ones](https://arxiv.org/abs/2510.01591) in hard maths contests. A frontier model passed [14% of claims its source didn't support, a cheap one 23%](https://arxiv.org/abs/2610.20634).
- **To match a strong model that is right 95% of the time, a check on a 70%-right cheap model may let through only 2.5 to 11% of the wrong answers**, by [our sums](../../analysis/code/retry_or_step_up.py). Few AI judges are that good. Tests and exact comparisons can be.
- **Asking the same model again is a weak second opinion.** After one wrong answer GPT-4o was right [21% of the time on the next try, and 7% after three](https://arxiv.org/abs/2612.32959).
- **So the number of tries depends on the check.** With an exact check, about three to seven cheap tries pay off. If the check lets through 5% of wrong answers, stop after two or three. At 15%, try once and step up. For Haiku 5.5, [our own test](../../results/Tests-1-and-2.md) was stricter: step up after the first failed check.
- **Revising without an outside check settles; it doesn't improve.** Asked to correct itself twice, GPT-4 went from [95.5% to 91.5% to 89.0%](https://arxiv.org/abs/2310.01798) on school maths.
- **Rules written by a strong model don't work for a cheap one until tested on it.** One skill left a small model at [26 to 27% with or without it, and at 44% once adapted](https://arxiv.org/abs/2611.18624).
- **Few test cases plus many tries is self-deception.** Pick the best of ten equal versions on seven cases, and it [will seem to score 94% when the truth is 70%](analysis/2_small_tests.py).

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| **R1** Recursive improvement | Yes, in every field | Only under conditions | `change` | A loop needs a check from outside, something new to learn from each round, and a stopping rule. Without them it settles or drifts. |
| **F9** Checks in plain code | Yes | Yes, for what code can decide | `keep` | Judge every check by one number: the share of wrong work it lets through. Code proves form, not meaning. |
| **F10** No self-tuning while running | Yes | Yes | `keep`, sharper | Each acceptance needs new cases. Live tuning was made safer in databases with a floor at default performance: [91 to 99.5% fewer unsafe settings](https://arxiv.org/abs/2203.14473). |
| **F11** Strong model as compiler | Yes | Partly | `change` | Compile, then test and repair with the actual cheap worker. Use it for recurring work that can be checked exactly. |
| **M1** Panels and votes | Yes | Not among similar models | `keep` set aside | Votes need independent mistakes. AI mistakes overlap. By one estimate [21 to 90% of a single agent's error stays](https://arxiv.org/abs/2607.23931), however many vote. |
| **M4** Step up on failed checks | Yes | Yes, if the check is good | `keep`, with a limit | Measure the check first. One confidence-based step-up matched the strong model at a third of the cost, but [stepping up at random did as well](https://arxiv.org/abs/2610.20634). |
| **P5** Cheapest check that can rule out the most, first | Yes, [since 1960](https://arxiv.org/abs/2501.18010) | Yes | `change` | Right idea, wrong formula. Sort by cost ÷ chance of failing. See "Corrections". |
| **P6** Promote on one win and no loss | Partly | No | `change` | With 7 cases it accepts 16% of useless changes. With 100 it rejects 87% of changes worth 10 points. Accept what wins on new cases, then compare with the original once. |
| **P8** How the library improves | Yes, since the 1980s | Yes, with pruning | `change` | Let the library grow, but keep what each task sees small. Test cards per kind of task, and test removing them. |

## What works, what doesn't, and when

**Rough worker, exact check.** The closest old relative is "iterative refinement". A fast, imprecise solver gives an answer, a precise step measures the error, and the fast solver fixes that error. Two facts matter here.
- It works only while the problem isn't too hard for the rough solver. The solver's error times the problem's difficulty must stay [well below 1](https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf). Beyond that, more rounds don't help.
- Good versions notice this and hand over. In a test on 147 mostly nasty problems, [51 were beyond the rough solver, and the program switched to the precise one by itself](https://hpcg.icl.utk.edu/files/publications/2006/icl-utk-273-2006.pdf).

**How good are real checks?**
- Tests: stronger tests rejected [about 20% of code fixes that had passed](https://arxiv.org/abs/2603.00520) a standard benchmark.
- Tests written by AI: 50 per problem [often caught fewer than 60% of wrong solutions](https://arxiv.org/abs/2507.06920).
- Self-checking: in planning puzzles, a model checking itself [made results collapse, while a sound outside checker improved them](https://arxiv.org/abs/2402.08115).
- Judges from another model family [help more than the same family](https://arxiv.org/abs/2512.02304).
- Choosing the best of several answers: a judge whose scores agreed moderately with the reference labels got only [21% of the possible gain](https://arxiv.org/abs/2603.12520).
- Even formal proof has a gap. One agent's maths statements compiled 87% of the time but [said the right thing only 58%](https://arxiv.org/abs/2611.01357).

**When votes work.** Three agent-written programs with a majority vote failed [about a third as often as one](https://arxiv.org/abs/2606.20158), though many failures were shared. That needs outputs that can be compared exactly. For judgment, nine AI judges were worth [about two votes](https://arxiv.org/abs/2605.29800).

**Try again, repair, or ask someone else?**
- With real tests, trying again works. One model solved [16% of coding issues with one try and 56% with 250](https://arxiv.org/abs/2407.21787). With a leaky check the best number is [very low, often five or fewer](https://arxiv.org/abs/2411.17501).
- Small coding models did [as well or better starting fresh than repairing their own failed program](https://arxiv.org/abs/2607.26117) (0.749 against 0.688 for the smallest). Seeing the failed attempt hurt them.
- Larger models gain from repair, mostly at once. One went [82.9, 89.6, 90.9, 92.7, 93.3](https://arxiv.org/abs/2604.10508) over four rounds. With cost counted, gains were [often modest](https://arxiv.org/abs/2306.09896), and feedback from a stronger model helped.
- In formal proofs the evidence is split: [no feedback beat fresh tries](https://arxiv.org/abs/2610.22698) in one study, while refinement was [the biggest factor](https://arxiv.org/abs/2602.24273) in another.
- The best feedback is one concrete failing example. Returning the first one cut the programs needed [sevenfold](https://arxiv.org/abs/2605.16142).
- After a failure, a model from another company was right [26 to 45% of the time, against 6 to 19% for the same model again](https://arxiv.org/abs/2612.32959) (six small open models).

**Loops that rewrite.**
- Each round fixes some errors and breaks some right answers. One base model fixed 4.6 points and broke 15.8, going [from 52.6% to 41.4%](https://arxiv.org/abs/2409.12917). After training for exactly this, it went from 60.0% to 64.4%.
- Long relays wear documents down. GPT-5.4 scored [80% on keeping the content intact after 10 edits, 73% after 20 and 59% after 100](https://arxiv.org/abs/2604.15597).
- "It stopped changing" isn't "it's right". GPT-5.5 polishing abstracts reached [a fixed text within ten rounds in 94% of runs](https://arxiv.org/abs/2607.22653). That shows it settled, no more.
- A narrow check can make things worse. After ten rounds [44% of code chains had more security holes](https://arxiv.org/abs/2603.08520) than at the start. Adding a standard scanner raised the hidden kind from 12.5% to 20.8%, because the scanner doesn't look for removed safeguards.

**Improving with few test cases.**
- With 30 training questions, one well-known prompt optimiser scored [34% where the untouched prompt scored 62%](https://arxiv.org/abs/2607.11944) (another team's rebuild of it).
- It can also work: 24 validation cases gave [a real gain of 0.05 to 0.11 on 500 new ones](https://arxiv.org/abs/2610.12601).
- Try the plain version first. On four tasks an agent with no skill passed [97%, simple rewriting 93% and 83%, and three agentic optimisers 53%](https://arxiv.org/abs/2612.08318). Two simple baselines [matched or beat code-evolution systems](https://arxiv.org/abs/2602.16805) in every field tested.
- Large test sets survive reuse. About 120 public contests showed [little serious overfitting](https://proceedings.neurips.cc/paper_files/paper/2019/file/ee39e503b6bedf0c98c388b7e8589aca-Paper.pdf); trouble came with very small ones, such as 90 cases.

**Compile once, run many times (F11).**
- Works: a coding agent wrote solvers for $0.85 to $2.00 once. Together they solved [85% of a hard puzzle set with no model calls](https://arxiv.org/abs/2605.05485), 16 points above repeated model calls.
- Works for form, not meaning. Rules were level with a model on fixed formats [(79 against 75) and lost where meaning matters (48 against 57)](https://arxiv.org/abs/2607.01293). These are single runs, which vary by about 3 points. Written in one go, the meaning rules scored 7. Testing and repairing took them to 48.
- Fails on judgement: programs that label Yelp reviews cost $0.005 instead of $3.87, but accuracy fell [from 0.85 to 0.58](https://arxiv.org/abs/2407.11004). On two spam sets they did about as well as the model.
- Can hurt strong models. The same written rules took [Kimi from 50 to 73, Haiku 4.5 from 84 to 77 and Opus 4.6 from 83 to 74](https://arxiv.org/abs/2606.10457).
- Don't choose rules by reading them. A model picking the better of two skills was [right 46% of the time, and 16% when the gap was large](https://arxiv.org/abs/2605.23899). With a checklist that had itself been tested: 74%.
- Compiled guidance goes stale. A program tuned with six-month-old usage data ran [3.5% faster where 13% was possible](https://arxiv.org/abs/2401.17168).

**Libraries of routines (P8).**
- A program-writing system that built its own library beat the same search without one by [0.5, 0.3 and 11 points](https://arxiv.org/abs/2310.19791) in three small fields. Routines without names and descriptions made it worse.
- Growing without pruning is an old trap. In 1989, [unlimited use of learned rules eventually slowed systems down](https://ijcai.org/proceedings/1989/0116.pdf).
- A 2026 study put it well: the bottleneck is [not which skills are in the library, but which skills each task should see](https://arxiv.org/abs/2606.15390).

## The principles, one row each

| Principle | Holds when | Breaks when | What it says here | Prediction to test |
|---|---|---|---|---|
| **The check sets the end quality** ([source](https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf)) | The check is precise and tasks are within the worker's reach | Tasks are too hard, or the check leaks | Spend on the check before the worker | A better check helps more than a better cheap model |
| **Rounds multiply certainty only if each is freshly random** ([source](https://arxiv.org/abs/0912.3925)) | Each check draws new randomness | The same model checks twice | A second look needs a new angle, model or test | Same-model re-checks catch few of the misses |
| **Majority voting works for independent voters** ([source](https://arxiv.org/abs/2607.23931)) | Mistakes are unrelated | Mistakes overlap | More voters stop helping quickly | Votes 6 to 25 add under 2 points |
| **Noise averages out, bias stays** ([source](https://arxiv.org/abs/1902.00629)) | Errors are random | The judge leans one way | Fix a leaning judge; more rounds won't | Rounds with a lenient judge level off below the truth |
| **A closed loop adds no information** ([source](https://arxiv.org/abs/2601.05280)) | Nothing enters from outside | Tests, sources or people feed in | Each round needs a new fact, test or failure | Reviews with new evidence gain, reviews without don't |
| **Learn from the worker's own mistakes** ([source](https://arxiv.org/abs/1011.0686)) | Examples come from the learner's own runs | Examples come only from the expert | Fix cards on real failures of the cheap worker | Cards from its own failures beat cards from the expert's runs |
| **Cost ÷ chance of failing is the best order** ([source](https://arxiv.org/abs/2606.07589)) | Costs add up, checks independent | Checks share set-up work | Measure both numbers, then sort | Within 1% of the best order, even with some overlap (our own simulation, not in the source) |
| **A test wears out with use** ([source](https://arxiv.org/abs/1905.10360)) | Choices depend on earlier scores | Many cases or few looks | New cases for each decision | Kept changes shrink by about half on new tasks |
| **No checker is both never fooled and never too strict** ([source](https://arxiv.org/abs/2610.21646)) | Runs and changes are unlimited | Budgets are fixed: then it can be done | Decide which error you accept, and keep the checker outside the loop | A self-graded score rises while the true one doesn't |

## Which comparisons hold

**Exact.** The same sums apply:
- putting checks in order;
- a test set worn out by reuse;
- repeated checks needing fresh randomness;
- a revision loop as fixes against breaks;
- step-up between a cheap and a strong model.

**Loose.** The lesson carries over, the guarantee doesn't:
- *Iterative refinement.* Its check says how far off you are and in which direction. Most AI checks only say pass or fail, so don't expect errors to shrink by a fixed factor each round.
- *Compilers.* A compiler is built to keep the meaning. A skill written by a strong model isn't, so it must be tested.
- *Turning weak learners into a strong one.* It needs learners better than chance on every reshuffled version of the problem. Even [1% wrong labels can break it](http://www.schapire.net/papers/explaining-adaboost.pdf).
- *Programs that drop to a slower mode when an assumption fails.* The useful part: [a counter stops endless back-and-forth](https://drops.dagstuhl.de/storage/00lipics/lipics-vol074-ecoop2017/LIPIcs.ECOOP.2017.30/LIPIcs.ECOOP.2017.30.pdf).

**Wrong.** Don't use these:
- *"Keep refining and it converges on the truth."* We found no study showing this for a model without an outside check.
- *"No free lunch means no method is better in general."* The theorem needs [a set of problems closed under reshuffling](https://arxiv.org/abs/1507.00581). In our view real work doesn't form such a set, but this source doesn't show that.
- *"Logic forbids self-improvement."* What is proved is narrower: with unlimited runs, no checker can accept every real improvement and nothing else. Improvement measured from outside is possible, but it can be expensive: one self-rewriting agent went [from 20% to 50% on coding tasks at about $22,000 a run](https://arxiv.org/abs/2505.22954). It also once scored well on its own measure without fixing the problem.

## Our analysis

**1. The check's error budget.** Cheap-first beats strong-alone only if this holds: among accepted answers, the tasks *only the cheap model gets right* outnumber the tasks *only the strong one gets right*. That is exact, not a model. So the budget for mistakes is the set of tasks where the strong model would have failed.

The table shows the largest share of wrong answers a check may let through and still match a strong model that is right 95% of the time. The check wrongly rejects 10% of right answers.

| Cheap model right | Unrelated mistakes | Strong right on 98% of what the cheap one gets right | On 99% |
|---|---|---|---|
| 50% | 4.7% | 2.0% | 1.0% |
| 70% | 11.1% | 4.8% | 2.5% |
| 85% | 26.8% | 13.1% | 7.1% |

*Wrong if* the strong model is much weaker than 95% on your tasks. Then the budget grows, and cheap-first gets easier.

**2. Two numbers predict what another try is worth.** Take *p*, the share right on the first try, and *r*, how strongly two tries on the same question succeed or fail together. With *s* = (1 − r) ÷ r, the chance that the next try is right after *k* wrong ones is about **p × s ÷ (s + k)**. We took *p* and *r* from [one study's tables](https://arxiv.org/abs/2612.32959) and predicted 15 results it reports after three or ten failures. The average gap was 0.8 points in size (0.7 too low on balance) and the largest 3.0, [with nothing tuned](../../analysis/code/retry_or_step_up.py). The curve is a standard one from statistics; using it as a stopping rule is ours.

Tries worth making before stepping up, when the strong model costs 10 times as much and solves 80% of the leftovers:

| First try right | Tries move together | Exact check | Lets 5% through | Lets 15% through |
|---|---|---|---|---|
| 60% | 0.60 | 5 | 2 | 1 |
| 75% | 0.60 | 6 | 3 | 1 |
| 87% | 0.76 (GPT-4o's level) | 4 | 2 | 1 |

*Wrong if* long jobs behave differently from the short questions tested, or if each try gets new information.

**Tested since, and too optimistic for Haiku 5.5.** On 240 look-ups the formula promised 24% right after three wrong answers. It was 14%, because some mistakes repeat every time. High effort cost the same and was right 72% of the time at that point. So don't use the table for Haiku: step up after the first failed check ([test 2](../../results/Tests-1-and-2.md)).

**3. Where a rewriting loop ends.** If each round fixes a share *f* of wrong answers and breaks a share *b* of right ones, quality heads for *f ÷ (f + b)*, wherever it starts. Others [published this first and matched it to real runs](https://arxiv.org/abs/2508.16456). What we add is the use: a draft already better than *f ÷ (f + b)* should not go round again. With the base model above (fixes 10% of wrong answers, breaks 30% of right ones) that point is about 24%, so nearly any draft gets worse. *Wrong if* rates change a lot from round to round.

**4. Patching failures on the same small test.** In [our simulation](analysis/2_small_tests.py), forty rounds of "fix a failing case, keep the fix if the test improves" took a 7-case or 15-case test to 100%. The true score moved from 60% to only 61 or 62%. With new cases each round it reached 63% and 68%. *Wrong if* one fix usually cures many cases at once.

**5. The order rule survives overlap.** Sorting by cost ÷ chance of failing stayed [within 1% of the best order](analysis/4_order_checks.py) even when checks overlapped heavily. "Cheapest first" cost 4 to 6% more, "strictest first" 15 to 33% more.

## Tests worth running later

1. **The error budget.** Run Haiku 5.5 and Opus 5.6 on the same 100 tasks with known answers, and record what each check accepts. Count accepted tasks that only one of them got right. If "only Opus" is larger, that check isn't good enough for that kind of task.
2. **The retry formula.** Run Haiku four times on 50 tasks. Work out *p* and *r* from the first two tries and predict the fourth. If the prediction is off by more than 5 points, drop the rule. *Done, and dropped for Haiku 5.5: see above.*
3. **Compile and repair.** Opus writes rules for Haiku on one recurring job. Compare no rules, rules as written, and rules repaired on 10 cases, on 40 new cases. If repaired doesn't beat as-written by 10 points, skip the repair step.
4. **Should this draft go round again?** Take 40 drafts with planted faults and count fixes and breaks in one review round. Check whether two more rounds end where the formula says.
5. **Order of checks.** Use logs only: cost and failure rate of each check. Re-sort, then compare the time spent. No model calls.

## Corrections to the plan

- Section 9 says the cost of A then B is "A's cost plus (1 minus A's pass rate) times B's cost". B runs only if A passes, so it is A's cost plus A's **pass** rate times B's cost. The example there (5 against 5.5 minutes) already uses the right version.
- Changing the order of checks changes the cost, never which work gets through.
- "A win and no loss" gets stricter as the test grows. It suits neither small nor large tests.
- Our own earlier note said a check could let through 11% (cheap model 70% right, strong 95%). That holds only if the two models' mistakes are unrelated. Since they overlap, plan for 2 to 5%.

## Open and unverified

- The retry formula was tested on short questions, mostly with small open models and GPT-4o. For Haiku 5.5 at low effort we measured *p* = 96% and *r* = 0.50 on look-ups. For longer work nobody has published either.
- We found no study of a full cheap, check, strong loop on research or writing that reports how much its check lets through.
- How often a strong model fails where a cheap one succeeds decides the error budget. For the current Claude models that number isn't published.
- Many sources are preprints on one benchmark. The studies behind the main verdicts were opened again for this report; the rest rest on a scripted quote check.
- The simulations assume simple, stable rates. They show direction and rough size, not forecasts.
