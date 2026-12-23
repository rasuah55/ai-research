# Packet 7

## 1
**Finding:** The abstract's 80% gain over the search baseline on ARC-AGI-3 is, in the tables, the full harness against VISTA*, a memory-disabled variant listed under Harness Scaling, not against the sequential-refinement baseline, which scores 44.3 and 4.6 against 77.5 and 38.2.
**Source:** Rethinking the Evaluation of Harness Evolution for Agents https://arxiv.org/abs/2607.12227
**Place:** Section 5.2, Table 4
**Setting given:** 25 ARC-AGI-3 public games, 2000-action budget
**Limits given:** our reading of the table headers; against sequential refinement the direction is the same (+75% and much more), so the win stands but the label is wrong

## 2
**Finding:** ACE without labels held its gain where execution gave a success signal (AppWorld) but on financial tasks without labels results ranged from +15.5 to -3.4 points.
**Source:** Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models https://arxiv.org/abs/2510.04618
**Place:** Tables 1 and 2
**Setting given:** DeepSeek-V3.1; offline and online context adaptation with no ground-truth labels for the Reflector; standard benchmark splits, hundreds or more examples; GEPA was not run without labels
**Limits given:** authors evaluate their own method; no repeated runs or intervals found; not a few-case setting

## 3
**Finding:** In Cursor's SQLite-rebuild swarm experiment, every model mix produced similar quality, but total cost ranged from $1,339 (Opus 4.8 planner with Composer 2.5 workers) to $10,565 (GPT-5.5 as both planner and worker).
**Source:** Agent swarms and the new model economics · Cursor https://cursor.com/blog/agent-swarm-model-economics
**Place:** section "Model economics"
**Setting given:** SQL test suite rebuild (minisqlite); four configurations: GPT-5.5 alone, Grok 4.5 alone, Opus 4.8 planner + Composer 2.5 worker, Fable 5 planner + Composer 2.5 worker; same time budget, four-hour cutoff
**Limits given:** vendor experiment; one task; quality graded by the test suite plus informal grading; post says "every mix produced similar quality" but the Opus-hybrid mix scored 97% under the old harness; N of runs = 1 per configuration in what the excerpt shows

## 4
**Finding:** Text-only skill-document evolution (SkillOpt) gave no accepted or significant gain in 74 of its 6 settings, and in the other 3 the held-out gain was 3%, 72% and 154% of the search gain.
**Source:** Harness-Delta Attribution: Dissecting Gains From Harness Evolution https://arxiv.org/abs/2610.22466
**Place:** Table 1; Figure 4
**Setting given:** SkillOpt, a skill document for a frozen model; ALFWorld, LiveMath, CREATE, SWE-bench; optimizer Opus 4.8
**Limits given:** derived from table and figure labels; small executor models in most settings; overfitting share was still 44% (ALFWorld) and 88% (LiveMath)

## 5
**Finding:** The trigger test in run_eval.py does not install the real skill: it writes a temporary command file named after the skill plus a random id into .claude/commands/, runs claude -p on the raw query, and counts a trigger when the stream shows a Skill or Read call naming that file; the file is deleted afterwards.
**Source:**  https://raw.githubusercontent.com/anthropics/skills/HEAD/skills/skill-creator/scripts/run_eval.py
**Place:** functions run_single_query and run_eval (module docstring and comment "Creates a command file in .claude/commands/")
**Setting given:** single-turn claude -p runs, one query at a time, in parallel workers; the trigger is a proxy for whether the description is chosen, not for whether the skill's output is good
**Limits given:** The test uses a synthetic command file with the description text, so it can differ from a real installed skill; it does not measure output quality or whether the body is followed; one-shot runs with no multi-turn context

## 6
**Finding:** Claude Code docs say a subagent runs on the parent conversation's model by default; a model field (sonnet, opus, haiku, fable, full model ID, or inherit) can set a different one per subagent.
**Source:**  https://code.claude.com/docs/en/sub-agents.md
**Place:** Configure subagents / Choose a model
**Setting given:** Claude Code subagent definitions; any task; no benchmark in the doc
**Limits given:** Doc text only; no cost or quality numbers; Explore and Plan have their own model rules

## 7
**Finding:** Table 3 (ProgramBench, 30 random tasks, GPT-5.6 Sol): Single final 76.2% at mean list-price cost $5.69; Multi (Same Subagent) final 77.4% at $18.32; on NL2Repo Single 67.7% at $3.02 vs Multi 70.6% at $11.56.
**Source:**  https://arxiv.org/pdf/2611.33893
**Place:** Table 3, rows 'Final' and 'Mean list-price cost (USD)'
**Setting given:** 30 random tasks per benchmark; natural stop; single run per setup per task; list prices per Sol token
**Limits given:** small task sample; single-run-per-setting; cost is list price, not measured spend; differences of 1 to 3 points not tested for significance in the excerpt read

## 8
**Finding:** Techne-bench also reports that native tool calling wins on 2-4 independent small-result tools (same accuracy, but code mode costs one extra turn), so code mode pays only when results are large or chained over a big catalogue.
**Source:**  https://raw.githubusercontent.com/GabryXnLab/techne-bench/HEAD/README.md
**Place:** decision table, row "2-4 independent tools, small results"
**Setting given:** deepseek-v4-flash; families A and D; 20 tasks x 3 trials
**Limits given:** Same single-model caveat; the README says differences below the Wilson intervals are not established

## 9
**Finding:** On the LoCoMo memory benchmark invented shorthand did about as well as a plain summary of the same length, and both lost a little against the original text.
**Source:** Large Language Models Do Not Always Need Readable Language https://arxiv.org/abs/2606.19857
**Place:** Table 4
**Setting given:** LoCoMo, Gemini 3.1 Pro compresses and answers, GPT-4o-mini judges; about half the tokens
**Limits given:** no intervals; compression call cost not counted
