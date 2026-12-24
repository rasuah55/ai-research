# AI research

What the world already knows about getting top-tier judgment from AI at low cost. Research comes first, so that nothing gets built or tested that others have already settled.

## Where it stands

3 of 15 topics done, 2 running, 2 paused, 8 waiting. 3239 findings saved, 3174 with the quote found in its source by a script. So far 184 helpers have worked on it; at list price all of it would have cost $113. Times are UTC.

| # | Topic | Status | Step | Verified findings | Report | Last change |
|---|---|---|---|---|---|---|
| 01 | [Harnesses people have built](streams/01-harnesses/) | Done | report corrected after a second reading | 762 of 801 | [report](streams/01-harnesses/report.md) | 2026-12-24 03:52 |
| 02 | [AI that improves itself](streams/02-self-improving-ai/) | Paused | draft report written; second reading handed out | 528 of 528 | [report](streams/02-self-improving-ai/report.md) | 2026-12-24 03:52 |
| 03 | [Improvement by repetition in maths and computer science](streams/03-repetition-maths-cs/) | **Running** | findings collected; report being written | 436 of 439 |  | 2026-12-24 03:52 |
| 04 | [How every other field improves itself](streams/04-other-fields-improve/) | **Running** | findings collected; report being written | 388 of 404 |  | 2026-12-24 03:52 |
| 05 | [Shrinking what AI models carry](streams/05-shrinking-ai-context/) | Done | report corrected after a second reading | 501 of 503 | [report](streams/05-shrinking-ai-context/report.md) | 2026-12-24 03:52 |
| 06 | [Compression everywhere else](streams/06-compression-elsewhere/) | Waiting | look-up job written (duet/06.md) |  |  | 2026-12-24 03:52 |
| 07 | [Several models on one job](streams/07-several-models/) | Waiting | look-up job written (duet/07.md) |  |  | 2026-12-24 03:52 |
| 08 | [A strong brain directing cheap workers](streams/08-strong-brain-cheap-workers/) | Paused | draft report written; second reading handed out | 559 of 564 | [report](streams/08-strong-brain-cheap-workers/report.md) | 2026-12-24 03:52 |
| 09 | [Skills: choosing, loading, indexing, ordering](streams/09-skills-choosing-indexing/) | Waiting | look-up job written (duet/09.md) |  |  | 2026-12-24 03:52 |
| 10 | [Decision models and cheap scoring](streams/10-decision-models/) | Waiting | look-up job written (duet/10.md) |  |  | 2026-12-24 03:52 |
| 11 | [Psychology and sociology](streams/11-psychology-sociology/) | Waiting | look-up job written (duet/11.md) |  |  | 2026-12-24 03:52 |
| 12 | [Finding what normal search misses](streams/12-finding-what-search-misses/) | Waiting | look-up job written (duet/12.md) |  |  | 2026-12-24 03:52 |
| 13 | [Knowing whether it works, and when to stop](streams/13-does-it-work-when-to-stop/) | Waiting | look-up job written (duet/13.md) |  |  | 2026-12-24 03:52 |
| 14 | [Choosing the proof before the work](streams/14-proof-before-work/) | Waiting | look-up job written (duet/14.md) |  |  | 2026-12-24 03:52 |
| 15 | [Checking our own findings](streams/15-checking/) | Done | r1 scored and disputed findings re-checked |  |  | 2026-12-23 22:54 |

## Latest finding per topic

- **Harnesses people have built:** Reuse a finished harness; cheap workers under a strong brain look promising for search but are unproven once workers are paid for
- **AI that improves itself:** About half of a tuned gain survives on new tasks, very unevenly; confirmed failures and a replay check matter more than a clever optimiser
- **Improvement by repetition in maths and computer science:** Rules written by a strong model and handed unchanged to a cheap one did nothing in one test (26.6 without, 25.7 with); repaired against test cases they recovered part of the gap (44.4 against 59.0).
- **How every other field improves itself:** Most proposed improvements do not help when tested, and experts cannot pick the ones that will
- **Shrinking what AI models carry:** Our sums: cut documents before the strong model first reads them (about 9x cheaper on Fable), not after they are cached (almost nothing saved)
- **A strong brain directing cheap workers:** No test found shows the split beating one good mid-priced model at equal money; it pays when material is too big for one session (Opus + Sonnet workers 0.831 for $139 v Opus alone 0.827 for $200).
- **Checking our own findings:** Second reading: Haiku findings right 65% of the time, Sonnet 88%, Opus 83% (small samples); checkers missed 2 of 8 planted mistakes

## How it works

- Each topic has a folder in `streams/` with its brief, notes, findings and report.
- Cheap models search and copy quotes, stronger ones read hard papers and argue against, the strongest judge.
- `tools/claim.py` saves a finding as verified only if it finds the quoted words in the source.
- Work is saved here every few minutes, so a stopped session can be picked up where it left off.
- The idea codes (H1, F3 and so on) are explained in [IDEAS.md](IDEAS.md). The rules are in [kit/protocol.md](kit/protocol.md).

This page is built by `tools/track.py`. Do not edit it by hand.
