# Harness gains on tuned vs held-out tasks (helper harness-gains-a)

Claims: streams/02-self-improving-ai/claims/harness-gains-a.jsonl (24 claims; quotes re-checked).

## What exists
Table of the nine start papers (numbers are the papers' own; "derived" deltas are ours):

| Method (ID) | Start | Tuned | Held-out | Tasks | Model | Cost | Accept rule |
|---|---|---|---|---|---|---|---|
| RRSI (2609.24972) | H0 OOD avg 39.7 | OOD 43.6 | ID held-out 86.9 to 89.2 | evolve 120, ID held-out 40 (Harvey LAB) | Claude Opus 4.8 | 2.42M tok/trial (vs 3.80M unregularized) | noise-tolerant delta vs base repeats, budget allowance |
| RHI (2607.15524) | n/a | per-task H[2] | none (same 30 tasks) | 30 synthetic ML | Sonnet-4.6 | up to 60% cheaper than ultracode | pairwise LLM judges |
| ModularRSI (2609.14857) | TB 2.0 47.57 | 52.43 | SWE-bench Verified 73.40 to 76.40 (in-domain), 75.80 (OOD) | 2,000 external pool, 120+120 used | DeepSeek-V4-Flash-Preview | not extracted | program check, LLM diff review, 2-task execution, rollback |
| DarwinX (2608.07545) | Opus 4.8 61.0% | 68.3% | held-out 41 tasks (train 94) | 94 / 41 | Opus 4.8, GPT-5.5 | not extracted | preservation probe; avg@3 screen, avg@5 confirm |
| Meta-Harness (2603.28052) | zero-shot 27.4 | 48.6 | 3 test datasets; 9 OOD 67.0 to 73.1 | 40 candidates | GPT-OSS-120B; Opus 4.6 proposer | 10.0 MTok/iter (estimate) | search-set Pareto; test on frontier |
| HarnessX (2606.14249) | e.g. SWE 76.4 | 87.3 | none (authors state so) | benchmark-specific | several | $118 to $190/run (per LiteEvo) | LLM critic plus deterministic gate; seesaw check |
| HarnessPro (2610.26770) | vanilla TB2 69.5 | 80.8 | TB2 76.3 RHO vs 80.8 test | 10 train, 59/100/100 test | GPT-5.5 Codex | $0.72 TB2 test | validation, floor, Pareto on cost |
| LiteEvo (2609.33146) | ALFWorld 60.9 | 94.8 | unseen test | 134/140/134; 100/100/100; 90/57/168; 55/55/55 | Qwen3.5-9B | $9 to $29 per inductive run | val pass@2 vs best minus margin; 5% parse cap |
| Harness 2 (2610.14224) | WorkBuddy 72.4 | 77.5 | not split; streamed tasks | 100 LAB test, 24 dev | Gemini 3.5 Flash | not extracted | stream from empty library; mean over 3 streams |

## What works, what does not, and when
- Held-out gains that are reported are modest: about +2 to +7 points (RRSI OOD +3.9 derived; DarwinX +7.3 on TerminalWorld; LiteEvo transductive/inductive ranges +14 to +66 on small agent suites).
- Headline in-set gains are much larger (HarnessX +14.5% average; RHI 20/30 wins), and most papers do not report a held-out split at all.
- Joint all-module evolution in ModularRSI fell below the start (47.57) at matched budget, so gains depend on how edits are gated.
- Test-set selection is a risk: the authors of LiteEvo say HarnessX chose on test tasks; DarwinX shows training subset rising 0.505 to 1.000 against held-out 61.0 to 68.3 (proxy overfit).

## Surprises
- Gains on tasks the harness never saw are small even for papers whose main claim is generalization.
- A keep rule that rejects noisy edits (RRSI, LiteEvo margin) may matter as much as the search method (our reading).

## Open questions
- Harness 2 cost and whether its streaming scores are prequential: not confirmed in the text read.
- DarwinX and HarnessX dollar costs: not found.
- Meta-Harness TB2 has no held-out split (search and final on the same 89 tasks).

## Unopened promising sources
- Duan et al. 2026 (RSI definition, cited by Harness 2 and RRSI), not opened.
- Lin et al. 2026 (early harness RSI, cited by HarnessX and Harness 2), not opened.

Our reading: the held-out gain column, not the in-set column, should set expectations for new tasks.
