# Blind second reading, round 09-report

| Written by | Checked | Right | Overstated | Wrong or not there |
|---|---|---|---|---|
| report | 33 | 91% (76 to 97) | 9% (3 to 24) | 0% (0 to 10) |

Planted mistakes: 0 of 0 caught. In brackets: the range the true rate probably lies in (95%).

## Corrections

- `09 line 19` (report, overstated): "Never" holds for a single book. In big collections, the case the statement is about, the second level did win some open-question tests with a weaker agent. The study is also about question answering over books, not rulesets. Better: In question answering over books, one level of index helps when the collection is too big to read. A second level never helped on a single book and sometimes broke accuracy; with many books it won only in some open-question tests with a weaker agent.
- `09 line 64` (report, overstated): Search first, then a pick, won only at 1,000 and 10,000 added skills. Around 100 a model picking straight from the full list, with no search, did better. Better: Another test agrees for big collections: search first, then one careful pick was best at 1,000 skills and up. Around 100 skills, picking straight from the full list was better.
- `09 line 67` (report, overstated): The 43 and 74 compare two training losses for one 0.6B reranker. At run time both versions score each candidate on its own, and the untrained reranker, also scoring one by one, got .707. It is not a test of asking a model to judge one by one versus side by side. Better: A small reranker trained with a loss that scores each candidate alone put a right skill first 43% of the time; trained with a loss over the whole candidate list, 74%. Untrained it got 71%.
