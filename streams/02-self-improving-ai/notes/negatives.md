# Stream 02 - negatives: self-improvement claims that failed to hold

Saved claims: 02-negatives-01 to 02-negatives-13 (all verified against source text). Two of my fragility claims (71% variance; rubrics partly closing the gap) were already saved by other helpers as 02-few-cases-08 and 02-memory-playbooks-12, so they are not duplicated here. Claim IDs below use the saved IDs.

## What exists

- **Memory-based self-improvement, re-run.** 2608.18066 (Salesforce) re-ran two memory-based self-improving agents over multiple runs and shuffled task order. Run-to-run variance rose in 71% of cases, best-to-worst gaps reached 10 points, and a shuffled order turned the expected +1.5% into -4.5% (claim 01 for the -4.5% result). Adding rubrics and environment feedback only partly closed the gap (see 02-memory-playbooks-12).
- **Prompt-space meta-learning.** 2609.01615 (Muse): the evolved shared prompt did not significantly beat its own seed prompt or a wrong-support control on LaMP-2 and LaMP-3 with 200 held-out users each. Plain few-shot retrieval beat it on rating (Delta MAE +0.175, p < 0.001). The meta-validation objective was invariant to genuine user-support pairing (p=0.555, p=0.622) (claims 03, 04).
- **Code evolution and agent design.** 2602.16805 shows that IID random sampling from an LLM, under the same budget, matches or beats purpose-built pipelines in all four domains, including agentic scaffolds (claim 09). 2510.06711 finds that an ADAS-style meta-agent with cumulative context does worse than ignoring prior designs, and that gains on most datasets do not repay design cost; break-even was about 15,000 examples on MMLU and DROP only (claims 10, 11). 2606.13003 finds automatic MAS underperform CoT-SC while costing up to 10x more (claim 12).
- **Search-budget audits.** 2612.31572 (recommender AutoResearch) re-scores baselines at the method's trial budget. Placebo gains fall to within 0.17 points of zero, and only 4 of 12 positive claims survive (claim 08).
- **Robot self-improvement.** 2612.06775 (review of robot experiments): one revised-procedure method's advantage stayed uncertain over three runs (claim 05). A household skill library ran 123 rounds, accepted 57 changes, and had 0 of 486 successful refrigerator rollouts (claim 06). An inheritance-versus-rewrite comparison won 8 of 8 campaigns, but an inheritance-only comparison attributed less of the gain to development feedback (claim 07).
- **Research loop noise.** 2612.15967 found the claimed optimizer effect undetectable (0.00 ± 0.07 points). Best-of-one kept 45.8% of exactly neutral candidates (claim 13).
- **Decision rules vs search.** 2607.27564 (medical VQA) finds a simple order-vote rule at 57.89% beats a fixed baseline at 52.73%, and extra evolutionary search budget lowers test accuracy to 56.02% (claim 02-negatives-02).

## What works, what doesn't, when

Simple baselines and fixed decision rules repeatedly match or beat elaborate loops. Gains tend to vanish under run repetition, task reordering, or equal-budget baselines. Our reading: the failures cluster where the selection signal is noisy (small validation sets, single runs), not where the loop is well measured.

## Surprises

- The ADAS-family critique I searched for is mostly indirect. I did not find a direct ADAS random-search replication. A search summary pointed to a 2026 paper alleging that ADAS reported test-set-selected candidates. I did not open it, so that allegation is unverified.
- The parity audit paper gives the cleanest single number for shrinkage, but only across recommender tasks.

## Still open

- Direct replication or critique of Reflexion, ACE, GEPA and The AI Scientist. Not searched in depth.
- RRSI (2609.24972) per-method numbers, not opened by me.
- The ADAS test-set selection critique: find its ID and check the claim.
- Whether the 71% variance result holds beyond the two methods tested.

## Sources not opened

- https://arxiv.org/abs/2608.06410 (ADIAS, validation-then-test protocol)
- https://arxiv.org/abs/2606.30111 (embodied agent architecture design, ADAS-style)
- https://arxiv.org/abs/2609.24972 (RRSI)
