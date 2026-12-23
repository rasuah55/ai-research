# The best evidence FOR, against its real rival (reader-favour)

## Cursor SQL-engine swarm (Jul 2026, vendor, one run per arm)
Arms: GPT-5.5 in both roles, Grok 4.5 (mid-priced) in both roles, Opus 4.8 planner + Composer 2.5 workers, Fable 5 planner + Composer. Charts add informal Opus 4.8 and Fable 5 runs. All are planner-worker trees: "alone" means one model in both roles, not a single agent.
Cost (chart images): 1,339 Opus hybrid; 1,928 Grok; 2,234 Fable hybrid; 5,153 Opus; 10,565 GPT-5.5; 20,057 Fable.
Score at four hours (read by eye): about 85, 80 (Grok), 73 (Fable hybrid), 76 (GPT-5.5). All later reached 100%. Whether cost is at four hours or completion is not stated.
Missing: Composer alone, any single agent, repeats, the full planner x worker grid.
Supports: one cheap-worker hybrid was cheaper (31%) and ahead of a mid-priced model at four hours, once. Does not support: that the split beats one mid-priced model in general; the Fable hybrid cost more than Grok and scored lower.

## ETH adviser study (arXiv 2610.13870)
Arms: Gemini 3 Flash low effort alone 18.0% / $11.48; 3.1 Pro high alone 62.0% / $45.90; Anthropic-style schedule 41.3% / $21.50; always 34.0; random 28.0; learned ARIA 48.0 / $22.09. 50 tasks, 3 seeds; costs are per 50-task run.
The reading is fair, with two additions: the schedule beat simple mixing of the two models (excess recovery 0.24), and the schedule is the authors' reconstruction, not Anthropic's tool. No Flash at higher effort, no Pro at low effort, no third model.
Our reading (derived): cost per solved task is about $1.28 executor, $1.04 schedule, $1.48 adviser, $0.92 ARIA.
Supports: well-timed advice buys more than task-level mixing. Does not support: that advice beats a mid-priced or better-tuned single model.

## Anthropic adviser post and docs (vendor)
The post's charts give numbers the text omits. Sonnet 4.6 vs with Opus adviser: SWE-bench ML 72.1 ($1.09) vs 74.8 ($0.96); BrowseComp 58.1 ($7.00) vs 60.4 ($6.13); Terminal-Bench 59.6 ($0.94) vs 63.4 ($0.88). The SWE pair differs in thinking (on vs off) and prompt, so the saving may partly be thinking turned off (our reading). Terminal-Bench is the matched one. Haiku + Opus raised cost and stayed below Sonnet on score.
No low-effort Opus or Sonnet rival. The newer docs (later models, mostly stronger executors) report one gain of 1.7 points at 2.1x cost that sits on the effort curve, and ties or losses elsewhere.
Supports: in April 2026 an Opus adviser improved Sonnet 4.6 at slightly lower cost on three benchmarks. Does not support: that this holds on current models or beats effort tuning.
The same docs report delegation ahead for work larger than one context (about a third cheaper, same score, against Opus 5.5 per part at default effort). That is the strongest vendor point for delegation; rival effort was not swept in that sentence.

## Recursive Language Models (arXiv 2512.24601)
GPT-5 root + mini 91.3 / $0.99 (150 questions, one run). Same table: GPT-5 with no sub-calls 88.0 / $0.44; depth 2 92.0 / $0.55; OpenCode with context offloading 94.0, cost not given. Mini alone or as root was never run. Sub-calls mattered more on OOLONG (36 to 56) and OOLONG-Pairs (44 to 58).
Supports: cheap sub-calls help on information-dense inputs over the same root without them. Does not support: that the split beats one strong agent on BrowseComp-Plus.

## Carry-over
Our reading: fair wording is "the split has real wins, mostly on wide or oversized work and against a strong or deliberately weak single arm; it is not proven against one mid-priced model tuned for effort at the same money". None of these used Haiku 5.5 or DeepSeek Flash as workers under current Fable or Opus.
