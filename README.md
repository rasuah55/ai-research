# AI research

Building a way of working with AI that gets the best judgment for the least cost, on whatever it is given, and corrects itself.

## Now

**Next**

- Start A1: withdraw the wrong verdicts.
- Start A2: check that blind is blind.
- Start A4: make sure the run can start and restart.

**For the person**

- Think of three real tasks, as different from each other as possible. Don't say what they are; say only when there are three. Needed before step 6.

**Sessions used:** 0 of 20 for building, 0 of 10 for the trial.

## Map

Green is done, orange is being worked on, grey is still to come.

```mermaid
flowchart TD
  sA1["A1. Withdraw the wrong verdicts"]:::todo
  sA2["A2. Check that blind is blind"]:::todo
  sA3["A3. Prepare what each session gets"]:::todo
  sA4["A4. Make sure the run can start and restart"]:::todo
  sA5["A5. Pick three real tasks"]:::todo
  s1["1. Two whole drafts"]:::todo
  s2["2. Compare"]:::todo
  s3["3. Teams work on the gaps"]:::todo
  s4["4. Put it together"]:::todo
  s5["5. Check the whole"]:::todo
  s6["6. Try it"]:::todo
  sA1 --> sA3
  sA2 --> s1
  sA3 --> s1
  sA4 --> s1
  s1 --> s2
  s2 --> s3
  s3 --> s4
  s4 --> s5
  s5 --> s6
  sA5 --> s6
  s5 -. "once more, only for gaps that need it" .-> s3
  classDef done fill:#2da44e,stroke:#1a7f37,color:#ffffff
  classDef now fill:#fb8f44,stroke:#bc4c00,color:#000000
  classDef todo fill:#eaeef2,stroke:#8c959f,color:#24292f
```

## Steps

| Step | Who | Done when | Status |
|---|---|---|---|
| A1. Withdraw the wrong verdicts | Coordinator | No page in the repo still judges a narrower version of an idea, and a fresh look-up finds none left. The findings themselves stay | Not started |
| A2. Check that blind is blind | One test session | A separate session lists everything it received, and nothing of ours is in it beyond what we sent | Not started |
| A3. Prepare what each session gets | Coordinator | Two sets are saved in run/packets: one with only the intent and the problems, one that adds the findings and the ideas without saying whose they are | Not started |
| A4. Make sure the run can start and restart | Coordinator | A coordinator working from this repo has started a session and received its answer, and a scheduled check has woken it once. The repo's settings block both today | Not started |
| A5. Pick three real tasks | The person | The person says they have three. Nobody else learns what they are before step 6 | Waiting for the person |
| 1. Two whole drafts | Two sessions, apart | Both drafts are in, each about one page and covering the whole | Not started |
| 2. Compare | Analyst, then gatekeeper | The better draft is picked, up to three gaps are named, and the gatekeeper has checked both | Not started |
| 3. Teams work on the gaps | Up to three teams | Every gap has its answers on the board | Not started |
| 4. Put it together | Analyst | The answers are compared and attacked, conflicts are marked, and the whole is updated | Not started |
| 5. Check the whole | Gatekeeper | The whole is checked against the intent, the key sources are opened, and every gap is settled or parked | Not started |
| 6. Try it | Nine trial sessions, the gatekeeper, the person | The person has said which results are what they meant, and has seen what each cost | Not started |

## What keeps it on course

- Everything is measured against [the intent](run/intent.md). If its text changes, the tracker stops until the person confirms it.
- A step starts only when the ones before it are done, and it is done only when the tracker says what shows it.
- At most 3 gaps, 2 passes, 30 sessions, one restart without new work, and one change after the trial. The script refuses anything beyond that.
- The plan itself can change, but only between steps, and only with a note of what was learned.
- The script can't tell whether work is good. The gatekeeper judges that.
- It sees only sessions that were logged. The coordinator logs each one before starting it.

## Latest changes

- 2026-12-24 19:19 UTC: Tracker set up from the agreed plan

## The research so far

**Don't build on the verdicts below yet.** Some judged a narrower version of the idea. Withdrawing them is the first step of the plan.

<details>
<summary>Topics, findings and reports</summary>

[What the research said](results/Start-here.md)

15 of 16 topics done, 0 running, 1 paused, 0 waiting. 3796 findings saved, 3621 with the quote found in its source by a script. So far 197 helpers have worked on it. At list price the cloud work would have cost $216; the look-ups done in Claude Duet and the test runs ($14) are not in that. Times are UTC.

