# Tests 1 and 2: what Haiku can be trusted with

*24 December 2026. 10,505 short calls, $14.11 at list price. That came out of the plan's limits, so nothing was billed. It is 11 cents over the agreed stop, because the last calls were already running.*

## What to do now

1. **Looking something up in a given text:** Haiku 5.5 at high effort answers, a fresh Haiku call checks the answer, and Sonnet redoes what the check rejects. Worked out from the saved answers, all 40 look-ups come out right, for about half a cent each. Sonnet alone costs seven times as much, Opus fourteen times.
2. **Checking a finding when it is noted down:** Haiku at high effort, one finding per call, with its passage and this question:

   > Does the passage fully support the claim, with every number, direction, comparison and condition right, and nothing stated more broadly than the passage allows? Answer with one word: yes or no.

   It caught all 40 faulty claims and wrongly rejected 9% of the right ones. Let Opus decide those. 100 checks cost about 3 cents.
3. **Checking a finished report:** neither Haiku nor Opus is good enough to approve one alone. Each missed about 1 faulty line in 10 and objected to many good ones. Use their objections as a list of lines to look at again.
4. **When Haiku gets something wrong:** don't ask it again. A second try was right 48% of the time, high effort 82%, at the same price. So use high effort from the start, then a stronger model.
5. **Checklists for checking claims:** drop them. One plain question did better at a seventh of the cost.
6. **Comparing two ways of working:** use 15 to 30 different cases. With 8 cases run once, two identical set-ups looked at least 10 points apart about half the time. If runs are limited, more cases beat more repeats.

## Test 1: can Haiku be a good enough check?

The mark, fixed beforehand: catch at least 82% of the faulty ones, reject at most 30% of the right ones.

**Passed for exact claims.** 80 claims, each with its passage. 40 are faulty, 16 of them with real mistakes from our own reports.

| Check | Faulty caught | Right ones rejected | Cost per check |
|---|---|---|---|
| **Haiku, high effort** | 100% | 9% | $0.0003 |
| Haiku, low effort | 100% | 12.5% | $0.0003 |
| Haiku, high effort, 15,000 tokens of the source instead of the passage | 100% | 12.5% | $0.002 |
| Haiku with checklists written and repaired by Opus | 100% | 54% | $0.002 |
| Sonnet, low effort | 100% | 5% | $0.004 |
| Opus, low effort | 100% | 0% | $0.007 |

**Failed for finished report lines.** 200 lines from our own reports, as they stood before the second reading. 67 were faulty, most of them by saying slightly too much.

| Check | Faulty caught | Right ones rejected | Cost per line |
|---|---|---|---|
| Haiku, high effort, 15,000 tokens of the source | 91% | 63% | $0.002 |
| Opus, low effort, only the passages (55 of the right lines) | 90% | 40% | $0.013 |
| Haiku first, Opus decides what it rejects | 85% | 32% | about $0.011 |

- **Why the difference?** Probably the wording. Our reports simplify, and both models count small simplifications as faults. How many statements a line held made no difference.
- **Some objections were fair.** We read 34 lines that were rejected although the second reading had passed them. Nine needed a more exact wording, and one of those had left out the result that decides the matter. All nine are fixed. So the true share of false alarms is somewhat lower than the table says.

## Test 2: how often does the same question flip?

40 questions, each with one exact number as its answer and about 15,000 tokens of a paper to find it in.

| | Right | Questions that flip within five runs | Cost per answer |
|---|---|---|---|
| Haiku, low effort | 88.5% | 21.5% | $0.002 |
| Haiku, high effort | 96.5% | 5% | $0.002 |
| Sonnet, low effort | 99.5% | 2.5% | $0.036 |
| Opus, low effort | 100% | 0% | $0.072 |
| **Haiku high, checked by Haiku, rejects to Sonnet** | 100% | not measured | $0.005 |

- **The mark was a fifth, and Haiku at low effort landed right on it:** 21.5%, or 17.5% if only the first five runs count. Its score moved between 82% and 95% from run to run.
- **The retry formula failed and is dropped.** After three wrong answers it promised 24% right on the next try. It was 14%, measured on 12 questions.
- **A fresh Haiku call catches most of Haiku's own slips:** 97% of 32 different wrong answers, while rejecting 1% of the right ones.
- **Some mistakes repeat every time.** On one question Haiku at low effort gave the same wrong number in all ten runs. Asking three times and taking the majority would not have helped.

## What this doesn't show

- It covers look-ups and claims about a given text, nothing about open research, writing, code or planning.
- 40 right out of 40 can still mean up to 7 errors in 100.
- Every faulty report line had already been found by a reader. Unnoticed faults may be harder to catch.
- For the report lines, a script that knew where the evidence was cut out the passages for Opus. Six came out empty or incomplete. Without those lines the last row is 84% and 29%, just inside the mark. We don't count that as a pass.
- The sources are mostly AI papers in English.

## What changed in the verdicts

| Idea | Now |
|---|---|
| F9 Checks in plain code | Code first. Then Haiku for what code can't see: does the passage say that? |
| M4 Step up when a check fails | Shown to work for look-ups. |
| D3 Checklist grading | Dropped for checking claims. |
| D7 Decision models or older tools | Without labels: Haiku with one plain question. No decision model needed. |
| F11 Strong model as compiler | As before, but not for writing claim checks. |
| E1 Comparing with few cases | As before: 15 to 30 cases, three runs each. If runs are limited, more cases first. |
| Retry rule | Step up after the first failed check. |

The [design](../tests/README.md) was written before the runs. Questions, answers and scripts are in [tests](../tests).
