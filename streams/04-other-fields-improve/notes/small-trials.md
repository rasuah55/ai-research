# Small trials: how few cases can still count (stream 04, helper small-trials)

## What exists
- N-of-1 trials are repeated crossovers within one person. Yang and Steingrimsson (arXiv 2110.08970) give sample-size formulas for a series of them. A 2024 review of 74 randomised n-of-1 trials (Hawksworth et al., Trials 25:263) found a median of 9 participants and six periods (claims 06, 07). Gabler 2011 and the AHRQ Kravitz and Duan guide were not opened (see below).
- Adaptive designs: Pallmann et al. 2018 (BMC Medicine) and the FDA 2019 final guidance. Wald's SPRT for sequential tests. Box 1957 for EVOP. Factorial designs (Fisher, Box) against one-factor-at-a-time.

## What works, and when
- Sequential tests: a 2026 analysis (arXiv 2603.00216) bounds the SPRT saving at 36% to 75% of the average sample size for symmetric error bounds. Typical savings are 50% to 60% (claim 10). This is Brownian-motion theory, not binomial case counts, so it does not transfer directly to 7 or 8 cases.
- Crossover and paired designs: a within-person comparison removes between-person variance (claim 15, Yang and Steingrimsson; claim 18, the 2015 crossover review). I did not find a source with a numeric saving for our case.
- Factorial designs: one practitioner essay gives twice the information for the same effort compared with one-factor-at-a-time (claim 12). Frey and Wang's adaptive OFAT result is the counterpoint (claim 13).
- EVOP: Box 1957 runs small cycles of variants during normal production (claim 03).

## What goes wrong
- Unplanned peeking inflates false positives. Johari et al. report a fivefold rise in Type I error at 10,000 samples under continuous monitoring (claim 02). Ludbrook (2003) makes the same point for small laboratory studies (claim 21).
- Stopping early for benefit exaggerates effects. Bassler et al. 2010 found a pooled ratio of relative risks of 0.71 for early-stopped trials against matched ones, largest in small trials (claims 05, 01). This is observational.
- Sequential tests can need more samples under model mismatch (claim 11).
- Naive estimates after adaptation can be biased (claim 09, FDA claim 19).
- N-of-1 and crossover designs assume no carryover and no time trend. Crossover reviews find these were often ignored (claims 16, 17).

## Our reading
The user's 6/7 vs 5/7 is not evidence of a difference. A Fisher exact test gives p = 1.0 (derived). At 7 per arm, power to detect 85% vs 55% is about 6% (derived, exact Fisher test, alpha 0.05). Small paired or sequential designs help only when the within-person correlation is high, the effect is large, or the stopping rule is fixed in advance.

## Still open
- Gabler 2011 and the AHRQ Kravitz and Duan guide: not opened (403 or 404). Find an open copy for washout rules.
- Bothwell 2018 (BMJ Open, doi 10.1136/bmjopen-2017-018320): publisher returned 403.
- Czitrom 1999 (Am Stat 53:126-131) and Frey and Wang 2006 (Technometrics 48:418-431): only secondary sources.
- Armitage, McPherson and Rowe 1969: no open copy found; the 5-look inflation figure is not verified.
- Numeric paired-design efficiency (variance of the difference, 2σ²(1−ρ)): no open source found.
- Gabler, Duan 2013 transition-period paper: not opened.

## Promising sources not opened
- Yang and Steingrimsson, arXiv 2110.08970 (opened; formulas not read).
- Ludbrook 2003 Table 1: https://link.springer.com/content/pdf/10.1186/1471-2288-3-15.pdf
- Zucker et al. 2010, cost savings from N-of-1: https://pmc.ncbi.nlm.nih.gov/articles/PMC2917656/pdf/11606_2010_Article_1352.pdf (fetch failed)
- Livestock Science 2023 EVOP mastitis study: https://doi.org/10.1016/j.livsci.2023.105390 (redirect, no text)
