# How much of the harness-evolution gain is real

Sources read: arXiv 2610.22466 (Harness-Delta Attribution, HDA; Amazon and NYU) and 2607.12227 (Allen Institute, University of Washington). Figure values were read from HDA's Figure 4; medians are derived. IDs below are 02-read-gain-sources-NN.

## The shares (01, 02)
54% overfitting and 14% test-time scaling are means of per-setting shares, clipped to 0-100%, over 21 of 25 settings (search gain significant). The remainder (mean 32%, median 12%) is an upper bound. Shares have no intervals, and overfitting is an agent's judgment with human review. The mean is driven by ALFWorld and LiveMath. Over the other 8 settings it is 3% overfitting, 32% scaling, 66% remainder. So "half is overfitting" is not a general constant.

## Search gain against held-out gain (percentage points; CREATE in CU) (03)
| Setting | ALFWorld | LiveMath | CREATE | SWE-bench |
|---|---|---|---|---|
| Meta-Harness, small to large model | 100>93.3; 100>80.8; 60>56.7; 64>71.7; 38>-6.7 | 77.1>47.6; 40>4; 51.4>29.1; 28.6>-4; 20>-11.3 | Haiku 37.9>18.5; 35B 7.5>9.2 | 27.1>6; 33.3>14; 8.3>-2; 12.5>-6 |
| SkillOpt | 46.2>34.3 | 45.7>33.1 | 0.4 and -0.3, not significant | 10.4>16; 27B none accepted |
| AHE | none | 48.6>42.7 | 6.9>6.1 | none accepted |

Median surviving share: 62% (21 settings), 49% without ALFWorld, 22% on SWE-bench Meta-Harness plus SkillOpt (5). This is not the real share: LiveMath's shortcut also sits in the test set (04), and extra compute transfers too. Validation selection helped in 10 of 16 and hurt in 6 (05).

## Against plain sampling (06, 07, 10)
Terminal-Bench 2.1, 89 tasks, three frontier models, two runs, K=5.
- No tests: evolution 67.4, one direct sample 68.2, parallel 72.3.
- With tests: pass@1 69.7 against 82.0 parallel; pass@5 79.0 against 87.1 sequential. Evolution did not win on average. The baselines use each test task's own tests to choose, which a reusable harness cannot.
- Held-out: 63.2 against 63.2. With 34 tasks, gains under about 10 points would not show (our estimate).

The wins reported (ARC-AGI-3, EdgeBench) are per-task adaptation, scored on the same games, without a parallel baseline (08). The abstract's "80% over the search baseline" is against a memory-disabled harness variant in the tables (09).

## Which edits held (11, 12, 13)
A general parser-failure fix was counted as general; a patch-size rule fitted to search trajectories as overfitting. Terminal-Bench edits mostly memorised fixes. SkillOpt, the nearest thing to written procedures, kept 72-154% of its gain where it had one, but had none in 3 of 6 settings.

## For about 12 written procedures and 7 to 30 cases
Our reading:
- Neither paper tests this case. Search sets here were 35 to 120 items; 7 to 30 is smaller, so selection noise and memorising should be worse, not better.
- Do not run an unattended loop that is scored on the same cases it learns from.
- Retrying and picking the best is the stronger use of budget only if there is a real check to pick with. Without one, the gain from parallel sampling was small (4 points). Sampling costs on every future task, while an edited procedure is paid for once; with repeated tasks this can favour editing. Neither paper prices that.
- Reasonable practice: let the model propose an edit after a concrete failure, keep it only if it states a general rule (not a fact about one case), and check it on a few cases it was not written from. With under 10 such cases this catches large breakage only.
