# reader-compaction: Compact-Bench, session record, per-step memory

## Compact-Bench (2610.31710, USTC, v2)
- Task test: 22 repairs that passed with full history, at most 10 steps of history then 8 more, summary only. Stable damage 5% (1/22) to 64% (14/22) by summarizer. No full-history rerun baseline for most backbones, so damage is probably somewhat overstated (our reading).
- Detail test: 146 sessions; LLM summaries keep 5-16% of literal strings, code extractor 79.1%. Details are paths, SHAs, PR ids, error types, URLs, key-values, IPs. Not numbers or commands.
- Three weaknesses of 16 vs 79. The extractor reads the same history as the grader's reference set (our reading: nearly the grader copying itself). Summarizers saw tool outputs cut to 500 characters and only the last 250,000 characters. The extractor was never task-tested, and its size and cost are not reported.
- Retention did not predict task success (DeepSeek-Flash: best retention, worst damage).
- "Loss adds up over compactions" is not shown: n=6 and n=1 at boundaries 3 and 4.

## You Need the Record (2611.39334, single author, vendor)
- "Commands/errors 0%, numbers 4%" comes from here, not Compact-Bench. Post-compaction context: 6% of 174 rare exact strings, 40% of 135 gist answers.
- Search with a rule: 81-94% on 100 questions per family; grep 77-94%. Summary only 22-35%.
- Skipping: 32-90% of all questions without the rule (Table 6). The "48-89% of gist questions" is in the abstract/findings; 89% not found in a table.
- Rule: +5 to +47; three of six intervals reach zero. +47 is Luna with the recall tool, whose no-rule score was 34%.
- No task was completed. Resumption judges plans. Haiku ignored the rule in 82% of pointer-only plans.
- Costs include cache for Claude (CLI total); Codex estimated at list prices. Cached compaction $0.08-0.23 and a 61 s pause.

## Continuous Context Management (2609.35540, Miami and Harvard)
- Success on Terminal-Bench 2.0 (89 tasks, one run): Sonnet 4.6 -11.2, Opus 4.6 -18.0, GLM-5 -5.6, Kimi K3 +1.1.
- Cost: with caching, full history equal (Sonnet) or cheaper (Opus, Kimi). Without caching (GLM-5) rewriting is about 4x cheaper. So "full history is cheaper" needs the words "with prompt caching, on short tasks, against per-step rewriting". It says nothing about threshold compaction.

## Agreement
- All agree: a model-written replacement of history loses things, and the original should stay reachable or in context.
- Not the same measure: 16% (recurring strings, summary) and 6% (rare strings, context after compaction) use different denominators; do not merge them.
- Task results: Compact-Bench and CCM show loss of success; the record study measures none. None tests "copy by code" or "search before finishing" on finished tasks.
- Our reading for the three verdicts: keep-the-record is well supported for recall; copy-by-code is plausible but untested on outcomes; "search before finishing" extends a recall-question result beyond what was measured (the rule tested was "search before answering about earlier work"); append-only is supported against per-step rewriting when cache reads are cheap, not against occasional compaction.
