# Stream 03, helper tiered-jit: tiered JIT, deoptimisation and PGO

## What exists
- Tiered VMs (HotSpot, V8, Graal, Jikes RVM) run code in an interpreter or baseline tier first, count events, and compile only what is hot. Assumptions made from profiles are guarded; a failed guard deoptimises back to the interpreter (V8 deopt doc: eager guard failures and lazy invalidation).
- Deopt cost and loops are studied for Graal (Zheng et al., ECOOP 2017). Hölzle, Chambers and Ungar (1992) introduced dynamic deoptimisation in Self for debugging; we read only the abstract.
- Warm-up measurement: Barrett et al. (2017) on seven VMs.
- Profile staleness: Ayupov et al. (2024, Meta) on BOLT and clang.

## What works
- Graal study: about 2% of deopt sites fire, and about 98% of those cause reprofiling. An adaptive deopt strategy gave 6.4% and 5.1% start-up speed-ups (single core). The authors say speculation costs mainly start-up and is amortised later.
- V8 reports Sparkplug (a cheap baseline tier) at +45% over Ignition on JetStream, and +8% when TurboFan is also present. Vendor self-report.
- BOLT with stale profiles still recovers 0.78 of the PGO benefit when 90% of the profile is stale (clang). This is a Meta paper on a post-link optimiser.

## What does not work, or breaks
- Barrett et al.: 30.0-43.5% of (VM, benchmark) pairs reach a steady state. None of the seven VMs does so consistently. Microbenchmarks only.
- Stale profiles in the clang AutoFDO mode: a 6-month-old profile gives 3.5% against a 13% maximum; plain O3+LTO shows a 2-3% regression.
- Deopt storms: the Graal paper says per-method recompile counters exist "to avoid an endless cycle of recompilation and deoptimization". No storm rate is measured in the sections read.

## Threshold and ski-rental rules
- Karlin et al. (spin-block, SODA 1990): deterministic 2-competitive; randomized e/(e-1) about 1.58; no deterministic algorithm beats 2. This is the rent-or-buy analogue. The mapping to JIT is our reading.
- Jikes RVM uses a cost-benefit model with tunable compile rates and code speeds per level, and says the model is only as good as its parameters.
- HotSpot defaults (about 200 for tier 3, 5000 for tier 4) are reported only from secondary sources.
- V8 thresholds conflict across sources (roughly 400/3000 versus 500/6000). Treat as version-dependent.

## Surprises
- The Graal paper frames speculation cost as a start-up problem, not a steady-state one.
- No source found gives a measured tier threshold together with a competitive proof for a real JIT.

## Still open
- Arnold et al. 2000 (Jalapeño AOS) and Ding et al. 2013 (multilevel JIT policy) were not opened; ACM pages returned 403.
- Chen et al. 2016 (AutoFDO) was not opened (ACM 403).
- Profile inference (Hydra / profi) was not measured.
- Finding the Limit (ASPLOS 2014) is closed.

## Promising sources not opened
- https://doi.org/10.1145/2541228.2541229 (multilevel JIT policy, TACO 2013)
- https://doi.org/10.1145/2854038.2854044 (AutoFDO, CGO 2016)
- https://doi.org/10.1145/3192366.3192374 (HHVM JIT, PLDI 2018)
- https://arxiv.org/abs/1711.03050 (Correctness of speculative optimisations, POPL 2018)
- https://doi.org/10.1145/3498714 (Profile inference revisited, 2022)
- https://github.com/softdevteam/warmup_experiment (Barrett data)
- https://arxiv.org/html/2507.16649 (PGO survey, 2025)
