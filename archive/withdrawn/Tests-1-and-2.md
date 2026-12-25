# Tests 1 and 2: withdrawn parts

## What to do now

1. **Looking something up in a given text:** Haiku 5.5 at high effort answers, a fresh Haiku call checks the answer, and Sonnet redoes what the check rejects. Worked out from the saved answers, all 40 look-ups come out right, for about half a cent each. Sonnet alone costs seven times as much, Opus fourteen times.
2. **Checking a finding when it is noted down:** Haiku at high effort, one finding per call, with its passage and this question:

   > Does the passage fully support the claim, with every number, direction, comparison and condition right, and nothing stated more broadly than the passage allows? Answer with one word: yes or no.

   It caught all 40 faulty claims and wrongly rejected 9% of the right ones. Let Opus decide those. 100 checks cost about 3 cents.
3. **Checking a finished report:** neither Haiku nor Opus is good enough to approve one alone. Each missed about 1 faulty line in 10 and objected to many good ones. Use their objections as a list of lines to look at again.
4. **When Haiku gets something wrong:** don't ask it again. A second try was right 48% of the time, high effort 82%, at the same price. So use high effort from the start, then a stronger model.
5. **Checklists for checking claims:** drop them. One plain question did better at a seventh of the cost.
6. **Comparing two ways of working:** use 15 to 30 different cases. With 8 cases run once, two identical set-ups looked at least 10 points apart about half the time. If runs are limited, more cases beat more repeats.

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

The [design](../../evidence/tests/README.md) was written before the runs. Questions, answers and scripts are in [tests](../../evidence/tests).
