# 01. Harnesses people have built

Plan sections to read (private kit, `plan.md`): Part 2 sections 4, 5, 9 and 10.

## Your questions (idea codes H1, F1, F6, F8, F9, P1, P2, P7)
A harness is everything around the model: code, tools, memory, checks and loops.
1. **What exists?** Map it: coding harnesses from vendors; open-source ones that take any model; agent SDKs and frameworks; process packs that sit on top of a harness (superpowers, BMAD, GSD, spec-kit and others); orchestrators that run whole harnesses in loops or fleets (Ralph loop, Gas Town and others); long-running and personal agents; deep-research and autonomous-science harnesses; harnesses made for small or cheap models; harnesses for writing, legal, data and other non-coding work. For each one that matters: what it does differently, licence, alive or not (last release), whether it takes any model including DeepSeek, what was measured and by whom.
2. **What does each part earn?** System prompt, tool set, context handling, memory, planning, subagents, verification, permission gates, retry loops, state files. Collect every real ablation (a part removed or swapped with the model held fixed) with its numbers.
3. **Settle the conflict.** HarnessTax found that with the model fixed, changing the harness barely changes success and changes cost a lot. Other papers and posts claim swings of 13 to 21 points or more from the harness. Find both sets, open them, and work out when the harness changes success and when only cost: task type, model strength, length of the job, benchmark, or weak statistics.
4. **What do weaker, cheaper models need that strong ones don't?** And which harness parts get thrown away as models improve?
5. **Long-running work.** State files, diaries, handoffs, resuming after a crash, plans prepared for different scenarios. What is proven and what is habit?
6. **What is already there for the person?** For each of F1, F6, F8, F9, P1, P2 and P7, name the existing harness or feature that already gives it, including what Claude Code gives by configuration alone (check its current docs: hooks, skills, subagents, settings, plan mode, advisor, workflows, and so on).
7. **The person's work is mostly research, writing and personal projects,** and only partly code. Which findings carry over from coding, and which do not?

## Start from (open these first, then go wider)
2612.05657 HarnessTax; 2609.00006; 2606.20683; 2605.29682 (scaling laws for agent harnesses); 2610.02001; 2606.05080; 2609.26777; 2605.15184; 2603.28052; 2603.03329; 2405.15793 (SWE-agent); 2602.11988 (AGENTS.md); OpenAI's post on harness engineering; Anthropic's engineering posts on long-running agents and harness design; Maarten Grootendorst's visual guide to harnesses; the essay "Agent harnesses need their eBPF"; Hacker News threads on Pi, OpenCode, Claude Code, Codex.

## Already checked at source (23 Dec 2026)
- HarnessTax: 7,092 runs, 8 models, Claude Code, Codex and Pi, 4 benchmarks. No pooled success gap between harnesses survives correction. Claude Code to Pi cost ratio 1.97 [1.84, 2.15] on SWE-bench Lite and 1.31 to 1.50 on the other three. Pi has four tools and sits on the cost-success frontier everywhere. The extra cost comes from system prompt, tool definitions and re-sent context.
- RRSI (2609.24972v3): harness self-improvement loses most of its gain on held-out tasks unless it is regularised.

## Special outputs
In the report: (a) the harness map as a table; (b) a "Don't rebuild" list, each with what to use instead; (c) a "Real gaps" list; (d) one recommendation for the base to use if the person builds "expensive brain, cheap DeepSeek workers", with licence, cost and what is missing.

## Neighbours, so work isn't repeated
01 Harnesses people have built (this one). 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Self-improving harnesses belong to 02, context compaction to 05, skill selection to 09. Mention them where they are part of a harness, and leave the depth to those streams.
