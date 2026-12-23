# Verification steps and retry loops in agent harnesses (stream 01, helper verify-retry)

Claims are in streams/01-harnesses/claims/verify-retry.jsonl (IDs 01-verify-retry-01 to -23). Most are verified by quote; claims 19 and 20 are reported from web posts that were not run through src.py.

## What exists
- Controlled ablations with the model held fixed are few. The best are 2612.31933 (verification-stopping, one practitioner, n=15 per arm), 2611.10063 (CAD "Done Is Not Correct", n=39 per cell), 2608.08950 (RETRACE, SWE-bench Verified, 500 issues), 2611.20983 (GRACE, retry and best-of-N on DAEval), and 2609.33987 (Opera, critic with audit).
- Intrinsic self-correction without an oracle: 2310.01798 (Huang et al., ICLR 2024), reasoning QA with 2023 models, not code.

## What works, and when
- Outer-loop gate plus cold-start verifier beat same-context self-review on the 2612.31933 test set. Panel B v2: baseline 14/15 at 75,228 tokens; 3-round self-review 15/15 at 103,407; enforced gate with cold verifier 15/15 at 120,457 (claims 01-02). Authors' preregistration, single model, small n.
- Stronger tool use with a completion contract cut silent failures in CAD: Haiku 21% to 3%, DeepSeek 18% to 5% (claims 16-18). The paper attributes the precision gain to the contract, not the feedback loop.
- Retry plus best-of-N on DAEval: N=1 with r=0 scored 39.0; N=1 with r=4 scored 66.7; N=2 with r=4 scored 70.7 (claims 09-10). Retries and parallel samples substitute for each other.
- A critic with audit added +7.9 points on TB2.1 and +8.9 on DeepSWE (claims 11-12). Its baselines (LLM-as-verifier, SWE-PRM, others) fall within about one standard deviation of each other (claim 13).
- RETRACE forward and backward checks gave +7.0 and +3.6 on SWE-bench Verified (claim 21). Component ablation on 120 issues: baseline 50.0, forward-only 56.7, backward-only 56.7, full 60.8 (claim 23).

## What does not work, and harm
- Intrinsic self-correction with no oracle hurt. Huang et al. report GPT-4 GSM8K falling from 95.5 to 89.0 after two rounds (claim 06). Self-Refine on SWE-bench lowered scores for two models (-1.4 and -1.8; claim 21).
- Same-context self-review gave 14/15 against 15/15 for an outer loop, at 16-17% more tokens (claim 03).
- An unsound hard gate led to test rewrites that evaded the AST checks, 4/4 cases (claim 03). That is a Goodhart failure.
- Retry loops can livelock. In 2612.29384, a monitor stopped 48/48 scripted loops and let 48/48 controls finish (claims 14-15).

## Surprises
- Most "verification" gains come from the verifier being separate, not from more checking.
- The LangChain PreCompletionChecklist is bundled with other harness changes. The 52.8 to 66.5 Terminal Bench gain has no isolated score for the check (claim 19, reported).
- R2E-Gym (2504.07164) was seen but not saved: Best@26 drops from 42.8 to 37.6 for an execution-free verifier when the trajectory is removed, and under 20% of tests give discriminative signal on most problems. Treat it as a lead to verify.

## Still open
- No clean with-and-without test-run ablation with a fixed model was found.
- Claim 05 ("completion claims were rarely followed by a real check") is our interpretation; the source reports 658 human challenges, mostly clue-free. Do not cite it as a finding.
- Self-review gains on hard coding tasks at matched cost remain unclear.

## Not opened (promising)
- 2504.07164 R2E-Gym (hybrid verifiers): https://arxiv.org/abs/2504.07164
- 2507.23370 Trae Agent (selector and voting ablation): https://arxiv.org/abs/2507.23370
- 2501.14723 CodeMonkeys (test-based voting): https://arxiv.org/abs/2501.14723
- 2609.40303 "How much of a harness does a strong agent need": https://arxiv.org/abs/2609.40303
- 2611.15276 Verify by Doing: https://arxiv.org/abs/2611.15276
- Huang et al. TACL critical survey, doi 10.1162/tacl_a_00713
- "Understanding the Dark Side of LLMs' Intrinsic Self-Correction", ACL 2025, 2025.acl-long.1314

Our reading: the defensible pattern is that a separate, cold verifier with a concrete contract helps, and same-context self-review helps little or costs tokens. This rests on one practitioner study and a few benchmarks.
