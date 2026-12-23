# read-bills: three sources on compression and the bill

Read: 2609.32961 (UT Austin preprint), 2607.12161 v5 (two PointFive employees), 2612.25352 v2 (two Google authors, one author's own workspace). Claims 05-read-bills-01 to -14. Figure values are read by eye.

## 2609.32961: compression policies
12 policies against full context; SWE-bench Verified (100 tasks) on Qwen, Devstral and GLM small open models, Terminal-Bench (40 tasks); 3 runs each. The bill is **estimated**: input only, cached = 0.1x, no write premium, and Qwen was served with caching off.

- SWE-bench: all policies cheaper than full context on all three models (0.64-0.99x).
- Cheaper and success kept (within about 3 points, not a formal non-inferiority test): Qwen TRC 0.71x (53.7 vs 53.0), TRC+SU 0.82x, OTRC 0.95x, TRC+SS 0.83x; Devstral TR, SU-p, SS-p, TRC+SS (0.87-0.89x), TRC+SU 0.92x, TRC 0.88x (-2.7); GLM SU-p 0.79x, OTRC 0.78x.
- Terminal-Bench (Qwen panel): TRC about -8 points at 1.04x; OTRC keeps success at 1.27x. No policy is clearly both cheaper and success-preserving. TRC+SS is about 0.82x at about -5 points. Intervals are wide.
- The text says cost fell for 9 of 12 there, several to 0.4-0.7x. Figure 2 shows nothing below about 0.75x and about half at or above 1.0x.

## 2607.12161: billed Claude Code runs
103 tasks, 712 runs per arm, mean 4.46 turns, 96% baseline success. RTK-ML +6.8% [2.8, 11.3] (holdout +9.1%); RTK -2.7% [-5.6, -0.1] (holdout crosses zero); Headroom +48.4%. No success difference detected. RTK removed only 1.3% of tool tokens, so it is not a test of "milder compression saves". RTK-ML removed 38.4% (local-tokenizer estimate). Writes 44.3%, reads 35.4% of the bill. On Codex, Headroom was -12.5% (reconstructed, zero tokens compressed). The Go-task "completion" drop is 2/40 vs 1/40 in a separate single-shot harness.

Our reading: these layers shrink tool output before it enters context, so the study does not show that rewriting history breaks the cache. Its mechanisms are a small addressable share and extra turns (associations only).

## 2612.25352: where cache spend goes
Observational, one workspace, ~250k-token prefixes. Writes 9.3% of prompt tokens, 54-68% of input spend. Of write spend (simulator): warm rewrites 59%, turn growth 14%, cold starts 12%, idle expiry 15%, compaction 1%. Labelled window, share of all writes: lookback-window misses 27%, edited prefix blocks 11%, replica availability 8%, compaction and other 4%. Tool-output clearing is not studied.

## Scout claims
- 11: soften. "Longer" holds (Qwen, Terminal-Bench only); "cheaper" is not what that number measures.
- 12: right. Add: input only, no write premium, caching off when served.
- 13: right for Qwen on SWE-bench only; does not transfer to Terminal-Bench.
- 14: wrong on cost ("9 of 12"); success and latency roughly right (TR is about -3, outside 5-13).
- 15: numbers right; no full-vs-full rerun control, so some turnover may be run noise.
- 25: right; "most aggressive" means among measured arms (Headroom's compression is unobservable and cost far more).
- 26: soften strongly; one-task difference.

## Carry-over (Our reading)
"Cutting tokens often does not cut the bill" holds as "saves less than the token count suggests, and can cost more". "Clearing old tool results is the safest cut" does not hold generally. "Summaries cost success" holds for full-history summaries by small models on SWE-bench, less for partial ones. None of the three measures clearing against a real provider bill with a frontier model in long sessions.
