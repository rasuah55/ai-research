# Harness-gains audit (helper harness-gains-b)

## What exists
Audits of harness evolution are now a small literature. The strongest are Harness-Delta Attribution (2610.22466), a matched-budget study (2607.12227, "Rethinking the Evaluation of Harness Evolution"), and the autoresearch harness study (2611.28244). Self-Harness (2606.09498) is the main positive held-out result.

## What works, and what doesn't
- **Overfitting explains much of the search-set gain.** HDA attributes 54% (overfitting) and 14% (test-time scaling) of the gain on average across 21 significant settings; O+T exceed half in 14 of 21 (2610.22466). On ALFWorld, 89% of the gain is overfitting on average.
- **Held-out gains are smaller.** Meta-Harness held-out gain is below search-set gain in 13 of 15 non-ALFWorld settings (2610.22466). On Terminal-Bench 2.1 with disjoint 45/10/34 splits, evolution gives 63.2 to 63.2 (2607.12227, Table 3).
- **Matched-budget baselines often win.** Without unit tests, evolution (67.4) is below direct sampling (68.2); parallel sampling reaches 72.3 (2607.12227, Table 1). Best-of-3 on the seed harness gives no gain and doubles cost (2611.22299).
- **Selection rule matters.** Accepting every revision drifts down: B=5 training success falls 40% to 0% (2609.39304). Champion-Challenger raises LIBERO held-out from 51% to 67% at B=100, but at B=5 to 10 it gives 47 to 54%, so batch size matters more than the rule alone.
- **Works where feedback is granular.** Games with granular feedback (ARC-AGI-3, EdgeBench) show +80% and +11% over matched search (2607.12227, abstract only).
- **Gains that do hold up:** Self-Harness reports held-out gains on all nine pairs (MiniMax M2.5 Terminal-Bench 40.5 to 61.9), with a regression gate across splits (2606.09498). HER-Bench held-out gain (1.54) matches dev gain (1.57) (2612.09903).

## Table (requested fields)

| Source | Tuned gain | Held-out gain | Tasks | Model | Cost | Acceptance | What mattered |
|---|---|---|---|---|---|---|---|
| 2609.39304 | LIBERO train 41 to 60% | 51 to 67% (B=100) | 10 disjoint, 100 rollouts | GPT-5.6 Sol | 30 rounds | Champion-Challenger | batch size, selection |
| 2606.09498 | n/a | MiniMax TB2 +53% | 64/100/180 | 3 open models | not reported | regression gate | edit type |
| 2612.15249 | n/a | 71.1 vs 57.0 | 57 held-out | not in read | 90.7 vs 162.6 GPU h | held-out used to accept | selector |
| 2611.22299 | n/a | 40.0 (8x seed) | 40 held-out | Gemini 3.8 Flash | 46.7k vs 451.6k tok | modular gated | compaction, gates |
| 2607.12227 | n/a | 63.2 flat | 34 test | GPT-5.4 family | matched budget | validation | none measured |

## Surprises
- Harness updating is flat across model capability; benefit is non-monotonic (2605.30621).
- HarnessWorld's "held-out" split is used during acceptance, so it is not a clean transfer test.
- Behavioral Rubrics beats AHE by only 1.9 points at equal 2.40B tokens (2612.33053).

## Open
- Equal-budget no-evolution controls are rare; most papers compare with the seed.
- Self-Harness has no ablation or cost numbers I could find.
- Our reading: the 7 to 30 case regime is near the noise floor of most held-out sets (33 to 40 tasks).

## Not opened
- 2607.12227 Section 5 tables (games) beyond abstract.
- 2608.01918 HarnessCompass, 2607.08124 TTHE, 2604.25850 AHE: https://arxiv.org/pdf/2608.01918 , https://arxiv.org/pdf/2607.08124 , https://arxiv.org/pdf/2604.25850
