# Prompt optimisers on small test sets (helper: prompt-optimizers)

Claims are in streams/02-self-improving-ai/claims/prompt-optimizers.jsonl (30 saved, all quote-checked).

## What exists
- GEPA (2507.19457): the strongest headline numbers. Aggregate test gain +9.6 (Qwen3 8B) and +12.2 (GPT-4.1 mini) over baseline; all six benchmarks used 150 to 300 validation examples. Cost on GPT-4.1 mini: GEPA $86, MIPROv2 $76, Trace plus TextGrad $172. No seeds or error bars reported.
- MIPROv2 (2406.11695): gains up to 13 points on Llama3-8B, on 500 train and 500 dev examples per task. Authors call several differences not significant.
- TextGrad (2406.07496): on BBH and GSM8k, 36 training examples seen per run. Object Counting 77.8 to 91.9; GSM8k tied DSPy at 81.1.
- OPRO (2309.03409): uses 3.5% of GSM8K training set; says overfitting is "difficult to avoid".
- Promptbreeder (2309.16797): reports 83.9% zero-shot GSM8K; no held-out cost numbers.

## What works, and when
- Authors' own papers consistently show gains, but on large dev sets.
- The most useful small-data test is 2610.12601 (deep-research agent, 24 train, 24 validation, 500 held-out topic-disjoint test). Held-out gain +0.079; three seeds gave mean +0.107 (sd 0.021), all positive. Validation-to-test gap varied from 0.034 to 0.160. A hand-written recipe distilled from the optimised prompt recovered about 57% of the gain (100 tasks). Cost: 240 rollouts, about 40M policy tokens; no dollar figure.

## What does not
- 2610.26020: on HotpotQA (n=500, DeepSeek), GEPA did not beat the one-line seed (F1 change -0.64, p=0.54). A hand-written prompt was significantly worse (-2.13, p=0.004). On MATH-500 GEPA gained 0.828 to 0.904 (Qwen) and 0.852 to 0.908 (DeepSeek). Our reading: gains depend on task and model more than on the optimiser.
- 2603.25169 (independent, 2026): GEPA was competitive with expert prompts on terminology and translation (most differences not significant), but experts won on quality assessment error detection.
- 2612.22663 (authors' own method): at a 50-call budget, GEPA, TextGrad and MIPROv2 overran the budget in 27 of 27 baseline runs; a coding agent without holdout scored about the same on average (83.4 vs 83.2 for GEPA across 17 settings).
- 2609.32452: best final-prompt strategy gave +8.0 points, but the strategy best at improving parents gave only +1.4 on test.

## Surprises
- The GEPA FAQ claims improvement "with as few as 3 examples" (+9% on held-out, one iteration, no details). This is vendor text, not a study.
- A simple selection-bias formula in 2610.26020 (expected apparent gain grows with sqrt(2 ln k) and shrinks with 1/sqrt(n)) suggests that with 7 to 30 cases, validation gains are mostly noise unless the gain is large.

## Still open
- Dollar cost per run for a 7 to 30 case task: nothing found beyond GEPA's $86 for a larger set.
- DSPy docs: dspy.ai pages returned only redirect stubs; no official recommended training-set size was found. Our reading: the DSPy docs do not give one.
- Repeated seeds: only 2610.12601 (3 seeds) and 2612.22663 (3 seeds) report them.
- He et al. (2025), which the EAMT paper cites for "unreliable when gold-standard labels were scarce", not opened.
- 2610.12601 cites a "20 to 100" window for GEPA (Decagon 2026), not opened.

## Sources not opened
- GEPA optimizer docs at gepa-ai.github.io (partly read via FAQ).
- DSPy MIPROv2 API page (dspy.ai/current/api/optimizers/MIPROv2/): read only for auto settings; valset caps of 100/300/1000 come from a search snippet.
