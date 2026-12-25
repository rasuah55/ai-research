# Test plan, written before the runs

**Material:** MedCalc-Bench Verified (public, CC BY-SA 4.0, not written by us): 55 medical calculations over published patient notes, each with a checked answer and an accepted range. One item per calculation, drawn from the test part with a fixed seed. The benchmark's own `one_shot` part gives one worked example per calculation (another patient).

**Model:** Sonnet (`--model sonnet`), medium effort, no tools, no settings. One run per item and arm.

**Arms, same 55 items:**
- `none`: the note and the question.
- `generic`: plus a checklist of careful habits that fits every calculation.
- `fit`: plus the worked example of the same calculation, introduced as "may or may not fit".
- `misfit`: the same words, but the example of a neighbouring calculation of the same category.
- `late_fit`: the `none` conversation goes on, and the fitting example comes after the first answer.
- `late_check`: the same, but with only a request to go over it again.

**What counts as what** (exact McNemar test on the pairs):
- An arm helps or harms if it differs from `none` by at least 10 points with p < 0.05. Less is "not shown", not "no effect".
- Late is as good as early if `late_fit` is within 5 points of `fit`; clearly worse if 10 or more below.
- `late_fit` must also beat `late_check`, or the second look did it and not the knowledge.
- Expected if knowledge only helps where the model lacks something: `fit` > `none`, and `generic` about `none`.

**Can't show:** open-ended judgment, long work, finding the entry, other models, small effects.
