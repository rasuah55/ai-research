# Who does what

Six teams. Each conversation is a separate cloud session with its own helpers, so no team's reading fills up another team's memory.

| Team | Conversations | Makes |
|---|---|---|
| 1. Topics | 14, one per topic | a report and a list of findings with exact quotes |
| 2. Checkers | 1 | a second reading of every finding that a verdict rests on, and an error rate per model |
| 3. Opponent | 1 | the strongest case that each idea is pointless, written without seeing our verdicts |
| 4. Our own sums | the coordinating session | models and simulations, in code |
| 5. Synthesis | the coordinating session | one verdict per idea, then an ordered list of tests |
| 6. Test benches | 1 per test, later | results, code first, model calls only where code can't answer |

## Inside a topic team

One lead (Opus), 12 to 16 scouts (Haiku), 3 to 5 diggers, 2 to 5 readers and 1 or 2 skeptics (all Sonnet). The table with their jobs is in `kit/protocol.md`.

Why this mix, from our own logs: a finding from a Haiku scout costs about half a cent, one from a Sonnet helper about 3 cents. On two questions asked of both, each saw only about half of the sources that probably exist, and the two overlapped on 6 of about 24. So width comes from many cheap scouts with *different* questions, and the strong helpers go where a verdict is decided.

## What keeps quality up

Each gate catches what the one before it can't. The first two are code and cost nothing.

1. A script looks for the quote in the source. No match, not counted as checked.
2. A script compares the numbers in the finding with the numbers in the quote.
3. A reader who did not write the finding opens the source again, if a verdict rests on it. This includes findings written by a lead: in the first such check, six of ten needed softer wording.
4. A skeptic gets the conclusions without the reasons, and tries to break them.
5. Every line of a report that cites a source is read against that source by a checker who did not write it, with one planted mistake per packet.
6. A blind random sample tells us how often each model misreads. First round, 76 findings whose quotes were all real: Haiku 65% right, 22% overstated, 12% wrong. Sonnet 88%, 8%, 4%. Opus 83% right on only 12. The gap between Haiku and Sonnet could still be chance (p about 0.08). The checkers caught 6 of 8 planted mistakes, so the true rates are probably a little worse.
7. The opponent asks of every idea what is already good enough, and what nobody would notice if it were missing.

## What saves usage

- Searching the open indexes, checking quotes and numbers, counting costs, removing duplicates, saving, the tracker and all simulations are scripts. They run on the cloud machine and use no model.
- Research sessions start without the tools they never use, so every turn is cheaper.
- Helpers read slices, not papers, and stop before the size at which the price of their model goes up.
- As many topics run together as one usage window can finish. A topic that is cut off costs about a dollar to pick up again, so fewer unfinished ones is cheaper.
- Everything is saved every two and a half minutes and at the end of every helper's run, so a cut-off loses minutes.
