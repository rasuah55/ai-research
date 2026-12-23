# dig-self-correction: when does check-and-fix with no outside signal help?

## Second reading of the known claims
- 2606.23196: tables match. SAT up for all five (ceiling: Gemini Pro 97 to 100). "About zero on BBEH" is true only of BBEH Choice (two of five models broke more than they fixed). BBEH Non-Choice (open answers) rose for all five. One pass, temperature 0, no majority-vote baseline.
- 2607.05904: 0.719 to 0.012 is real but concerns a small Qwen3-4B judge after self-play training on its own verdicts (base judge 0.65), GSM8K. It shows "answer before looking" works when the judge can solve the task and answers can be matched exactly. It is not a measurement of ordinary review.

## What exists
- Fresh context: 2603.12123 (Claude Opus 4.6, injected errors). Fresh review beat a second same-session review (28.6 vs 21.7 F1) but not a single same-session one (27.1, p=0.26). Precision about 31%. Widely quoted v1 was stronger; v2 withdrew it.
- More rounds: 2603.16244, more false positives (+62%), precision 0.30 to 0.20.
- Wrong draft in context: 2602.04288, 10-20% drop against clean start, less for frontier models.
- Code review without execution: 2611.21678, misses few bugs, rejects 2-59% of correct modules; voting does not fix it, reasoning before verdict helps weak reviewers. 2611.39209 replication: over-rejection much smaller once benchmark labels were fixed (3.7% vs 5.9%).
- Open-ended: 2510.18254, gain largely another attempt (retry about as good). 2611.05548, revision without feedback 58 to 65, strong writers flat (93 to 93), but writers could run code. 2601.13217, rewrites break 16-28% of good content (with user feedback).
- Verifier choice: 2512.02304, a different family beats self; reasoning post-training weakens self-improvement.

## "Only where checking is easier than producing"
Our reading: a useful first guess, not sufficient.
- For: SAT gains with almost no broken answers; 2606.23196 verifiability correlates with gain (rho 0.65, LLM-judged scores).
- Against or beyond it: BBEH Non-Choice and weak writers gained on tasks without cheap checks; code review is "checkable" yet rejects good code without execution; SPOT (2505.11855) shows checking expert papers is very weak (21.1% recall). What seems to matter: whether the reviewer can find the specific error, how often the first answer is already right, and whether it may abstain from changing.

## Decision rule (our reading, confidence moderate to low)
1. Pay for review when the check is concrete (a constraint, a list, a calculation to redo) and first-pass error is substantial.
2. Run it once, in a fresh context, ideally a different model; make it solve or reason before judging.
3. Treat findings as candidates to verify; do not let the reviewer rewrite the whole artifact.
4. No repeated rounds. For short answers, compare with majority voting or a plain retry first.
5. Strong model, high first-pass score, taste-only criteria: expect little.
Confidence: moderate on "not repeated rounds" and "same-context second look is weak"; low on writing and plans.

## Open
No cost-matched test of fresh review against retry or voting on 2026 frontier models; no blind human rating of self-revised writing; almost nothing on plans for current models.

## Not opened
- https://aclanthology.org/2026.aacl-long.203.pdf (draft vs revision ratings not found by grep)
- https://arxiv.org/abs/2604.00261 (medical QA reflection)
- https://arxiv.org/abs/2602.03485 (self-verification inside reasoning)
- https://arxiv.org/abs/2605.27564 (factual generation-verification gap)
- https://arxiv.org/abs/2603.18161 opened only at abstract: LLM edits shift meaning
