# Stream 01, negatives (helper: negatives)

Scope: where adding harness parts failed to help or hurt. Claims saved as 01-negatives-01 to 01-negatives-20 (some deduplicated against other streams).

## What exists
- Multi-agent vs single agent at equal budget: 2604.02460 (single-agent matches or beats multi-agent on multi-hop reasoning at equal thinking tokens); 2609.40303 (Malena ablations: delegation, parallelism, broadcast did not help; base was "no significantly worse than any intervention").
- Orchestration frameworks: 2604.27891 (in-context procedure beats LangGraph orchestrator on three procedural domains; failure rates 24% vs 11.5% on travel).
- Simple baselines beating complex pipelines: 2407.01489 (Agentless, 2024, SWE-bench Lite); 2602.16805 (simple baselines match or beat code-evolution pipelines in four domains).
- Skills: 2608.11888 (307 skill-induced failures; 68.8% of functional failures are Task-Implementation Faults); 2612.26833 (only nine of 54 settings significant; one library gained 0.6 pp from routing).
- Context files: 2602.11988 (context files do not generally raise success; cost up over 20%); 2607.27250 (two-agent ablation, correctness moves at most 10-15 pp, i.e. null with a wide ceiling); 2611.09802 (stale instructions cost tool calls, rarely success).
- Harness evolution vs held-out: 2610.22466 (overfitting and test-time scaling explain 54% and 14% of search-set gains in 21 settings); 2607.12227 (evolution fails to beat simple test-time scaling on Terminal-Bench 2.1; gains only in games).
- Transfer: 2612.33451 F5 (SWE-bench harness transfer: +3.8 pp overall, -4.5 pp sphinx, -10.5 pp pytest, small denominators).
- Vendor/eval noise: 2602.07150 (single-run pass@1 varies 2.2-6.0 pp); 2610.00651 (scaffold choice changes rankings); 2605.27922 (no harness best across all ten backends; higher spend did not guarantee delivery).

## What works, what doesn't, when
Negative results cluster in three conditions: (1) a strong frontier backbone, where extra machinery adds cost but not score (2609.40303, 2604.27891); (2) benchmarks where the gain is small relative to run-to-run noise (2602.07150, 2602.16805); (3) held-out or cross-model settings (2610.22466, 2612.33451). Our reading: these are consistent with one another, but the strongest one (2609.40303) is authored by the group whose minimal baseline it is, so treat its "no advantage" as one lab's ablation.

## What surprised us
- The v2 of 2612.33451 softens the video-agent and search-history sentences. v1 abstract says reuse "yielded higher scores than independent development in all four"; v2 says "reuse performed better in all four" only when the optimizer also inherits the search history. Our reading: the v2 change narrows a positive claim, so it is not a negative result itself.
- The survey's audit found only 12 of 56 target cells with any observation, and no cell with more than two studies meeting its replication rule.
- The 2612.31761 browser-eval paper: correcting executor errors cut an RL gain from 0.048 to 0.014.

## Still open
- Could not open the Arena fixed-model framework benchmark (CAIS 2026, doi 10.1145/3786335.3813233; HTTP 403). Its reported result is that scenario-specific orchestration adds no measurable benefit over a generic loop, per a secondary summary only.
- Keyhole Software's vendor-harness analysis (harness other than vendor's won in 9 of 12) did not load.
- No Gupta et al. paper with 30 harnesses x 12 pairs was found; the search returned nothing matching.
- HN searches returned no threads where a team dropped an orchestration tool.
- No memory-lowers-success paper found in 2026 searches.

## Promising sources not opened
- https://arxiv.org/abs/2605.27922 (Harness-Bench, opened only at abstract level)
- https://arxiv.org/abs/2601.20404 (AGENTS.md efficiency on real PRs, reports runtime gain; counterpoint to 2602.11988)
- https://arxiv.org/abs/2607.27250 is opened; https://arxiv.org/abs/2612.07455 (S-Code, author-run positive ablations) is worth checking against its own content ablations.
