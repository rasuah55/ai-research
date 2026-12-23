# Stream 02, helper curves: per-round gains in LM self-improvement loops

## What exists
About 20 verified claims (IDs 02-curves-01 to 02-curves-21, plus SOAR). Most report only the first few rounds. Few sources give a per-round series in running text. Most per-round curves are in figures that were not read.

## What works, and when
- **Early rounds carry most of the gain.** Self-Refine (2303.17651) went Code Opt 22.0 → 27.0 → 27.9 → 28.8 over four iterations, and the authors call the return diminishing (claim 01).
- **Self-Rewarding (2401.10020), Llama 2 70B, AlpacaEval 2.0:** 9.94% → 15.38% → 20.44% over three iterations, then the loop was stopped at three (claim 19). Gains here continued for three rounds, not longer.
- **Meta-Rewarding (2407.19594), Llama-3-8B, AlpacaEval LC:** 27.85 → 32.66 → 35.45 → 39.44. Self-Rewarding+LC went 26.93 → 30.38 → 34.87 → 35.49, and on Arena-Hard it fell at iteration 4 (23.2, 26.3, 28.2, 27.3) (claim 20). This is the clearest case of a flatten or fall at round 4.
- **SOAR (2507.14172), ARC:** after four iterations, an extra 10-19% of tasks solved across model sizes. The text says fixed capability creates a ceiling that iteration breaks through (claim 22, SOAR). Per-iteration numbers are not read.
- **RHI (2607.15524):** two iterations were enough to beat a stronger baseline on 20 of 30 pairwise comparisons (claim 17). Preprint, LLM-judge, self-reported.

## What does not work, and when
- **Training-set saturation (STaR, 2203.14465):** the loop "eventually fails to solve any new problems in the training set" (claim 09). Accuracy reached 89.5% after 16 iterations on arithmetic (claim 08).
- **Single-best selection (GEPA, 2507.19457):** keeping only the best candidate each iteration "led to a local-optima after one iteration" (claim 15).
- **In-context evolution (2609.38757):** these methods "fail to make improvements along the evolution process" (claim 05).
- **Length bias (Self-Consistency, 2502.08922):** length-controlled win rate fell 26.74 → 24.82 → 24.01 while raw win rate rose 16.14 → 28.44. The authors call the raw gain a "false improvement" from length bias (claim 21).
- **Overfitting to the tuned split (OPRO, 2309.03409):** training accuracy ran "5%-20% higher" than test accuracy (claim 10). The curve is an upward trend with leaps, but it is training accuracy (claim 11).

## Surprises
- Stopping around round 3-4 appears in most verified cases (APE: "stabilize after three rounds", claim 06; ADAS stepping stones at iterations 3, 5, 11, 12, claim 16). APE's marginal look also found the top instruction stayed the same with more stages (claim 07).
- DGM (2505.22954) rose from 20.0% to 50.0% on SWE-bench over 80 iterations, but only endpoints are in text. Its dips at iterations 4 and 56 were single-run (claim 04). Without self-improvement, DGM's gains "taper off quickly" (claim 03).

## Still open
- No source with monotone gains beyond about four rounds is verified in running text. DGM and ADAS curves are figure-only.
- Held-out vs tuned split is reported for OPRO, DGM and ADAS, but not for most others.
- Sharpening and model-collapse angles were not searched.

## Not opened
- Multiagent Finetuning 2501.05707 (rounds) — https://arxiv.org/abs/2501.05707
- Sharpening, Huang et al. 2412.01951 — https://arxiv.org/abs/2412.01951
- SPIN 2401.01335 — https://arxiv.org/abs/2401.01335
- Self-Rewarding temporal 2508.06026 — https://arxiv.org/abs/2508.06026
- Recursive self-improvement meta-analysis 2612.14864 — https://arxiv.org/abs/2612.14864
- Promptbreeder 2309.16797 (grepped only for the APE quote)
