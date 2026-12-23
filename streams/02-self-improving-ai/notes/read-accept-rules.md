# Accept rules with few cases, and the best-of-K bias (read-accept-rules)

Claim IDs are 02-read-accept-rules-NN, shortened to C-NN.

## The sources
2612.35155: Gaussian theory plus real agent runs (two benchmarks, two models, 12 splits, mostly 64 tasks, 8 candidates, one run per task). 2612.15967: replayed real re-runs of one training pipeline, simulated true effects, run noise only. 2609.39304: real robot-agent runs, one campaign per setting.

## Bias from picking the best
Theory: with K equally good edits the winner is overstated by sigma * c_K / sqrt(m); c_K is 0.56, 1.03, 1.42, 1.77 for K = 2, 4, 8, 16 (C-03). Measured with m=64: greedy bias +1.95 pp at K=2 and +5.33 at K=16, held-out change +2.67 falling to -2.83 (C-04).
Our reading: if a fifth of cases flip between versions (sigma about 0.45), ten equal edits give about 26, 18 and 13 points of pure illusion at 7, 15 and 30 cases. Our simulation's seen-minus-true at K=10 is 18, 12, 7 (its edits differ in real quality), so the order of size agrees.

## Rules compared
- Greedy on the pooled score: biased; no gain or harm at large K.
- Single holdout split: unbiased score, but at a zero threshold it still passes half of neutral edits in the Gaussian model. Reusable holdout and sequential gate kept about +3 pp bias.
- Cross-fitting (each half picks, the other half scores): bias near zero; beats greedy clearly. Against a single split the gain's interval includes zero in 5 of 8 comparisons (C-02).
- **Small pools fail:** at m=16, base 44.3%, split 42.3%, Consensus 41.4%, Argmax 45.7%; m=32, 46.2 to 47.6; m=64, 51.7 to 54.2 (C-01). No intervals. m=7 not tried. The guarantee needs fresh tasks each step, which their own runs did not have (C-05).
- One run against the incumbent mean: 45.8% false accepts. Five-run Welch: 4.6% false accepts, but power 18% at half an SD and 42% at one SD (C-06). Gates needing a noise estimate need about 9 calibration runs (C-07).
- Champion-Challenger (strictly more successes on the same cases): accept-all drifted down on training scores; held-out 67% against 51% is champion against the hand-written baseline, not against accept-all (C-09). At 5 to 10 cases it mostly tied and stalled (C-10). One campaign each, and batch size also changes what the optimizer reads.

## Where they differ, and against our simulation
- Repeats: neither the winner's-curse nor the robot paper repeats cases. The noise paper's repeats remove run noise. Our reading: repeats cannot remove the luck of which cases were chosen, so they do not replace fresh cases.
- Splitting: the winner's-curse paper favours it, but its own ablation shows it does not pay at 16.
- Strict tests: the noise paper and our simulation agree they rarely fire at small n.
- Nothing read contradicts "seen gain is many times true gain at 7 cases". "Three repeats beat a stricter rule" rests on our simulation alone.

## The rule to use (all of this is our inference)
Always: paired incumbent against candidate on the same cases; re-run both; never report the selection score as the gain; tie each edit to a recorded failure.
- **7 cases:** 3 runs per case per arm; one candidate per failure, no best-of-many; keep if the mean is strictly better and the target failure is fixed; make it reversible and let a person look. The gate cannot certify an improvement: in our harsh mix no rule helped over 20 edits.
- **15 cases:** 3 runs; same rule (2+ net wins if edits are often harmful). If choosing among K, re-run only the winner against the incumbent afresh and require it to stay ahead.
- **30 cases:** 3 runs; 2+ net wins by per-case majority (simulation: 8.9% of accepted edits bad, 70% of good ones kept; over 20 edits "strictly better" did as well or better). No cross-fitting.
- Fresh re-runs remove run noise in the winner's score, not case-selection luck. Only new cases do that, so add each new real failure as a case.

The combination of repeats, winner re-run and these thresholds has not been tested by any source, and the winner re-run is not in our simulation either.
