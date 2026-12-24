# Knowing whether it works, and when to stop

## In short

- **Seven cases can't show which of two ways is better.** In our sums, a strict test on 7 cases with one run each never found even a 30-point gain. With 30 cases run three times each, it found a 20-point gain 70% of the time.
- **Run each case three times.** It raises the odds a lot without finding new cases, and it shows which cases flip. On one benchmark, about a third of tasks [passed on some runs and failed on others](https://arxiv.org/abs/2609.08832).
- **Let code or a person decide pass or fail.** An older AI judge passed failed work in [40% of all episodes](https://arxiv.org/abs/2611.14581). A stronger one, once given the rules, failed 40 of 55 correct ones.
- **Find where a run broke by replaying it, not by reading it.** The best of six models named the first mistake in only [27 to 32% of long runs](https://arxiv.org/abs/2609.17930). With the same checking model, replaying from a suspected step with a fix [did better on all four tests](https://arxiv.org/abs/2606.09071) of another study. On one of the four, a stronger model that only read the runs beat it, 60% to 34%.
- **Put the stopping rule in code.** Agents called useless results useless almost every time, yet most [rarely stopped](https://arxiv.org/abs/2610.06191). A rule in the prompt was followed only in part. A forced stop worked better.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **E1** Comparing with few cases | For large gains only | `change` | Use 15 to 30 cases, three runs each, paired. If runs are limited, new cases beat repeats ([tested](../../results/Tests-1-and-2.md)). With 7, look only for what is broken. |
| **E2** When to stop | Yes, if enforced | `change` | List what the answer needs before searching. Stop when each item has a source, or after five useless results in a row. |
| **E3** Tracing a failure | Not by reading | `change` | Change one suspected step, replay, and see whether the result turns around. |

## How much a result can move by itself

- Six coding setups ran the same benchmark ten times each. A single run's score moved by [2.2 to 6.0 points](https://arxiv.org/abs/2602.07150) depending only on which run was looked at.
- On nine public agent rankings, only [3 of 278 neighbouring pairs](https://poissonlabs.ai/research/can-leaderboards-tell-neighbors-apart/) could be told apart. That is a company blog.
- More computing power alone moved one score by [6 points](https://anthropic.com/engineering/infrastructure-noise).
- Comparing three runs against three put the weaker setup ahead [28 to 44% of the time](https://arxiv.org/abs/2609.33812), on one task.
- One study points the other way: most tasks were [solved in all five runs or in none](https://arxiv.org/abs/2603.25764). Its own charts still show mixed tasks.

## What few cases can show

Our own sums, from `analysis/few_cases.py`. They assume a starting pass rate of 60% and are models, not measurements. "Strict" means a result chance would give at most 5% of the time.

| Cases | Runs each | Strict test finds a 20-point gain | Strict test finds a 30-point gain | A change that does nothing still shows 2 net wins |
|---|---|---|---|---|
| 7 | 1 | 0% | 0% | 14% |
| 7 | 3 | 2% | 5% | 20% |
| 15 | 1 | 5% | 10% | 23% |
| 15 | 3 | 31% | 58% | 29% |
| 30 | 1 | 23% | 48% | 30% |
| 30 | 3 | 70% | 95% | 35% |

- **A strict result needs at least 6 cases won and none lost**, or 8 won and 1 lost.
- **Trying several versions fools you quickly.** With 7 cases, the best of five useless versions shows 2 net wins 53% of the time.
- **Graded scores help.** With 15 cases they find a gain of 0.8 times the usual case-to-case spread.

## What the trial results in the plan show

- **6 of 7 with the process library against 5 of 7 without:** one case apart. With no view beforehand, that makes the library better with a chance of about 72%. It isn't evidence to act on.
- **7 of 7 for a cheap model:** its true rate is probably above about 65%. A score that perfect also means the test was too easy to rank anything.

## An evaluation one person can run in an afternoon

1. **Pick 15 cases from real work**, including at least five that failed before. Keep five more hidden.
2. **Write the pass rule for each case first.** Prefer something code can check.
3. **Run both ways on every case, three times each.**
4. **Compare case by case.** A case is won if it passes more often the new way.
5. **Decide:**
   - *Adopt* if it wins at least 6 more cases than it loses, passes the strict test above, and the hidden cases don't get worse.
   - *Drop* if it loses as many as it wins.
   - *Can't tell* in between. Then keep whichever is cheaper or simpler.
6. **Expect about half the measured gain** in real use.

**Example.** The new way wins 7 cases, loses 1 and ties 7. That is six net wins, but the strict test gives 7%, so the answer is "can't tell". Keep the simpler way, or add cases. With 8 wins and 1 loss it would pass.

**For a written card (P6):** test a repair on cases of the kind that failed (our own judgment). Retire a card when the model [does well without it](https://arxiv.org/abs/2610.32322). If it fails both with and without, repair the card.

## When an AI judge is good enough

- **Its mistakes can lean one way**, so plain statistics mislead. In a simulation, a judge that agreed closely with people still gave [37% false alarms](https://arxiv.org/abs/2609.35815) where 5% was the target.
- **Most judges favour their own failed work.** For GPT-5 that was [up to 20 times](https://proceedings.colm.cc/paper_files/paper/2026/file/c6e954799a0218f6d341ad5cbfb58999-Paper-Conference.pdf) more wrong approvals than for unrelated models.
- **Formatting sways them more than order or length.** Markdown was the [largest bias](https://arxiv.org/abs/2604.23178) across five judges.
- **Confident wording only breaks ties.** Between equally correct answers, a small judge chose the confident one [1,276 times out of 1,280](https://aclanthology.org/2026.acl-srw.33.pdf), but a confident wrong answer almost never beat a right one.
- **A judge can fail through its wiring.** In a live system, the pass or fail gate flagged [none of 100 rounds](https://arxiv.org/abs/2606.10315) in which people confirmed 23 defects.
- **Use:** label 30 cases yourself, hide which version is which, strip the formatting, and use a judge from another maker. If it disagrees with you often, don't use it.

## Finding where a run broke

- Accuracy falls with length: [94% on short runs, 50% on long ones](https://arxiv.org/abs/2607.09996), with planted errors.
- Often there is no single broken step. A second team found that [14 of 29 cases](https://arxiv.org/abs/2512.06749) had no clear one.
- Replay finds a step whose repair works. That is more useful than blame. On 62 failed runs in one simulated office, replacing one chosen action raised success [by 32 to 51 points](https://arxiv.org/abs/2610.41025), depending on which of 13 models chose it.
- For ordinary programs that fail the same way each time, automatic narrowing works very well: [896 lines to one in 57 tests](https://www.st.cs.uni-saarland.de/publications/files/zeller-tse-2002.pdf).

## When to stop searching

- **Agents search more than they need to.** On questions they got right, six models ran [about 70% more searches than needed](https://arxiv.org/abs/2601.05503).
- **They also stop too early on hard ones.** On one of three question sets, making a small agent go on until every needed claim was covered [doubled its accuracy](https://arxiv.org/abs/2608.02009), from 16% to 32%, on the questions it had left early. Over all questions the gain was 3 to 8 points.
- **Forcing an answer after five useless results in a row** took Haiku 4.5 [from 50% to 60%](https://arxiv.org/abs/2610.06191) in simulated failures.
- **A list of what "done" means matters.** Removing it from a company's research system [cut the share of questions answered in usable detail](https://arxiv.org/abs/2604.24978) from 82% to 74%, over 10 cases. Whether the answers were right wasn't scored.
- **A hand-over button helps.** Coding agents facing a fault they couldn't fix used up the whole budget in 34% of runs, and in [6.7% with one](https://arxiv.org/abs/2610.31895).
- **Screening papers:** of 15 stopping methods, only one [never stopped too early](https://pmc.ncbi.nlm.nih.gov/articles/PMC12825451/), at the price of much more reading.

**The rule:** before searching, write the three to seven things the decision needs. Stop when each has an opened source, when five results in a row add nothing, or when no possible answer would change the decision. The last part is our own judgment.

## Ready tools

| Tool | Price | Good for | Weak at |
|---|---|---|---|
| Claude's `plugin eval` | Plan allowance or API key | Runs each case [three times, with and without](https://code.claude.com/docs/en/plugins/plugin-evals) | No cost cap unless set |
| promptfoo | [Free, runs locally](https://raw.githubusercontent.com/promptfoo/promptfoo/main/README.md) | Two versions [side by side](https://www.promptfoo.dev/docs/usage/web-ui/) | Belongs to OpenAI now |
| Inspect | [Free](https://raw.githubusercontent.com/UKGovernmentBEIS/inspect_ai/main/LICENSE) | Larger, scripted tests | Seems to have no view for two runs |
| Braintrust | [Free plan, then $249 a month](https://www.braintrust.dev/pricing) | Shows which cases got worse | Hosted by a company |
| DeepEval | [Free](https://raw.githubusercontent.com/confident-ai/deepeval/main/README.md) | Ready-made measures | The automatic comparison is in its hosted service |

We found no mention of a significance test in any of the last four. None of the tools was tried. **Choice:** `plugin eval` for skills, a short script of our own for everything else.

## Open and unverified

- No study measured whether checks placed between steps help trace a failure.
- Our sums assume a 60% starting pass rate and moderate flipping: two runs of the same case correlate at 0.4. [Test 2](../../results/Tests-1-and-2.md) measured 0.5 for Haiku 5.5 on look-ups, so they fit. Stronger models flipped far less.
- A second reading judged 30 statements: 77% right, 17% overstated, 7% wrong. Every fault it found is fixed here.
