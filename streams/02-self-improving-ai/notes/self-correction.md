# Self-correction without an outside signal (helper: self-correction, stream 02)

## What exists
Three strands. (1) Prompted intrinsic self-correction, where the model reviews its own answer with no tests or key: Huang et al. (2310.01798) and Stechly et al. (2402.08115). (2) Diagnostics from 2025-2026: a blind-spot benchmark (2507.02778), a flip analysis with wrong-to-correct (W2C) and correct-to-wrong (C2W) counts (2606.23196), and a voting comparison (2504.14047). (3) Trained correction: SCoRe (2409.12917), which uses multi-turn RL.

## What works, what doesn't, and when
- Prompted self-correction without a key usually hurts on reasoning. GPT-3.5 on GSM8K went 75.9 to 75.1 to 74.7; GPT-4 went 95.5 to 91.5 to 89.0 (02-self-correction-01). Commonsense QA fell further for GPT-3.5, 75.8 to 41.8 (02-self-correction-01).
- The gains reported in the literature usually depend on the answer key. With the label used to stop, GPT-3.5 reached 84.3 on GSM8K (02-self-correction-02). We treat this as an optimistic number, not a method result.
- Flips are mostly harmful. GPT-3.5 kept its first answer 74.7% of the time, and changes more often broke right answers (02-self-correction-03).
- Voting beats revision at equal calls. On GSM8K with 9 responses, self-consistency scored 88.2 against 83.0 for debate round 1 (02-self-correction-06). A 2025 study reports that majority voting "consistently outperforms sophisticated sequential revision" on reasoning models (02-self-correction-14).
- Self-verification by the same model collapses on planning. In Stechly et al., Game of 24 went 5% standard to 3% with LLM-only binary feedback, while sound external critique reached 36-38% (02-self-correction-07; 02-self-correction-08).
- Newer results are more positive. On SAT with no key, one pass raised Mistral from 34.62 to 64.96 and Claude Haiku 4.5 from 75.64 to 93.59 (02-self-correction-12). But that paper also finds both W2C and C2W flips. On BBEH Choice, Haiku had W2C 12.75 and C2W 13.25 (02-self-correction-13).

## What surprised us
- Reasoning models have a much smaller blind spot. Appending "Wait" lifted Qwen3-32B from 0.045 to 0.793 (02-self-correction-05). Reasoning models look better at fixing their own errors.
- DeepSeek-R1 is the exception in error-injection tests. Other models lost most recovery when their own reasoning had injected errors. R1 kept 89.3 on GSM8K against 96.4 direct (02-self-correction-15).

## What is still open
- We did not check the stop rule of Self-Refine (2303.17651). It is the most-cited positive method, and its stop condition is unverified.
- No 2025+ paper gave a clean compute-matched revision-versus-voting table with flip counts on the same model. The 2504.14047 figures were not extracted.
- SCoRe's Table 2 and 4 numbers were not extracted.
- The SAT result has no self-consistency baseline (02-self-correction-12).

Our reading: the evidence supports "no-key self-correction helps only where the model has a reliable signal, such as reasoning models with a retry cue, and rarely beats voting at equal cost." That is not settled.

## Unopened sources worth reading
- Self-Refine, 2303.17651 (https://arxiv.org/abs/2303.17651)
- Hallucination snowballing in free-text reflection, 2604.06066 (https://arxiv.org/abs/2604.06066)
- Task distillation for self-correction, 2602.00871 (https://arxiv.org/abs/2602.00871)
- Self-rewarding correction for math, 2502.19613 (https://arxiv.org/abs/2502.19613)
- Mistake-finding with step-level prompts, 2311.08516 (https://arxiv.org/abs/2311.08516)
