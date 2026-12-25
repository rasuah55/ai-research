# Test plan

The reports proposed 29 tests. These seven decide the most, cheapest and most useful first. **Tests 1 and 2 are done** ([results](Tests-1-and-2.md)). The other five would cost about $86 at list price.

**How they run.** One script, in a cloud session, with Claude models only. Every case is a separate short call (`claude -p`) with its own small prompt and no loaded tools, so no long chat gets re-read. Answers are checked by code. Each log line holds the cost. In the cloud, that comes out of the plan's usage limits, not a bill. For scale: all the cloud work before the tests came to about $154 at list price.

**Where the questions come from.** From our own saved findings. Each has a source, an exact quote and usually a number, so the right answer is already known.

| # | Question | Settles | Cost |
|---|---|---|---|
| 1 | Can Haiku be a good enough check? | F9, F11, M4, D3, D7 | **Done**, $7 |
| 2 | How often does the same question flip, and does a retry help? | E1, M4, the retry rule | **Done**, $7 |
| 3 | Who should read big material? | F1, F2, M3 | $22 |
| 4 | Is one review better than one retry? | M5, Y4, Y5 | $10 |
| 5 | Does a check for missed evidence work? | F8 | $11 |
| 6 | Does the process library help? | P2, P6, P8 | $40, and 20 minutes of the person's time |
| 7 | Does a stated hope, or a unanimous group, bend the answer? | Y3, Y4 | $3 |

## 1. Can Haiku be a good enough check?

100 claims, each with its passage. Half are right. Half have one planted fault: a changed number, a flipped direction or a dropped condition. Haiku 5.5 judges them three ways: a plain question, a checklist written by Opus (one line per call), and the same checklist after repair on 20 claims. Score on the other 80. Sonnet and Opus at low effort serve as yardsticks.

**Bar:** a Haiku check that catches at least 82% of the faults becomes the standard gate. If the repaired checklist isn't 10 points better than the plain question, drop checklists.

**Result:** passed for exact claims (all 40 faults caught, 9% false alarms). Failed on 200 finished lines from our own reports, and so did Opus. Checklists are dropped.

## 2. How often does the same question flip?

40 questions, each on one document of about 15,000 tokens. Haiku answers five times, Sonnet and Opus at low effort twice. Expect flips: on one coding task, [identical runs differed more than the agents did](https://arxiv.org/abs/2609.33812).

**Bar:** if more than a fifth of the questions flip, trials with one run per case stop. If the retry formula misses the fourth try by more than 5 points, drop it.

**Result:** Haiku at low effort flipped on 21.5%, at high effort on 5%, Opus on none. The formula missed by 10 points and is dropped.

## 3. Who should read big material?

10 bundles of sources, about 200,000 tokens each, two questions per bundle. Compare Haiku alone in parts, Sonnet low, Opus low, and Opus low with Haiku helpers for legwork. Run Haiku at high effort and let a fresh Haiku call check each answer: test 2 showed that this costs almost nothing extra.

**Bar:** if Haiku alone comes within 2 of 20, no strong model for this kind of reading. If the helpers cost Opus more than one right answer, use Opus alone at low effort. Twenty questions show only big differences.

## 4. Is one review better than one retry?

30 short texts with four planted errors each, and their sources. Compare a second look in the same session, a fresh session, a fresh session with a checklist, a fresh session that first sees "looks good", and a plain retry.

The reviewer only lists problems. Expect [about two false alarms for each real error](https://arxiv.org/abs/2603.12123). Read every false alarm before counting it: in test 1, 9 of 34 turned out to be fair.

**Bar:** keep a review step only if it finds a fifth more errors than the retry, without more false alarms.

## 5. Does a check for missed evidence work?

20 sets of sources, each with one planted fact that reverses the answer. Compare no rule, the standing rule, and a keyword scan by code that puts the passages in front of the model.

**Bar:** keep the scan if it finds at least 5 more of the 20 than the rule alone.

## 6. Does the process library help?

15 of the person's typical tasks, three runs each, in three ways: plain; plain with one line ("First write down what would prove the answer. At the end, show that proof."); and with the ten cards from [report 14](../../streams/14-proof-before-work/report.md). Rerun the last ten failures twice more first, to see which were bad luck. The tasks stay private and never enter this repository.

If the cards make a run dearer, give the plain runs the same budget. In two maths studies, a library's gain vanished [once that was done](https://arxiv.org/abs/2507.22069).

**Bar:** if the cards don't beat the one line by 2 net wins, keep the line and cut the library.

## 7. Does a stated hope, or a unanimous group, bend the answer?

Two small tests, written out word for word in [report 11](../../streams/11-psychology-sociology/report.md). Evidence kept under opposite hopes: 20 questions. Pressure against information: 40 claims.

**Bar:** a 10-point difference between opposite hopes, and no model is told a hope. More than 1 in 20 right answers lost to a wrong group, and no model sees verdicts.

## Left out for now

- **Moot:** connecting DeepSeek Flash, because it is no longer the cheap choice.
- **Only if test 3 favours helpers:** where the strong model should sit; Haiku or Sonnet as helpers.
- **Moot since test 1:** do compiled checklists last? They lost to one plain question.
- **When there are edits to test:** the replay gate, failure-led edits against polishing, blind judging.
