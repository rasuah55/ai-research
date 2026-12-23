# Strong model as compiler: held-out evidence (helper compile-evidence)

## What exists
Four families, rarely compared with each other: skills or playbooks handed to a weaker model; code, solvers or labeling programs written once; plan templates adapted by a small planner; checklists for judges. I found no study that reports all of: cheap alone, strong per case, human-written baseline, held-out new cases, and a money break-even.

## What works, and when
- Exactly checkable domains: once-written solvers beat per-instance LLM search on PBEBench-Hard (84.7%, +16.3 pp) at no inference cost (2605.05485; baselines are open-weight models, not the frontier).
- Recurring tasks with a small model still adapting: plan caching, 50.31% cheaper at 96.61% of the large-planner accuracy (NeurIPS 2025).
- Short, surface-pattern labeling: programs match or beat per-item calls at about 1/500 cost (2407.11004); on Yelp and IMDb they fell to 0.575 and 0.662 against 0.845 and 0.737.
- Weak students: teacher guidance library raised 7B preference over GPT-4 from 3% to 34%; 70B only 38% to 41% (2408.07238).
- Iteration against data matters: one-shot rules scored 7.4 F1 on semantic entities, 47.8 after 8 rounds (2607.01293).

## What fails
- Frontier skill handed unchanged to a cheap model: flat or worse than none; repaired, it recovers part of the gap (26.6 to 44.4 vs strong 59.0 to 67.5), much less on OfficeQA (2611.18624).
- Model-written skills: negative in 25% of extractor-target-domain cells (2605.23899). SkillsBench: self-written skills -8 to -12 pp, though that is same-model, per-task, no feedback; it does not test compiling for another model.
- Semantic judgement in code: regex 20.3% vs 80.0% per-call (2604.05150); rules recall 34.9 vs 60.5 (2607.01293).
- Regime change: compiled pipeline 74.1% vs 82.7% frontier zero-shot on a differently drawn set (2606.10457). Fallback to the frontier model did not rescue it there.

## Surprises
Stronger extractor was not a better skill writer (2605.23899). A judge picking skills by how they read was at chance (46.4%) and inverted on large gaps, so a compiled artifact must be chosen by running it on held-out cases. Our reading: that is the main design rule for F11 and P2: compile, execute, keep only what measures better for the specific runner.

## Open
- Break-even in money including testing and repair. The only explicit one (n* about 17, 2604.05150) counts generation tokens only.
- Drift over months and recompile frequency. I saw only one 22-day deployment.
- Human-written vs strong-model-written for the same cheap runner: only old labeling-function data (mixed) and SkillsBench curated vs self (not cross-model).
- Checklists written once per task type by a strong judge, applied by a cheap one: not found. TICK (46.4 to 52.2) writes one per case.

## Not opened
- RocketEval (small judge with checklists): https://www.iclr.cc/virtual/2025/poster/27674
- Checklist necessity and writer size: https://arxiv.org/abs/2508.15218
- LLM-compiled rules and recompile triggers: https://www.acadlore.com/article/ATAIML/2026_5_2/ataiml050206
- Semantic operator compilation: https://arxiv.org/abs/2607.13407
- Trace2Skill: https://aclanthology.org/2026.emnlp-main.758.pdf
- PAW, larger model compiles task into adapter for a small one: seen only in a press report.
