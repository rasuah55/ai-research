# 05. Shrinking what AI models carry

Plan sections to read (private kit, `plan.md`): Part 2 sections 2, 3, 5 and 10.

## Your questions (idea codes C1, F3, F4, F5, F6, F7, F8, P1, Y2)
1. **Inputs.** Prompt compression (token dropping, learned soft prompts, extractive selection, abstractive rewriting): what survives at what ratio, on which tasks, with which readers, and does it still pay now that cached input is almost free? What kinds of information get lost first (numbers, negations, conditions, sources)?
2. **Long jobs.** Compaction, dropping old tool results, sub-agents returning short reports, notes on disk, structured state, retrieval over the full record. Which beats which, at matched cost? How much is lost at each compaction and does it add up over several?
3. **Workers' reports.** F3 says workers should return claim, exact quote and location, not a summary. What is the evidence for and against, and what does it cost in tokens?
4. **One long session or fresh short calls (F4),** with today's cache prices. Work out when each wins.
5. **Outputs.** Shorter reasoning: effort settings, budgets, "be brief" instructions, chain-of-draft, prompt endings such as WHISPER (Y2). Where does quality start to fall, by task type and model strength? Output caps against effort settings (F5).
6. **Format and notation.** JSON, YAML, TOON, Markdown, tables, code as action, telegraphic style, text shown as an image, made-up shorthand. Which formats save tokens without losing accuracy, and does a strict format hurt weaker models? The plan leans on 2606.09410, whose real title is "Capacity, Not Format: Rethinking Structured Reasoning Failures", so check what it truly says. Also check 2604.03616 and 2408.02442.
7. **What a session carries before it starts.** Tool definitions, skill lists, AGENTS.md or CLAUDE.md, memory. How big is it, what does it cost, does trimming it hurt?
8. **Memory systems** (MemGPT, LongMemEval and what came after): do they beat simply keeping the full text and searching it?

## Start from (open these first, then go wider)
Prompt compression: 2310.05736, 2310.06839, 2310.04408, 2304.08467, 2307.06945, 2305.14788, 2503.19114. Agent context: 2508.21433, 2610.31710, 2608.22752, 2610.27301, 2609.32961, 2608.16370, 2611.38421, 2611.06876, 2610.34425, 2609.35540, 2611.39334, 2512.24601 (recursive language models), 2612.32538, 2612.23859, 2612.25827, 2612.14381; also look for ACON, ConstraintRot, CompactionBench. Memory: 2310.08560, 2410.10813. Code as action: 2402.01030. Short reasoning: 2502.18600 (chain of draft); find WHISPER.

## Already checked at source (23 Dec 2026)
Prices per million tokens at vendor pages: Claude Fable 5.2 $8 in, $40 out, cache write $10 (5 minutes) or $16 (1 hour), cache read $0.20. Claude Opus 5.6 $4, $20, $5 or $8, $0.20. DeepSeek flash off-peak and peak: cached input $0.003 and $0.006, uncached $0.15 and $0.30, output $0.60 and $1.20. HarnessTax (2612.05657): most extra cost in heavy harnesses is system prompt, tool definitions and re-sent context.

## Special outputs
In the report: (a) a decision table: thing carried, best way to shrink it, safe amount, what is lost, when not to; (b) a cost model in code with the prices above that says when compaction pays, when to start fresh, and how that changes with the cache read price, including the cost of rebuilding the cache after a compaction. Save the code, show the break-even numbers; (c) a list of what must be kept word for word.

## Prices checked at the vendor page on 23 Dec 2026, evening
Per million tokens: Claude Haiku 5.5 costs $0.10 in and $0.50 out for prompts up to 100,000 tokens (cache write $0.125, cache read $0.01), and $0.50 and $2.50 above that. Claude Sonnet 5.6 costs $2 in and $10 out (cache write $2.50, cache read $0.10). So Haiku 5.5 is cheaper than DeepSeek Flash on fresh input and on output, and dearer only on cached input. Take this into account wherever the plan says "cheap DeepSeek workers".

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry (this one). 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 06 has information theory, classic data compression, language and professional practice. You have everything about what goes into and comes out of a language model.
