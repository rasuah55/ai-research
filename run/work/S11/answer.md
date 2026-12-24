# S11: gap 2, second looks on judgments nothing can test

## 1. Answer

**Nobody knows the full ranking.** I found no study comparing all five on open judgment at known cost. What the pieces support:

- **Default:** one pass, capable model, normal effort.
- **Skip the same-session re-check:** no shown gain.
- **More effort** helps on average, with shrinking returns.
- **If a mistake would be costly:** get one separate answer from a fresh session, without yours. Where they differ, check the evidence.
- **For long work**, use a fresh review instead. Show it no earlier verdict; treat findings as claims.
- **For numbers**, average separate answers.

Preferring a separate answer to a review is **my judgment**; I found no direct comparison.

## 2. Evidence

1. **Fresh session** (Claude Opus 4.6, planted errors, Oct 2026). F1: one same-session review 27.1%, a second 21.7%, a fresh one 28.6%. Fresh beat the second, not clearly the first (p = 0.26). [1]
2. **Effort** (Anthropic's own tests, read Dec 2026; AI-graded). Fable 5.2 reports: low 54.5% at $1.49, high 57.7% at $4.82. Opus 5.5 defect search: medium 0.827 at $200, high 0.850 at $236. [2]
3. **Forecasts, scored by outcomes.** Brier (lower is better): mean of 10 runs 0.114, one run 0.118 (Nov 2025; base model not identified in what I read) [3]. Mean of four different agents 0.125, its Opus 4.6 member 0.130 (Apr 2026), about twice the cost by my sum. [4]
4. **Grading against human scores** (GPT, Gemini, 2026): more effort helped; voting over up to 7 runs did not. [5]
5. **Anchoring** (8 models incl. Claude 4.5 Sonnet, Aug 2026): a shown prior score blocked 48% of error corrections. A warning did not remove the overall effect. [6]

## 3. Against it

- **Higher effort may beat a second answer:** in [5] extra runs added nothing.
- **A different model may matter more than a fresh session.** A fresh Claude review plus another maker's matched 56.7% of planted errors, two Claude reviews 42.7% (Oct 2026). Two reviews by the other model were not significantly worse, so it may be skill. [7]
- **Copies may add nothing.** Picking among three Opus answers beat a single one 51% of the time (chance); among three different models, 81%, or 61% with independent judges (AI judges). [8]

## 4. Doubts

- [1] and [7] share an author, and [1] withdrew part of its first claim.
- A written recommendation can't be averaged; merging can do worse than picking one [8].
- When answers differ, nothing shows the asking model settles it well.
- No cost-matched test of effort against two answers found, nor any on Haiku 5.5 or the 5.6 models.

## 5. Elsewhere

- Models picking their own effort from the task text had no consistent edge over random choice [9].
- With a real check, start low and redo only failures high [2][9].
- A higher effort level can fail tasks a lower one solved [9].

## Sources

1. https://arxiv.org/pdf/2603.12123
2. https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
3. https://arxiv.org/pdf/2511.07678
4. https://arxiv.org/pdf/2604.26106
5. https://arxiv.org/pdf/2604.26954
6. https://arxiv.org/pdf/2608.25869
7. https://arxiv.org/pdf/2610.01471
8. https://arxiv.org/pdf/2603.20324
9. https://arxiv.org/pdf/2610.34491

All opened; I read the relevant parts, not the whole.
