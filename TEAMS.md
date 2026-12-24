# Who does what

Changed on 24 December 2026. Before that, 15 cloud sessions with their own helpers did the reading. It worked, but it used up the plan's limits too fast.

| Work | Who | Why there |
|---|---|---|
| Finding sources, copying the passage that holds the result | Claude Duet channels, one job each ([`duet/`](duet/)) | Simple, needs no decisions, and paid from Duet's own credit |
| Reading every cited line of a report against its source | Claude Duet channels | Must be someone who did not write the report |
| A second, independent search where a miss would hurt most | A deep research tool, run by the person | Only when a named gap calls for it |
| Bringing results in (`tools/doc_in.py`), checking quotes and numbers, scoring the checks, saving, the tracker, simulations | Scripts | Free |
| Verdicts, reports, our own analysis, the final list of tests | One session, no helpers | This is the part that needs judgment |

## What keeps quality up

Each gate catches what the one before it can't.

1. A script looks for the quote in the source. No match, not counted as checked.
2. A script compares the numbers in the finding with the numbers in the source.
3. Every report line that cites a source is read against it by someone who did not write it, with one planted mistake per packet of ten. Reports 1 and 5: 73% and 66% of lines were right as written, about 20% said too much, 7% and 13% were wrong. All were fixed. 8 of 9 planted mistakes were caught.
4. The opposite case is argued before a verdict stands: what is already good enough, and what nobody would notice if it were missing.

A quote that exists is not enough. In a blind sample of 76 findings whose quotes were all real, about 1 in 4 still said something other than the source.

## What we measured on the way

- A finding from a small model (Haiku) cost about half a cent, from a middle one (Sonnet) about 3 cents, a second reading about 5 cents.
- The same question asked twice shared only 6 of about 24 sources. Each search saw about half of what probably exists. So two different searchers are worth more than one long search.
