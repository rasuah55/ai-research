# Goodhart and procedural drift: measured sizes (stream 04, helper goodhart-drift)

## What exists
- Test-score inflation: Klein et al. (2000, EPAA, Texas TAAS vs NAEP) and Koretz and Barron (1998, Kentucky KIRIS, via the RAND brief RB8017). Both compare a high-stakes test with an external test.
- Gaming and manipulation: Jacob and Levitt (2003, Chicago, NBER w9413); Propper et al. (2008/2010, English waiting-time targets, working paper 08/205); Bevan and Hood (2006, NHS). Van Herck et al. (2010, BMC) is a review of pay-for-performance in health care.
- ML analogue (fixed test set reuse): Recht et al. (2019, ICML), Roelofs et al. (2019, NeurIPS), Gao et al. (2022, reward-model overoptimisation), Karwowski et al. (2023, Goodhart in RL).

## What works, what does not, and when
- Inflation is measurable when the high-stakes test has a low-stakes or external comparator. KIRIS gains were 3.6x (grade 4) and 4.1x (grade 8) the NAEP gains (RAND brief; full monograph not opened). Texas: the 4th-grade NAEP maths gain was smaller than the gain on 1 of 22 TAAS measures (Klein et al.).
- Cheating on the test is common where stakes are high and rules are bright-line. Jacob and Levitt put serious cheating at a minimum of 4-5% of Chicago elementary classrooms each year (a lower bound).
- Pay-for-performance: Van Herck found gaming "limited" and only three studies measured it directly. Propper et al. found targets cut waiting times without apparent harm elsewhere, but also found patients removed from lists. Mixed: the effect depends on whether the measure is checked independently.
- Test-set reuse: Roelofs et al. found "little evidence of substantial overfitting" in over 100 Kaggle competitions. Recht et al. found 3-15% (CIFAR-10) and 11-14% (ImageNet) drops on fresh test sets, but attributed these to difficulty, not adaptivity.
- Reward-model overoptimisation (Gao et al.) is the clearest dose-response pattern: proxy score keeps rising while the gold score peaks and falls. A KL penalty raised proxy score but did not improve the gold frontier.

## Surprises
- The proxy-test gap is measured in both human (Kentucky, Texas) and ML settings, but the ML papers disagree on whether reuse overfits.
- Van Herck's sources say little about how much gaming happens without incentives, so the baseline is unknown.

## Still open
- Hale and Borys (2013), "Working to rule, or working safely?" Parts 1 and 2 (Safety Science, vol. 55). Abstract only, via search: the paper sets out a top-down (violations to suppress) and a bottom-up (rules adapted by experts) view. Full text blocked (HTTP 403).
- Snook, Friendly Fire (2000), "practical drift". Publisher page blocked; only the publisher summary was seen.
- Vaughan (1996), normalisation of deviance: no open copy found. Banja (2010) and the 2024 PsyArXiv mental-health study (https://osf.io/vm6j9/download) were not opened.
- Holmstrom and Milgrom (1991, multitask): not opened.
- Koretz (2008) "Measuring Up": not opened.
- Bevan and Hood (2006) BMJ paper ("Have targets improved performance in the English NHS?"): the BMJ and PMC pages were blocked; the only quote used comes from a secondary summary (claim status reported).

