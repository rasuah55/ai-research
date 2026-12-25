# Tests 1 and 2: what Haiku can be trusted with

*24 December 2026. 10,505 short calls, $14.11 at list price. That came out of the plan's limits, so nothing was billed. It is 11 cents over the agreed stop, because the last calls were already running.*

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

The [design](../tests/README.md) was written before the runs. Questions, answers and scripts are in [tests](../tests). What this page used to recommend has been [withdrawn](../../archive/withdrawn/Tests-1-and-2.md).
