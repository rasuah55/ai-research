# 07. Several models on one job

Plan sections to read (private kit, `plan.md`): Part 2 sections 2, 3, 6, 8 and 10.

## Your questions (idea codes M1 to M7, D6, Y4)
The plan currently says: panels and debate set aside at a 4x price gap; tiered drafting skipped; fixed routing by rule instead of cascades; step up on failed checks and not on the model's own confidence; one adversarial review pass worth a test; choose a second model by measured disagreement; fixed roles for cheap models and freer ones for strong models. The first pass read mostly abstracts. Check each of those verdicts properly.
1. **At matched cost, do several models or several samples beat one better model?** Separate the cases: tasks with a check, tasks with a single right answer and no check, and open writing or research. Late-2026 evidence first. For each study, record what the money was spent on.
2. **Debate, mixture-of-agents, juries:** what is left once you compare against simple majority voting or against one model with the same token budget?
3. **Routing and cascades.** Trained routers, rule-based routing, try-cheap-first. What triggers the step-up in the methods that work? How good must the trigger be? When does the pre-chosen route beat the cascade?
4. **Drafting tiers.** Cheap draft plus strong rewrite of weak parts. Anchoring on a bad draft. Any case where it wins?
5. **Review passes.** One adversarial reviewer on a finished draft: gain, false alarms, cost, same model against a different model, with and without the author's reasoning. How often does review make a correct answer wrong?
6. **Picking the second model.** Correlated errors between models: how large are they in 2026, do models from different families still fail together, how do you measure it with few cases, and what does diversity really buy?
7. **Roles** for cheap and strong models, and team size: when does adding agents hurt?
8. **The human record.** Jury theorem with correlated votes, critiques of the "diversity beats ability" theorem, forecast aggregation, Delphi, double reading in radiology, second opinions in pathology, code review yield, N-version programming (Knight and Leveson: independently written programs failed together), redundancy that lowers reliability. Take measured results only.

## Start from (open these first, then go wider)
2609.26532 REFLEX; 2609.07786 Signed Rescue Routing; 2606.27288; 2602.09902; 2602.19509 (v4 of 17 Dec 2026 withdraws the earlier empirical claims, so the plan's "43 to 63% savings" is gone: read what v4 does say); 2606.22840; 2512.08296; 2503.13657; 2603.28990; 2608.25152 (Belief Cascades Drive Persuasion in LLM Agent Networks); 2305.14325 debate; 2502.08788; 2404.18796 juries; 2407.21787 Large Language Monkeys; 2408.03314 test-time compute; also find LEASH, STEPGATE and any October to December 2026 paper on cascades, verifier-gated escalation, or correlated errors.

## Already checked at source (23 Dec 2026)
Prices per million tokens at vendor pages: Claude Fable 5.2 $8 in, $40 out. Claude Opus 5.6 $4, $20. DeepSeek flash off-peak $0.15 uncached in, $0.003 cached, $0.60 out (double at peak); v4-pro $0.66, $0.022, $1.98 off-peak. The plan's 4x gap (4.4x on input) is DeepSeek V4 Pro against DeepSeek Flash. Claude Opus 5.6 against DeepSeek Flash is about 30x. Give the verdicts for both gaps where they differ.

## Special outputs
In the report: (a) a verdict table for M1 to M7 with the matched-cost evidence on both sides; (b) a small model in code: value of an extra vote or a review pass as a function of accuracy, error correlation and price ratio, with real measured correlations from the papers. Save the code; (c) a decision rule in plain words: for this kind of task, use one model, several samples, a second family, or a step-up.

## Prices checked at the vendor page on 23 Dec 2026, evening
Per million tokens: Claude Haiku 5.5 costs $0.10 in and $0.50 out for prompts up to 100,000 tokens (cache write $0.125, cache read $0.01), and $0.50 and $2.50 above that. Claude Sonnet 5.6 costs $2 in and $10 out (cache write $2.50, cache read $0.10). So Haiku 5.5 is cheaper than DeepSeek Flash on fresh input and on output, and dearer only on cached input. Take this into account wherever the plan says "cheap DeepSeek workers".

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job (this one). 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 08 has the split where one model directs and others do. You have panels, votes, debate, mixtures, drafting tiers, routing, cascades, review passes and how to pick a second model.
