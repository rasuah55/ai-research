# Noise and statistical power in harness comparisons (helper: noise-stats)

## What exists
Claims 01-noise-stats-01 to 31 (all verified against source text). Main sources: HarnessTax (2612.05657), the randomness paper (2602.07150), Hardy et al. reliability decomposition (2610.00651), explanatory IRT (2611.41619), Anthropic infrastructure-noise post, Terminal-Bench 2.0 (2601.11868), Terminal-Bench audit (2611.08417), step-limit leaderboards (2612.06816), system-limits study (2612.33685), HAL (2510.11977).

## What works
- Power: HarnessTax's sign-flip test detects a true 10% success gap only about half the time on 30 to 63 tasks (01-05). 80% power needs roughly 12.5% (SWE-bench Lite, TB2) to 12.5-16% (TB4) (01-01).
- Repeats: the randomness paper's power table says a 2-point gain needs about 9 runs at sigma 1.5 points, a 1-point gain needs 36 (01-09).
- Same-pair false positives are at or under nominal: 0.7% for success, 4.2% for cost (01-02).
- Decomposition: model choice carries most variance. HarnessTax SD across models 15.5 vs 0.0 across harnesses on SWE-bench Lite (01-03); IRT gives model 81% / 88%, scaffold 14% / 8% (01-14). Fixed model-scaffold systems rank reliably, but models alone rank poorly (01-12).

## What does not work
- Scaffold rankings are unstable across tasks: inter-scaffold reliability 0.151 to 0.852 (01-13).
- Single-run comparisons: pass@1 moves 2.2 to 6.0 points depending on the run (01-10).
- Routing control: identical models show 8.81 points of apparent gain (01-25).

## What surprised us
- Resources and time budgets can matter more than the harness on some tasks: a 6-point gap on TB2 between most- and least-resourced setups (01-16), and about 20 points of GPT 5.4 Codex vs Terminus-2 gap mostly closed at 32x time (01-26). On SWE-bench, 1x to 5x RAM added only 1.54 points (01-17).
- Scoring rules flip rankings: completion-only vs stopped-state scoring reverses a two-agent ranking by 13 to 32 points (01-28). All CIs in that paper exclude zero, but it covers two models only.
- Test weakness: 7.8% of SWE-bench Verified patches pass the benchmark check but fail developer tests (01-23).

## Still open
- Direct tuned or leaked-test effect sizes. We have only HAL's gold-answer lookup (01-22) and the ABC checklist (01-24).
- The scaffold-reversal and additive-decomposition papers (Liu et al. 2026; Ge et al. 2026) were not located.
- The IRT abstract gives two versions: 81-91% model, 5-14% scaffold (01-14 limits).

## Flagged claims needing correction
- 01-11: the claim text mentions trajectory divergence beyond what its quote supports. Treat as weak.
- 01-06: "specified these pooled tests before running them" is not in the quote.
- 01-18: setting partly came from a summary; 01-19 is the verified version.
- 01-24: the "10 or so agentic benchmarks" survey detail is unverified.

## Promising sources not opened
- 2612.00693 (audit of harness advantage on Terminal-Bench and SWE-bench): https://arxiv.org/pdf/2612.00693
- 2609.17394 (SWE-bench leaderboard can no longer order top entries): https://arxiv.org/pdf/2609.17394
- 2611.20882 (Accelerate Bench, 16 agents, mixes model, harness and time)
- 2611.21515 (budget SWE agents; reported vs token-based cost up to 11.7x)
- 2602.16666 (Rabanser, Towards a Science of AI Agent Reliability)

Our reading: the numbers suggest model and task effects dominate, harness gaps under about 12 points are rarely detectable with 30 to 60 tasks, and infrastructure settings can produce gaps of the same size as the harness.