| # | Topic | Status | Step | Verified findings | Report | Last change |
|---|---|---|---|---|---|---|
| 01 | [Harnesses people have built](streams/01-harnesses/) | Done | report corrected after a second reading | 763 of 802 | [report](streams/01-harnesses/report.md) | 2026-12-24 03:52 |
| 02 | [AI that improves itself](streams/02-self-improving-ai/) | Done | second reading done, faulty lines fixed | 533 of 533 | [report](streams/02-self-improving-ai/report.md) | 2026-12-24 05:53 |
| 03 | [Improvement by repetition in maths and computer science](streams/03-repetition-maths-cs/) | Done | second reading done, faulty lines fixed | 436 of 439 | [report](streams/03-repetition-maths-cs/report.md) | 2026-12-24 11:48 |
| 04 | [How every other field improves itself](streams/04-other-fields-improve/) | Done | second reading done, faulty lines fixed | 388 of 404 | [report](streams/04-other-fields-improve/report.md) | 2026-12-24 05:53 |
| 05 | [Shrinking what AI models carry](streams/05-shrinking-ai-context/) | Done | report corrected after a second reading | 503 of 505 | [report](streams/05-shrinking-ai-context/report.md) | 2026-12-24 03:52 |
| 06 | [Compression everywhere else](streams/06-compression-elsewhere/) | Done | second reading done, faulty lines fixed | 56 of 85 | [report](streams/06-compression-elsewhere/report.md) | 2026-12-24 10:36 |
| 07 | [Several models on one job](streams/07-several-models/) | Done | second reading done, faulty lines fixed | 50 of 52 | [report](streams/07-several-models/report.md) | 2026-12-24 07:13 |
| 08 | [A strong brain directing cheap workers](streams/08-strong-brain-cheap-workers/) | Done | second reading done, 7 lines fixed | 563 of 568 | [report](streams/08-strong-brain-cheap-workers/report.md) | 2026-12-24 04:59 |
| 09 | [Skills: choosing, loading, indexing, ordering](streams/09-skills-choosing-indexing/) | Done | second reading done, faulty lines fixed | 67 of 77 | [report](streams/09-skills-choosing-indexing/report.md) | 2026-12-24 10:36 |
| 10 | [Decision models and cheap scoring](streams/10-decision-models/) | Done | second reading done, faulty lines fixed | 55 of 70 | [report](streams/10-decision-models/report.md) | 2026-12-24 10:36 |
| 11 | [Psychology and sociology](streams/11-psychology-sociology/) | Done | second reading done, faulty lines fixed | 41 of 56 | [report](streams/11-psychology-sociology/report.md) | 2026-12-24 10:36 |
| 12 | [Finding what normal search misses](streams/12-finding-what-search-misses/) | Done | second reading done, faulty lines fixed | 63 of 79 | [report](streams/12-finding-what-search-misses/report.md) | 2026-12-24 10:36 |
| 13 | [Knowing whether it works, and when to stop](streams/13-does-it-work-when-to-stop/) | Done | second reading done, faulty lines fixed | 44 of 45 | [report](streams/13-does-it-work-when-to-stop/report.md) | 2026-12-24 10:36 |
| 14 | [Choosing the proof before the work](streams/14-proof-before-work/) | Done | second reading done, faulty lines fixed | 40 of 60 | [report](streams/14-proof-before-work/report.md) | 2026-12-24 10:36 |
| 15 | [Checking our own findings](streams/15-checking/) | Done | all 14 reports read a second time |  |  | 2026-12-24 11:48 |
| 16 | [Large, linked, indexed libraries](streams/16-large-linked-libraries/) | Paused | first findings saved; paused until the person has confirmed the goals | 19 of 21 |  | 2026-12-24 14:38 |

### Latest finding per topic

- **Harnesses people have built:** Reuse a finished harness; cheap workers under a strong brain look promising for search but are unproven once workers are paid for
- **AI that improves itself:** About half of a tuned gain survives on new tasks. Test a repair on 14 chosen cases, three times each; one contrasting case is too few.
- **Improvement by repetition in maths and computer science:** A loop gets as good as its outside check. When the check fails the work, step up: asking the same model again repeats the mistake about half the time.
- **How every other field improves itself:** Most ideas for improvement fail when tested, and experts can hardly pick the winners. A win on 8 cases run once is truly good 28 to 58% of the time.
- **Shrinking what AI models carry:** Our sums: cut documents before the strong model first reads them (about 9x cheaper on Fable), not after they are cached (almost nothing saved)
- **Compression everywhere else:** A rewrite can only lose, and the first one loses most. Keep the full record, add notes, and copy caveats word for word.
- **Several models on one job:** One better model beats several cheap ones; votes add little because models share mistakes
- **A strong brain directing cheap workers:** Hand down the legwork, not the job. As many coding tasks got solved for 38 to 57% of the cost; with Claude as the brain, expect about a third off.
- **Skills: choosing, loading, indexing, ordering:** The usual failure is loading no skill at all. Up to about 1,000 skills, a first step can read the whole list; beyond that, search first.
- **Decision models and cheap scoring:** Decision models work and cost almost nothing, but Haiku costs about as little. Useful for sorting public material, not needed yet.
- **Psychology and sociology:** Say what you must decide, not what you believe. Hide earlier verdicts from a reviewer. Personas, tips and threats don't raise accuracy.
- **Finding what normal search misses:** AI search mostly fails after finding things. Open the source, use it, and check that nothing was left out.
- **Knowing whether it works, and when to stop:** Seven cases can't show which way is better; use 15 to 30, three runs each
- **Choosing the proof before the work:** No study shows that AI work mostly fails at choosing the proof. Ten cards, not twelve, and test them against one plain sentence.
- **Checking our own findings:** All 14 reports read a second time: 542 lines, 80% right as first written, 16% overstated, 4% wrong, all fixed. The readers caught 43 of 44 planted mistakes. Test 1 later led to nine more corrections.
- **Large, linked, indexed libraries:** Jobs that need several pieces almost always fail if one is missing. So the index must find the whole set, and code should follow the links.

### Results across topics

- [Start here](results/Start-here.md)
- [Test plan](results/Test-plan.md)
- [Tests 1 and 2](results/Tests-1-and-2.md)

### Own analysis

- [Common advice checked](analysis/Common-advice-checked.md)
- [Our own sums](analysis/Our-own-sums.md)

### How it works

- Each topic has a folder in `streams/` with its brief, notes, findings and report.
- Cheap models search and copy quotes, stronger ones read hard papers and argue against, the strongest judge.
- `tools/claim.py` saves a finding as verified only if it finds the quoted words in the source.
- Work is saved here every few minutes, so a stopped session can be picked up where it left off.
- The idea codes (H1, F3 and so on) are explained in [IDEAS.md](IDEAS.md). The rules are in [kit/protocol.md](kit/protocol.md).

</details>

This page is built by `tools/track.py` and `tools/plan.py`. Do not edit it by hand.
