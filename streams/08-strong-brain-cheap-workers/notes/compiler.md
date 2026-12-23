# Stream 08, helper "compiler": strong model compiles judgment into code, rules or workflows

Question: has anyone used a strong model once, offline, to write questions, rules, code, prompts or plans that cheap models or plain code then run many times, and how well did that hold up on new cases? 27 claims saved in `claims/compiler.jsonl`.

## What exists
- **Code/extraction once, run many (2023-24):** Evaporate (2304.09433), ALCHEmist (2407.11004), ScriptoriumWS (2502.12366), DataSculpt (2311.00739), LATM "LLMs as Tool Makers" (2305.17126).
- **Plan or workflow reuse (2025-26):** Agentic Plan Caching (2506.14852), ReTrace (2611.14492), compiled AppWorld workflows (2611.36322), TraceCompiler (2608.02680), Compiled AI (2604.05150), progressive crystallization (2607.07052), SWIFT amortized workflow design (2604.25012).
- **Distilled components:** TabAgent (2602.16429), trained decision models vs LLM rubric judges (2609.29769).
- **Prompts and skills:** GEPA (2507.19457), MASA teacher-written skills (2605.30723), SkillLearnBench (2604.20087), small-model routing prompt optimisation (2607.24801).

## What works, and when
- Savings are large when the task is repetitive and the fixed steps are clear. ReTrace reports 93.8% vs 96.8% completion at 24% lower cost on 79 production procedures. The AppWorld compiled-workflow paper reports 98x lower cost and 76x faster on held-out instances, with compile cost recovered after 31 to 50 runs.
- Break-even is low: about 17 transactions for Compiled AI (token count), about 75 executions for ReTrace (estimate).
- LATM shows a cheap model with a strong-written tool can match a strong model with plain chain-of-thought on six tasks (for example 18.9 to 100.0 on Schedule Meeting).

## Where it breaks
- ALCHEmist is the clearest loss: on Yelp, zero-shot accuracy 0.845 vs 0.575 for the compiled programs; on IMDb 0.737 vs 0.662. The 500x headline is an average over estimated costs.
- Evaporate-Code (code only) underperforms direct extraction by 24.9% (13.8 F1 points).
- Agentic plan caching: looser matching raises hit rate (46% to 64%) but accuracy drops from 85.5% to 77.0%.
- Teacher-written skills can hurt: for Qwen3-8B every skill variant lowered success below no-skill (MASA). Stronger backbones did not reliably write better skills (SkillLearnBench).
- Compiled workflows break on new kinds of input. TraceCompiler's failing fold escalated instead of acting; it refused one intent with an irreversible side effect. ReTrace without repair trails few-shot generation on SOP-Bench (80.6% vs 83.6%); repair from labelled failures is needed.
- TabAgent leaves rare novel cases to the LLM.

## Surprises
- Few papers measure drift over time. The best evidence is the production crystallisation case, which has a demotion rule but no held-out test. Its 70% cost cut coincides with volume doubling.
- Several papers that claim cost savings say they do not measure offline compile cost (TraceCompiler).

## Still open
- Drift: no solid study of rules written once and then failing on shifted inputs. Our reading: the repair and demotion mechanisms are the only evidence.
- Dollar costs with the compile step included, on the same held-out set.
- Rubric compilation by a strong model for a cheap judge: Rulers (2601.08654) uses human-written rubrics, not model-written ones.

## Promising sources not opened
- Expona label-function exploration (2604.08578), EvoPool (2026 Findings EMNLP), TraceCompiler's sister work on AppWorld, SWIFT full text (2604.25012 tables), HASP skill programs (2605.17734, accuracy only), Blueprint First (2508.02721, expert-written, so less relevant).
