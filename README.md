# AI research

Building a way of working with AI that gets the best judgment for the least cost, on whatever it is given, and corrects itself.

## Now

**Next**

- Step 6, try it: S43, S44, S45, S46 still working.

**For the person**

- Nothing.

**Round 2.** The earlier ones are in [run/rounds](run/rounds).

**Sessions used:** 14 of 20 for building, 4 of 14 for the trial.

**The result so far:** [the way of working](run/board/whole.md). Checked, but not yet tried on real tasks.

## Map

Green is done, orange is being worked on, grey is still to come.

```mermaid
flowchart TD
  sA1["A1. Withdraw the wrong verdicts"]:::done
  sA2["A2. Check that blind is blind"]:::done
  sA3["A3. Prepare what each session gets"]:::done
  sA4["A4. Make sure the run can start and restart"]:::done
  sA5["A5. Pick real tasks"]:::done
  s1["1. Two whole drafts"]:::done
  s2["2. Compare"]:::done
  s3["3. Teams work on the gaps"]:::done
  s4["4. Put it together"]:::done
  s5["5. Check the whole"]:::done
  s6["6. Try it"]:::now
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
| A1. Withdraw the wrong verdicts | Coordinator | No page in the repo still judges a narrower version of an idea, and a fresh look-up finds none left. The findings themselves stay | Done: 21 pages of verdicts moved to withdrawn/, summaries reworded to what was found. Two fresh readers went through all reports; lines that judged the old plan were reworded, advice that follows from a study stays |
| A2. Check that blind is blind | One test session | A separate session lists everything it received, and nothing of ours is in it beyond what we sent | Done: A separate session received nothing about this project. It could look things up with its tools, so it is told not to and its log is checked |
| A3. Prepare what each session gets | Coordinator | Two sets are saved in run/packets: one with only the intent and the problems, one that adds the findings and the ideas without saying whose they are | Done: Both sets are in run/packets. The blind one names no finding, idea or repository; the other says nothing about whose ideas they are |
| A4. Make sure the run can start and restart | Coordinator | A coordinator working from this repo has started a session and received its answer, and a scheduled check has woken it once. The repo's settings block both today | Done: The coordinator started S2 and read its answer, and a scheduled wake-up reached it on 23 December. Still open: this repo's settings would block a replacement coordinator, so restarts go to the same session |
| A5. Pick real tasks | The person | The person has at least one that is long enough to drift, or has left the choice to a session that hasn't seen the way of working. Nobody who builds learns what it is before step 6 | Done: The person gave a real one. It stays out of this repository, and nobody who builds sees it |
| 1. Two whole drafts | Two sessions, apart | Both drafts are in, one from scratch and one that builds on the last version. Each covers the whole and accounts for every idea | Done: Both drafts are saved in run/work/S30 and S31, each with its connections, its design, running code and an answer for all 175 ideas |
| 2. Compare | Analyst, then gatekeeper | The better draft is picked, up to three gaps are named, and the gatekeeper has checked both | Done: The merged version is picked and checked. The gatekeeper sent it back once; all eight repairs are in, and the coordinator ran its 48 tests and the ten awkward cases again |
| 3. Teams work on the gaps | Up to three teams | Every gap has its answers on the board | Done: Each of the three questions has two answers made apart, both with a small test on real models |
| 4. Put it together | Analyst | The answers are compared and attacked, conflicts are marked, and the whole is updated | Done: Three answer cards, the conflicts, a new version of the whole with its code and tests, and every idea brought up to date, all in run/work/S41 |
| 5. Check the whole | Gatekeeper | The whole is checked against the intent, the key sources are opened, and every gap is settled or parked | Done: The gatekeeper's four corrections and two later ones are made; 65 of 65 checks and all eight awkward cases pass; G5 and G6 settled, G4 parked |
| 6. Try it | Up to twelve trial runs, the gatekeeper, the person | The gatekeeper has judged the results without knowing which is which, the person has seen them side by side, and what each cost is known | **Working** |

## Gaps

| Gap | Question | Status | Answer |
|---|---|---|---|
| G4 | By what signs, if any, can it be recognised that a result falls short of what the person was after, claims more than was found, or takes more work than changes it? Who or what can recognise it, when, and what should follow? | Parked | No single sign is enough. Read the person's next message, hold the claims against the record when they object or when much was spent, and say what was seen, read or assumed. |
| G5 | Does knowledge prepared beforehand change the results of a capable model, and if so, when, in what form and amount, and at what moment? | Settled | Start with none except the person's own words and world. Add only after a repeated failure and a repeated test, look up what changes, and drop what the bare model no longer needs. |
| G6 | How should work be divided over models, effort levels, sessions and subscriptions, so that the result is best for what is spent? Not dividing counts as an answer. | Settled | Don't divide by default. Exceptions: long reading, many separate pieces, and a clean start after repeated failure. |

Parked means the simplest answer is used for now. It isn't settled.

## Sessions

| Session | Step | Job | Model | Status |
|---|---|---|---|---|
| S1 | A1 | coordinator | Opus | Running |
| S30 | 1 | fresh draft | Opus | In |
| S31 | 1 | building draft | Opus | In |
| S32 | 2 | analyst | Opus | In |
| S33 | 2 | gatekeeper | Opus | In |
| S34 | 2 | analyst | Opus | In |
| S35 | 3 | blind team G4 | Opus | In |
| S36 | 3 | ideas team G4 | Opus | In |
| S37 | 3 | blind team G5 | Opus | In |
| S38 | 3 | ideas team G5 | Opus | In |
| S39 | 3 | blind team G6 | Opus | In |
| S40 | 3 | ideas team G6 | Opus | In |
| S41 | 4 | analyst | Opus | In |
| S42 | 5 | gatekeeper | Opus | In |
| S43 | 6 | trial | Opus | Running |
| S44 | 6 | trial | Opus | Running |
| S45 | 6 | trial | Opus | Running |
| S46 | 6 | trial | Opus | Running |

## What keeps it on course

- Everything is measured against [the intent](run/intent.md). If its text changes, the tracker stops until the person confirms it.
- A step starts only when the ones before it are done, and it is done only when the tracker says what shows it.
- At most 3 gaps, 2 passes, 34 sessions, one restart without new work, and one change after the trial. The script refuses anything beyond that.
- The plan itself can change, but only between steps, and only with a note of what was learned.
- The script can't tell whether work is good. The gatekeeper judges that.
- It sees only sessions that were logged. The coordinator logs each one before starting it.

## Latest changes

- 2026-12-25 06:16 UTC: S46 opened: trial, opus
- 2026-12-25 06:16 UTC: S45 opened: trial, opus
- 2026-12-25 06:16 UTC: S44 opened: trial, opus
- 2026-12-25 06:16 UTC: S43 opened: trial, opus
- 2026-12-25 06:16 UTC: Step 6 started: Try it
- 2026-12-25 06:14 UTC: Step 5 done: The gatekeeper's four corrections and two later ones are made; 65 of 65 checks and all eight awkward cases pass; G5 and G6 settled, G4 parked
- 2026-12-25 06:14 UTC: G4 parked
- 2026-12-25 06:14 UTC: G6 settled

## The research so far

<details>
<summary>Topics, findings and reports</summary>

15 of 16 topics done, 0 running, 1 paused, 0 waiting. 3796 findings saved, 3621 with the quote found in its source by a script. So far 202 helpers have worked on it. At list price the cloud work would have cost $243; the look-ups done in Claude Duet and the test runs ($14) are not in that. Times are UTC.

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

### Tests

- [Tests 1 and 2](results/Tests-1-and-2.md)

### Own analysis

- [Our own sums](analysis/Our-own-sums.md)

### How it works

- Each topic has a folder in `streams/` with its brief, notes, findings and report.
- Cheap models search and copy quotes, stronger ones read hard papers and argue against, the strongest judge.
- `tools/claim.py` saves a finding as verified only if it finds the quoted words in the source.
- Work is saved here every few minutes, so a stopped session can be picked up where it left off.
- The rules for a research topic are in [kit/protocol.md](kit/protocol.md).
- Earlier recommendations judged a narrower aim. They are kept in [withdrawn](withdrawn/README.md), as a record only.

</details>

This page is built by `tools/track.py` and `tools/plan.py`. Do not edit it by hand.
