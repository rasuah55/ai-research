# Learning curves and organisational forgetting (helper: learning-curves; codes R1, P8)

Claims: /home/user/ai-research/streams/04-other-fields-improve/claims/learning-curves.jsonl (22 claims, 04-learning-curves-01 to -22).

## What exists
- Cross-technology comparison: Nagy et al. 2013 (claims 01-03). Wright's law gave the best hindcasts of six laws across 62 datasets; Moore's law was close behind. The authors say the datasets "almost certainly contain significant measurement" error.
- Military aircraft: Bongers 2017 (04-06). An 85% learning curve for the F/A-18E/F and F-22A, about 90% for the F-35A. The abstract quotes learning rates of 9% and 14% under an inconsistent convention.
- One car plant: Levitt, List and Syverson (09-12). Defects per vehicle fall with cumulative output, progress ratio 0.812 (about 18.8% per doubling). The time trend is slightly positive, so gains follow output more than calendar time. Gains were not restarted when a second shift began.
- Solar PV: Nemet 2006 (13-15). A seven-factor model explains just over 60% of cost change. Plant size (43%) and efficiency (30%) dominate Period 2; learning-by-doing plays a small role. Learning rates range from 0.26 to 0.17 depending on source.
- Forecast quality: Lafond et al. 2018 (16-17). Distributional forecasts for 51 products and technologies "works reasonably well". Wright and Moore forecasts are of similar quality, and the causal relationship is not established.
- Forgetting: Argote, Beckman and Epple 1990 (18-19). With retention 0.75 per period, 3.2% of knowledge remains after one year; at 0.90, 28% remains. Cumulative output "significantly overstates the persistence of learning".
- Aircraft: Benkard 2000, read through Besanko et al. 2010 and Benkard 2004 (20-22). About 4% per month depreciation for the L-1011. Benkard 2004 says the traditional learning curve does not explain commercial producers' costs well.

## What works, what does not
- Experience curves describe cost falls well in some hardware settings, and forecasts based on them are about as good as Moore-type trends (Nagy; Lafond).
- They are weak as causal claims. Nemet (PV) and Thompson's Liberty re-analysis (secondhand, via Bongers) attribute most gains to plant size, capital and quality, not experience.
- Forgetting is large in the sources we read, but the rate varies by a factor of ten or more across settings.

## What surprised me
- The plant data show gains tied to output and not to a restart, which is useful for procedures, but the organisational memory is a property of the plant rather than the workers.
- The 80% figure is attached to very different sources, and the one with the most detail (Bongers) gives 85% and 90% for aircraft.

## Our reading
- The 80% curve is a convention, not a law. Treat it as a median-like prior for hardware, not for written procedures.
- Forgetting rates in our sources: about 3% to 7% per week (plant), about 4% per month (L-1011), and 3.2% left after one year (Argote). Timescales for a small procedure library are unknown; a rate of a few percent per month is a plausible starting range, not an estimate.

## Still open
- Benkard's own parameters (AER copy blocked).
- Darr, Argote and Epple 1995 numbers (pizza franchises; blocked).
- Dutton and Thomas 1984 spread of learning rates (the "80%" distribution); not found in an open source.
- Whether forgetting hurts in practice when knowledge is written down; no source found.
- Mariano et al. (MSOM 2015) "over 16% of autonomous and 13% of induced" quality gains depreciating per year: from a search snippet only.

## Sources not opened
- Thompson 2012, JEP 26(3):203-224, https://doi.org/10.1257/jep.26.3.203 (argues organisational learning-curve evidence is weak).
- Besanko et al. 2010 Econometrica, https://ndownloader.figshare.com/files/12235532
- Lapré et al. 2000, "Behind the Learning Curve", Management Science 46(5) (blocked).
- Cambridge 2007, "Learning Curves for Energy Technology" (repository returned 429).
- NBER w33378, "Drive Down the Cost" (2025, EV batteries).
