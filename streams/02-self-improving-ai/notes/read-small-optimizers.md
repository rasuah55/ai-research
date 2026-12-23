# Reflective prompt optimisers with few cases (read-small-optimizers)

Read: 2610.12601 (whole), 2610.26020 (method, results, limits), 2510.04618 (no-label results).

## 2610.12601: GEPA on a deep-research agent
Setup: two system prompts (679 and 390 words), GPT-5.4 agent, GPT-5.5 reflector, 24 train + 24 validation tasks, 240 rollouts, LLM-judge reward with per-criterion text feedback, 500 topic-disjoint test tasks. Held-out gain +0.079, +0.130, +0.112 over three seeds (claim 02). The test set was not used for selection. Validation overstated it, by 0.034 to 0.160 depending on seed (03). With a single scalar score the gain went to -0.021 (04; two seeds). The winning prompt grew to about 3600 words and raised tokens per query 32% (05).

Two places where the text says more than the tables:
- The "hand-written recipe" is the winning prompt with memorised content deleted (01). It does not test a human who never ran the optimiser. Its own gain over seed has an interval that includes zero.
- "Memorised content earns no reward" compares best with seed. The direct with/without comparison is +0.036 [-0.021, +0.096] (12), which is inconclusive.

One agent, one corpus, same-family judges. No affiliations listed.

## 2610.26020: GEPA and SkillOpt on two local models
Not a few-case study: 150 train, 100 validation, one run per cell (06, 11). Start: one-line prompts. MATH-500: exact match 0.852 to 0.908 and 0.828 to 0.904 (08). The DeepSeek audit: 12 of 18 fixes were missing boxed answers and 6 were format mismatches (07). HotpotQA: GEPA gave nothing (seed retained on Qwen) and the manual prompt was worse (09). Cost: 430 to 1220 metric calls, 6 to 13 hours; MATH total tokens +63% (10). The +4.36 quoted by scouts is composite score, not exact match. Its noise formula, sigma/sqrt(n) x sqrt(2 ln k), is the authors' heuristic, not a tested gate.

## 2510.04618 (ACE), without labels
AppWorld: +14.8 with execution success/failure as signal. Finance: from +15.5 to -3.4; Dynamic Cheatsheet -2.4 and -5.0 (13, 14 or as listed). GEPA was not run without labels. Not few-case.

## Under which conditions a gain survived (Our reading)
A clear fault in the starting prompt that the scorer can name: output format, unverified citations. Feedback saying which criterion failed. Few candidates, or a test large enough to check. Gains did not appear where the short prompt already did the job (HotpotQA), or where feedback was a bare score.

## 7, 15, 30 cases (Our reading, inference; no source tested these sizes)
Heuristic noise scale in score points, with sigma = 0.23 (the paper's GEPA MATH value; its range was 0.18 to 0.32):

| cases | 3 candidates | 9 | 20 |
|---|---|---|---|
| 7 | 13 | 18 | 21 |
| 15 | 9 | 12 | 15 |
| 30 | 6 | 9 | 10 |

This assumes all cases are used for selection and independent candidates; pass/fail cases can have larger sigma. The person's 7 to 30 cases must cover both reflection and checking, fewer than the 48 in 2610.12601, and the 12 procedures share them unless each has its own.
- 7: do not run an optimiser to choose between wordings. Read failures, edit by hand, keep the cases as regression checks.
- 15: an optimiser may be used to propose edits; accept only fixes to a failure one can see in the trace.
- 30: a run is defensible for one procedure with per-criterion checks, holding some cases out (say 20/10); 10 held-out cases can only detect very large effects.
No source compares independent hand editing with an optimiser on the same budget. That question stays open.
