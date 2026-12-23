# 08. A strong brain directing cheap workers

Plan sections to read (private kit, `plan.md`): Part 2 sections 2, 5, 9 and 10.

## Your questions (idea codes F1 to F11, M4, M5, M7)
The plan's biggest idea outside search: an expensive model (Claude Fable or Opus) plans and decides on a tight budget, and cheap DeepSeek Flash workers read, search and extract.
1. **Does the split beat the obvious alternatives at the same money?** The alternatives are one mid-priced model working alone, the cheap model alone with checks, and the expensive model alone at low effort. Find every matched comparison, open it, and record cost and quality on both sides. This is the most important question: if one mid-priced model alone wins, the person should know.
2. **Where does the strong model earn most:** as planner, reviewer, adviser called when needed, or rescuer when the cheap one is stuck (F2)? At a fixed budget.
3. **How should it be run?** One long session that only gets added to, or fresh short calls (F4). How to limit its output: effort setting, cap, or neither (F5). Its notes: free text, structured state changed by small patches, plans prepared for several outcomes (F6).
4. **The handoff.** What must a task brief contain for a weaker worker? What should come back (F3)? Where do errors enter: bad brief, bad work, bad report, or bad merge?
5. **Workers.** Reasoning first and format after, or strict format from the start (F7), for DeepSeek Flash class models. Fixed roles or free (M7). How many at once before returns fall?
6. **Checks in plain code (F9), a rule to search the full record before finishing (F8), and stepping up on failed checks and not on the model's own confidence (M4).** Evidence for each.
7. **Strong model as compiler (F11).** It works once, offline, and turns its judgment into questions, rules or code that cheap parts run many times. Who has done this, and how well did it hold up?
8. **Which kinds of job suit the split and which do not?** Wide reading, deep single-thread reasoning, writing with one voice, code.
9. **Human relatives.** Commander's intent and mission orders, management by exception, span of control, delegation and monitoring costs (principal and agent), attending and resident doctors (does closer supervision improve outcomes?), Brooks's surgical team, piece-work inspection. Take the measured findings only.

## Start from (open these first, then go wider)
2502.15964 Minions; 2406.02818 Chain of Agents; 2512.08296; 2602.19509 (its author withdrew the earlier empirical claims on 17 Dec 2026: read v4 only); Aider's architect mode results; Cursor's planner and worker posts; Anthropic's posts on its multi-agent research system, the advisor strategy (claude.com/blog/the-advisor-strategy) and long-running agents; OpenRouter's subagents tutorial (openrouter.ai/blog/tutorials/subagents); RLM-Cascade; 2512.24601 recursive language models; Hacker News threads from people running cheap workers under a strong model.

## Already checked at source (23 Dec 2026)
Prices per million tokens at vendor pages: Claude Fable 5.2 $8 in, $40 out, cache write $10 (5 minutes) or $16 (1 hour), cache read $0.20. Claude Opus 5.6 $4, $20, $5 or $8, $0.20. DeepSeek flash (V4.1-Flash-1214) off-peak and peak: cached input $0.003 and $0.006, uncached $0.15 and $0.30, output $0.60 and $1.20; v4-pro $0.022 and $0.044, $0.66 and $1.32, $1.98 and $3.96. Look up Sonnet 5.6 and Haiku 5.5 prices, and any limits on DeepSeek's data handling, at the vendor pages yourself.
Seen only in search summaries, so open them: the OpenRouter test (Sonnet 5.5 with Haiku workers, cost per task $0.087 to $0.020, same score, time doubled) and the advisor post (Sonnet with an Opus adviser, +2.7 points on SWE-bench Multilingual at 11.9% lower cost).

## Special outputs
In the report: (a) the matched-comparison table; (b) break-even sums in code at the prices above: how good must the workers be, and how small the brain's share, before the split beats Sonnet 5.6 alone and Opus 5.6 alone at low effort? Save the code; (c) a design sheet for the split with one decided answer for each of F2 to F9, each marked as evidence or inference; (d) a plain verdict on F1.

## Prices checked at the vendor page on 23 Dec 2026, evening
Per million tokens: Claude Haiku 5.5 costs $0.10 in and $0.50 out for prompts up to 100,000 tokens (cache write $0.125, cache read $0.01), and $0.50 and $2.50 above that. Claude Sonnet 5.6 costs $2 in and $10 out (cache write $2.50, cache read $0.10). So Haiku 5.5 is cheaper than DeepSeek Flash on fresh input and on output, and dearer only on cached input. Take this into account wherever the plan says "cheap DeepSeek workers".

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers (this one). 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 07 has panels, votes, debate, routing and cascades between equals or tiers. You have the split where one model directs and others do. Stream 05 has compaction and cache sums in depth.
